"""Reliability of the LLM intensity oracle (R1.1) and descriptive statistics of the ratings (R3.3).

writes results/llm_reliability.json
"""
import json, os, glob, itertools
import numpy as np
from scipy.stats import spearmanr
from poisson_sns import all_coarse_states, coarse_surrogate, PERIODS, EMOTIONS

HERE = os.path.dirname(os.path.abspath(__file__))
LLM = os.path.join(HERE, 'results', 'llm')
STATES = all_coarse_states()
KEYS = [json.dumps(list(s)) for s in STATES]


def load(tag):
    t = json.load(open(os.path.join(LLM, f'table_{tag}.json')))
    return np.array([t[k] for k in KEYS])


def icc(X):
    """X: n targets x k raters. Returns ICC(2,1) and ICC(2,k) (two-way random, absolute agreement)."""
    n, k = X.shape
    gm = X.mean()
    msr = k * ((X.mean(1) - gm) ** 2).sum() / (n - 1)
    msc = n * ((X.mean(0) - gm) ** 2).sum() / (k - 1)
    sse = ((X - X.mean(1, keepdims=True) - X.mean(0, keepdims=True) + gm) ** 2).sum()
    mse = sse / ((n - 1) * (k - 1))
    icc1 = (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n)
    icck = (msr - mse) / (msr + (msc - mse) / n)
    return float(icc1), float(icck)


def batch_effect(tags, X):
    """Share of within-state rating variance explained by batch membership, with a permutation p-value."""
    resid = X - X.mean(1, keepdims=True)
    groups = []
    for r, tag in enumerate(tags):
        bid = {}
        for line in open(os.path.join(LLM, f'raw_{tag}.jsonl')):
            d = json.loads(line)
            for s in d['states']:
                bid[s] = d['batch']
        groups.append(np.array([bid[k] for k in KEYS]))

    def stat(gs):
        tot = 0.0
        for r, g in enumerate(gs):
            for b in np.unique(g):
                e = resid[g == b, r]; tot += len(e) * e.mean() ** 2
        return tot / (resid ** 2).sum()

    obs = stat(groups)
    rng = np.random.default_rng(0)
    null = [stat([rng.permutation(g) for g in groups]) for _ in range(500)]
    return float(obs), float(np.mean(np.array(null) >= obs))


def main():
    sonnet = sorted(os.path.basename(f)[6:-5] for f in glob.glob(os.path.join(LLM, 'table_claude-sonnet*.json')))
    others = sorted(os.path.basename(f)[6:-5] for f in glob.glob(os.path.join(LLM, 'table_*.json'))
                    if 'claude-sonnet' not in f)
    S = np.column_stack([load(t) for t in sonnet])
    sur = np.array([coarse_surrogate(s) for s in STATES])
    out = dict(runs=sonnet, other_models=others)
    i1, ik = icc(S)
    rho = [spearmanr(S[:, a], S[:, b])[0] for a, b in itertools.combinations(range(S.shape[1]), 2)]
    be, bp = batch_effect(sonnet, S)
    out['same_model'] = dict(icc_2_1=i1, icc_2_k=ik, spearman_min=float(min(rho)), spearman_mean=float(np.mean(rho)),
                             within_state_sd=float(S.std(1, ddof=1).mean()), between_state_sd=float(S.mean(1).std(ddof=1)),
                             run_means=S.mean(0).round(3).tolist(), batch_share=be, batch_perm_p=bp)
    O = np.column_stack([S[:, 0]] + [load(t) for t in others])
    i1, ik = icc(O)
    out['cross_model'] = dict(models=[sonnet[0]] + others, icc_2_1=i1, icc_2_k=ik, means=O.mean(0).round(3).tolist(),
                              sds=O.std(0, ddof=1).round(3).tolist(),
                              spearman={f'{a} vs {b}': float(spearmanr(O[:, x], O[:, y])[0])
                                        for (x, a), (y, b) in itertools.combinations(enumerate([sonnet[0]] + others), 2)})
    out['vs_surrogate'] = {t: float(spearmanr(load(t), sur)[0]) for t in sonnet + others}
    # descriptive table (R3.3): primary table (run 0) and surrogate by level of each state variable
    P = S[:, 0]
    st = np.array(STATES)
    desc = {}
    names = dict(period=(0, list(PERIODS)), persona=(1, ['early adopter', 'cynic', 'trend follower', 'lurker', 'news junkie']),
                 emotion=(2, list(EMOTIONS)), feed_items=(3, ['0', '1', '2', '3+']), notification=(5, ['none', 'present']))
    for nm, (col, labels) in names.items():
        desc[nm] = {lab: dict(llm=float(P[st[:, col] == v].mean()), llm_sd=float(P[st[:, col] == v].std(ddof=1)),
                              surrogate=float(sur[st[:, col] == v].mean()), n=int((st[:, col] == v).sum()))
                    for v, lab in enumerate(labels)}
    sel = st[:, 3] > 0
    desc['relevance'] = {lab: dict(llm=float(P[sel & (st[:, 4] == v)].mean()), llm_sd=float(P[sel & (st[:, 4] == v)].std(ddof=1)),
                                   surrogate=float(sur[sel & (st[:, 4] == v)].mean()), n=int((sel & (st[:, 4] == v)).sum()))
                         for v, lab in enumerate(['low', 'medium', 'high'])}
    desc['overall'] = dict(llm_mean=float(P.mean()), llm_sd=float(P.std(ddof=1)), llm_min=float(P.min()), llm_max=float(P.max()),
                           surrogate_mean=float(sur.mean()), surrogate_sd=float(sur.std(ddof=1)))
    out['descriptive'] = desc
    json.dump(out, open(os.path.join(HERE, 'results', 'llm_reliability.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != 'descriptive'}, indent=1))
    print(json.dumps(desc, indent=0)[:3000])


if __name__ == '__main__':
    main()
