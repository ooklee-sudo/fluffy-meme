"""Poisson-SNS: event-driven social networking service (SNS) simulator, single codebase for all studies.

This module extends the Study 4 replication code submitted with the first version. Called with its default
arguments, `simulate` makes exactly the same random draws as that code, so it reproduces the archived Study 4
outputs bit for bit (see `check_archive.py`). Every extension is switched off by default:

* campaign seeding (Study 2): `seed_rule` in {'conc', 'dist', 'dist_unique', 'rand3', 'none'}
* follower networks: `network` in {'pa', 'random', 'community'}
* schedulers: 'ipp' (proposed), 'hpp', 'poll'; `rates` overrides the per-agent rate of HPP / polling
  (rate matching); `stimuli=False` gives the circadian-only IPP ablation, `circadian=False` the flat-baseline one
* intensity oracle: 'cont' (continuous surrogate), 'coarse' (surrogate on the 1,600 coarse states) or a dict
  mapping coarse states to ratings (LLM table)
* emotions: i.i.d. per oracle call (default) or a persistent Markov state (`emotion=('markov', p_stay_per_hour)`)
* stimulus kernel: one exponential (default) or an added fast component (`fast=(weight, tau_fast, cap_fast)`)
"""
import heapq, math
from collections import deque
import numpy as np

PERSONAS = [  # name, share, base rate, gain, peak hour, P(post, comment, retweet, like)
    ('early_adopter', .15, .45, 1.3, 22, (.30, .20, .25, .25)),
    ('cynic',         .15, .30, 0.8, 23, (.20, .45, .05, .30)),
    ('trend',         .25, .40, 1.2, 21, (.15, .15, .40, .30)),
    ('lurker',        .30, .12, 0.6, 21, (.05, .10, .10, .75)),
    ('news',          .15, .70, 1.0, 20, (.40, .20, .20, .20)),
]
EMOTIONS = ('excited', 'angry', 'happy', 'indifferent')
EMO_P = np.array([.20, .15, .30, .35])
EMO_S = np.array([.9, .6, .8, .0])
KAPPA, TAU, SMAX, PVIEW, CVIS, FEED, RECENCY = .16, 1.0, 3.0, .5, .4, 40, 2.0
B0 = -2.87
REL_LEVELS = (.25, .5, .75)
PERIODS = ('night (0-6 h)', 'morning (6-12 h)', 'afternoon (12-18 h)', 'evening (18-24 h)')
PERIOD_HOUR = (3.0, 9.0, 15.0, 21.0)
GRID = np.linspace(0, 24, 241)[:-1]


def circadian(peak):
    """Mean-one daily profile: floor + evening Gaussian at the chronotype peak + smaller midday Gaussian (App. A)."""
    d = np.abs(GRID - peak % 24); d = np.minimum(d, 24 - d)
    c = .12 + np.exp(-.5 * (d / 2.2) ** 2) + .45 * np.exp(-.5 * ((GRID - 12.5) / 1.8) ** 2)
    return c / c.mean()


def leisure(hour):
    return 1.0 if 18 <= hour < 24 else .6 if 12 <= hour < 18 else .5 if 6 <= hour < 12 else .2


def surrogate_oracle(hour, n_rel, rel, notif, emo, b0=B0):
    """Eq. (3): I = 5 * logistic(b0 + 1.6 L(t) + 0.9 min(n,3)/3 + 1.4 rho + 1.1 N + 0.8 s(e))."""
    z = b0 + 1.6 * leisure(hour) + .9 * min(n_rel, 3) / 3 + 1.4 * rel + 1.1 * notif + .8 * EMO_S[emo]
    return 5.0 / (1.0 + math.exp(-z))


def coarse_state(hour, persona, emo, n_rel, rel, notif):
    """Map a situation to one of 4 x 5 x 4 x 10 x 2 = 1,600 coarse states."""
    period = min(int(hour // 6), 3)
    ncap = min(n_rel, 3)
    lvl = -1 if ncap == 0 else int(np.argmin([abs(rel - r) for r in REL_LEVELS]))
    return (period, persona, emo, ncap, lvl, int(notif))


def all_coarse_states():
    out = []
    for period in range(4):
        for persona in range(5):
            for emo in range(4):
                for ncap in range(4):
                    for lvl in ([-1] if ncap == 0 else [0, 1, 2]):
                        for notif in (0, 1):
                            out.append((period, persona, emo, ncap, lvl, notif))
    return out


def coarse_surrogate(state, b0=B0):
    period, persona, emo, ncap, lvl, notif = state
    return surrogate_oracle(PERIOD_HOUR[period], ncap, REL_LEVELS[lvl] if lvl >= 0 else .25, notif, emo, b0)


# ---------------------------------------------------------------- networks
def build_graph(n, m, rng):
    """Preferential attachment on in-degree (followers[j] = agents who follow j)."""
    followers = [[] for _ in range(n)]
    indeg = np.zeros(n)
    for i in range(1, n):
        w = indeg[:i] + 1.0
        for j in rng.choice(i, size=min(m, i), replace=False, p=w / w.sum()):
            followers[j].append(i); indeg[j] += 1
    return followers


def build_random(n, m, rng):
    """Each agent follows m uniformly chosen other agents."""
    followers = [[] for _ in range(n)]
    for i in range(n):
        others = rng.choice(n - 1, size=m, replace=False)
        for j in others:
            j = j + (j >= i)
            followers[j].append(i)
    return followers


def build_community(n, m, rng, blocks=10, p_in=.8):
    """Preferential attachment with `blocks` communities; a link stays inside the block with probability p_in."""
    followers = [[] for _ in range(n)]
    indeg = np.zeros(n)
    block = np.arange(n) % blocks
    for i in range(1, n):
        chosen = set()
        for _ in range(min(m, i)):
            same = np.where(block[:i] == block[i])[0] if rng.random() < p_in else np.arange(i)
            cand = np.array([c for c in same if c not in chosen])
            if len(cand) == 0:
                cand = np.array([c for c in range(i) if c not in chosen])
            w = indeg[cand] + 1.0
            j = int(cand[rng.choice(len(cand), p=w / w.sum())])
            chosen.add(j); followers[j].append(i); indeg[j] += 1
    return followers


# ---------------------------------------------------------------- seeding
def choose_seeds(rule, followers, seed):
    """Seed accounts for the campaign. Uses its own RNG so that conditions share the warm-up exactly."""
    n = len(followers)
    rng = np.random.default_rng([seed, 7])
    fc = np.array([len(f) for f in followers])
    order = np.argsort(-fc, kind='stable')
    conc = [int(x) for x in order[:3]]
    if rule == 'conc':
        return conc
    if rule == 'none':
        return []
    ordinary = np.array(sorted(set(range(n)) - set(int(x) for x in order[:max(3, n // 100)])))
    pool = [int(x) for x in rng.permutation(ordinary)]
    if rule == 'rand3':
        return pool[:3]
    if rule == 'dist':
        target, out, tot = fc[conc].sum(), [], 0
        for j in pool:
            out.append(j); tot += fc[j]
            if tot >= target:
                break
        return out
    if rule == 'dist_unique':
        target = len(set().union(*[set(followers[j]) for j in conc]))
        out, aud = [], set()
        for j in pool:
            out.append(j); aud |= set(followers[j])
            if len(aud) >= target:
                break
        return out
    raise ValueError(rule)


# ---------------------------------------------------------------- simulator
def simulate(scheduler='ipp', n=800, m=5, hours=72, seed=0, b0=B0, kappa=KAPPA, smax=SMAX, pview=PVIEW,
             max_events=None, network='pa', oracle='cont', stimuli=True, circadian_on=True, rates=None,
             emotion='iid', fast=None, seed_rule=None, t_campaign=18.0, campaign_topic=0, tau=TAU):
    rng = np.random.default_rng(seed)
    if network == 'pa':
        followers = build_graph(n, m, rng)
    elif network == 'random':
        followers = build_random(n, m, rng)
    elif network == 'community':
        followers = build_community(n, m, rng)
    else:
        raise ValueError(network)
    shares = np.array([p[1] for p in PERSONAS]); pid = rng.choice(len(PERSONAS), size=n, p=shares / shares.sum())
    lam0 = np.array([PERSONAS[k][2] for k in pid]) * rng.lognormal(0, .4, n)
    gain = np.array([PERSONAS[k][3] for k in pid])
    peak = np.array([PERSONAS[k][4] for k in pid]) + rng.normal(0, 1.5, n)
    act_p = np.array([PERSONAS[k][5] for k in pid])
    interest = rng.dirichlet([.4] * 5, size=n)
    circ = np.array([circadian(p) for p in peak]) if circadian_on else np.ones((n, 240))
    cmax = circ.max(1)
    rate = lam0 if rates is None else np.maximum(np.asarray(rates, float), 1e-4)
    use_stim = (scheduler == 'ipp') and stimuli
    # state
    A = np.zeros(n); tA = np.zeros(n); ver = np.zeros(n, int)
    Af = np.zeros(n); tAf = np.zeros(n)
    emo_state = None; emo_t = np.zeros(n)
    feed = [deque(maxlen=FEED) for _ in range(n)]
    items_t, items_topic, items_author, items_camp = [], [], [], []
    posts, comments = [], []
    counts = np.zeros(n, int)
    events = 0
    pq = []
    # campaign bookkeeping
    seeds = []; seed_set = set(); adopt_t = {}; seed_adopt = set(); exposed = set(); camp_events = []
    oracle_calls = [0]

    def S(i, t):
        s = min(smax, A[i] * math.exp(-(t - tA[i]) / tau))
        if fast is not None:
            s += min(fast[2], Af[i] * math.exp(-(t - tAf[i]) / fast[1]))
        return s

    def lam(i, t):
        return lam0[i] * circ[i][int((t % 24) / .1) % 240] + S(i, t)

    def schedule(i, t):
        if scheduler == 'ipp':
            lm = lam0[i] * cmax[i] + S(i, t)
            heapq.heappush(pq, (t + rng.exponential(1 / lm), 0, i, ver[i], lm))
        elif scheduler == 'hpp':
            heapq.heappush(pq, (t + rng.exponential(1 / rate[i]), 0, i, ver[i], rate[i]))
        else:
            heapq.heappush(pq, (t + 1 / rate[i], 0, i, ver[i], 0))

    def draw_emotion(i, t):
        nonlocal emo_state
        if emotion == 'iid':
            return rng.choice(4, p=EMO_P)
        p_stay = emotion[1]
        if emo_state is None:
            emo_state = rng.choice(4, size=n, p=EMO_P)
        if rng.random() > p_stay ** (t - emo_t[i]):
            emo_state[i] = rng.choice(4, p=EMO_P)
        emo_t[i] = t
        return emo_state[i]

    def rating(i, t, n_rel, rel, notif, emo):
        oracle_calls[0] += 1
        hour = t % 24
        if oracle == 'cont':
            return surrogate_oracle(hour, n_rel, rel, notif, emo, b0)
        st = coarse_state(hour, int(pid[i]), int(emo), n_rel, rel, notif)
        if oracle == 'coarse':
            return coarse_surrogate(st, b0)
        return oracle[st]

    def stimulate(i, t, rel, notif, item=None):
        if not use_stim:
            return
        n_rel = sum(1 for (it, te) in feed[i] if t - te <= 1 and interest[i][items_topic[it]] >= .10)
        emo = draw_emotion(i, t)
        I = rating(i, t, n_rel, rel, notif, emo)
        x = kappa * gain[i] * I * rel
        if fast is None:
            A[i] = A[i] * math.exp(-(t - tA[i]) / tau) + x; tA[i] = t
        else:
            w = fast[0]
            A[i] = A[i] * math.exp(-(t - tA[i]) / tau) + (1 - w) * x; tA[i] = t
            Af[i] = Af[i] * math.exp(-(t - tAf[i]) / fast[1]) + w * x * tau / fast[1]; tAf[i] = t
        ver[i] += 1; schedule(i, t)

    def relevance(i, topic):
        w = interest[i][topic]
        return .25 if w < .10 else .5 if w < .30 else .75

    def expose(author, item, t, factor):
        camp = items_camp[item]
        for f in followers[author]:
            if rng.random() < pview * factor:
                feed[f].append((item, t))
                if camp:
                    exposed.add(f)
                stimulate(f, t, relevance(f, items_topic[item]), 0, item)

    def new_item(author, t, topic, camp=False):
        items_t.append(t); items_topic.append(topic); items_author.append(author); items_camp.append(camp)
        return len(items_t) - 1

    for i in range(n):
        if scheduler == 'poll':
            heapq.heappush(pq, (rng.random() / rate[i], 0, i, 0, 0))
        else:
            schedule(i, 0.0)
    if seed_rule is not None:
        seeds = choose_seeds(seed_rule, followers, seed)
        seed_set = set(seeds)
        heapq.heappush(pq, (t_campaign, -1, -1, 0, 0))

    while pq:
        t, kind, i, v, lm = heapq.heappop(pq)
        if t >= hours:
            break
        if kind == -1:                                          # campaign injection
            for s in seeds:
                it = new_item(s, t, campaign_topic, camp=True); posts.append(t); expose(s, it, t, 1.0)
            continue
        if v != ver[i]:
            continue
        if scheduler == 'ipp' and rng.random() > lam(i, t) / lm:       # thinning rejection
            heapq.heappush(pq, (t + rng.exponential(1 / (lam0[i] * cmax[i] + S(i, t))), 0, i, ver[i],
                                lam0[i] * cmax[i] + S(i, t)))
            continue
        events += 1; counts[i] += 1
        if max_events and events > max_events:
            break
        a = rng.choice(4, p=act_p[i])
        if a in (1, 2):
            cand = [(it, te) for (it, te) in feed[i] if items_author[it] != i]
            if cand:
                w = np.array([interest[i][items_topic[it]] * math.exp(-(t - items_t[it]) / RECENCY) for it, _ in cand])
                if w.sum() > 0:
                    it = cand[rng.choice(len(cand), p=w / w.sum())][0]
                    topic = items_topic[it]
                    camp = items_camp[it]
                    if camp:
                        camp_events.append(t)
                        if i in seed_set:
                            seed_adopt.add(i)
                        elif i not in adopt_t:
                            adopt_t[i] = t
                    new = new_item(i, t, topic, camp); posts.append(t)
                    if a == 1:
                        comments.append((items_t[it], t)); expose(i, new, t, CVIS)
                    else:
                        expose(i, new, t, 1.0)
                    au = items_author[it]
                    if au != i:
                        stimulate(au, t, .5, 1)
                else:
                    a = 0
            else:
                a = 0
        if a == 0:
            topic = rng.choice(5, p=interest[i]); new = new_item(i, t, topic); posts.append(t); expose(i, new, t, 1.0)
        if scheduler != 'ipp':
            schedule(i, t)
        else:
            ver[i] += 1; schedule(i, t)
    out = dict(events=events, posts=np.array(posts), comments=np.array(comments).reshape(-1, 2), counts=counts,
               hours=hours, oracle_calls=oracle_calls[0], truncated=bool(max_events and events > max_events))
    if seed_rule is not None:
        fc = np.array([len(f) for f in followers])
        at = np.sort(np.array(list(adopt_t.values())) - t_campaign)
        out['campaign'] = dict(
            n_seeds=len(seeds), seed_links=int(fc[seeds].sum()) if seeds else 0,
            seed_audience=len(set().union(*[set(followers[j]) for j in seeds])) if seeds else 0,
            adopters=len(adopt_t), seed_adopters=len(seed_adopt),
            adoption_rate=len(adopt_t) / (n - len(seeds)),
            exposed=len(exposed - seed_set), adopt_times=at,
            events=np.array(camp_events) - t_campaign)
    return out


def hourly(posts):
    return np.histogram(posts % 24, bins=np.arange(25))[0]
