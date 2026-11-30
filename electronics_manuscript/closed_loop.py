"""Closed-loop evaluation of the scheduling policy with the measured case-study parameters
(reviewer 2, comments 2, 3 and 5).

Daily decisions. State X = total error above the error of a freshly fine-tuned model (5.7 pp),
on a grid of one mean drift-event contribution, 0.519/3 = 0.173 pp (Section 8.4: 3 drift events
per day, staleness slope 0.519 pp/day without retrieval, 0.202 with daily refresh).
Mechanisms, from Table 7 (costs under the forward-inclusive accounting (5), mid-range):
  edit       removes 3.6 of 11.7 pp of excess error (rho = 0.31), cost 240
  LoRA       adds 7.0 pp of error,                                 cost 230
  full FT    returns X to 0,                                       cost 1000
Daily loss alpha * X (pp). Retrieval (optional action): each drift event is absorbed with
probability 0.611 when the store is kept current that day, at upkeep c_RAG per day.

Policies compared in Monte Carlo (50 seeds x 3650 days, common random numbers):
  MDP-optimal over the full menu (relative value iteration)  [Section 6]
  MDP-optimal over {no-op, full fine-tune}                   [single threshold, Section 4.2]
  closed-form threshold s* of (12) with the measured gamma
  calendar retraining every 7, 30, 90 days and at the best period
  drift-alarm trigger: full fine-tune after k logged drift events (70% logged), best k

Usage: python3 closed_loop.py  (writes results_closed_loop.json)
"""
import json
import math

import numpy as np

STEP = 0.519 / 3                 # pp per drift event
LAM = 3.0                        # drift events per day
ABSORB = 1 - 0.202 / 0.519       # retrieval-absorbed share
NX = 1400                        # grid cap (242 pp of excess error)
KMAX = 25
RHO_EDIT = 3.6 / 11.7
LORA_UP = int(round(7.0 / STEP))
COST = {"noop": 0.0, "edit": 240.0, "lora": 230.0, "full": 1000.0}
X = np.arange(NX)


def pmf(lam):
    k = np.arange(KMAX + 1)
    p = np.exp(-lam) * lam ** k / np.array([math.factorial(int(i)) for i in k])
    p[-1] += 1 - p.sum()
    return p


def post(action):
    if action == "noop":
        return X.copy()
    if action == "edit":
        return np.rint((1 - RHO_EDIT) * X).astype(int)
    if action == "lora":
        return np.minimum(X + LORA_UP, NX - 1)
    if action == "full":
        return np.zeros(NX, dtype=int)
    raise ValueError(action)


POST = {a: post(a) for a in COST}


def expect(V, p):
    """W[i] = E[V(min(i + K, NX-1))], K ~ p."""
    W = np.zeros(NX)
    for k, pk in enumerate(p):
        W += pk * V[np.minimum(X + k, NX - 1)]
    return W


def rvi(alpha, actions, rag=None, tol=1e-9, max_iter=200000):
    """Average-cost RVI. rag=None: no retrieval; rag=c: retrieval on/off is part of the action."""
    modes = [(False, 0.0)] if rag is None else [(False, 0.0), (True, rag)]
    pm = {False: pmf(LAM), True: pmf(LAM * (1 - ABSORB))}
    V = np.zeros(NX)
    loss = alpha * STEP * X
    for it in range(max_iter):
        Ws = {m: expect(V, pm[m]) for m, _ in modes}
        Q = np.stack([loss + COST[a] + c + Ws[m][POST[a]] for a in actions for m, c in modes])
        TV = Q.min(0)
        D = TV - V
        lo, hi = D.min(), D.max()
        V = V + 0.5 * D
        V -= V[0]
        if hi - lo < tol:
            break
    labels = [(a, m) for a in actions for m, _ in modes]
    best = Q.argmin(0)
    return 0.5 * (lo + hi), [labels[i] for i in best]


def simulate(policy, alpha, seeds=50, days=3650, rag_cost=None, rag_always=False):
    """policy(X, since, logged, t) -> (action array, rag-on array). Common random numbers by seed."""
    rng = np.random.default_rng(12345)
    U = rng.random((days, seeds))                       # one uniform per day and run (event count)
    Lg = rng.random((days, seeds, KMAX + 1))            # logging coin per potential event
    Ab = rng.random((days, seeds, KMAX + 1))            # retrieval absorption coin per event
    cdf = np.cumsum(pmf(LAM))
    x = np.zeros(seeds, dtype=int)
    since = np.zeros(seeds, dtype=int)
    logged = np.zeros(seeds, dtype=int)
    total = np.zeros(seeds)
    counts = {a: np.zeros(seeds) for a in COST}
    for t in range(days):
        act, rag_on = policy(x, since, logged, t)
        total += alpha * STEP * x
        for a in COST:
            m = act == a
            total[m] += COST[a]
            counts[a][m] += 1
        if rag_cost is not None:
            total[rag_on] += rag_cost
        newx = x.copy()
        newx[act == "edit"] = np.rint((1 - RHO_EDIT) * x[act == "edit"]).astype(int)
        newx[act == "lora"] = x[act == "lora"] + LORA_UP
        full = act == "full"
        newx[full] = 0
        since[full] = 0
        logged[full] = 0
        k = np.searchsorted(cdf, U[t])                   # drift events today
        idx = np.arange(KMAX + 1)[None, :] < k[:, None]
        absorbed = (Ab[t] < ABSORB) & rag_on[:, None] if rag_cost is not None else np.zeros_like(idx)
        hits = idx & ~absorbed
        x = np.minimum(newx + hits.sum(1), 10 * NX)
        logged += (idx & (Lg[t] < 0.7)).sum(1)
        since += 1
    per_day = total / days
    return {"mean": float(per_day.mean()), "ci95": float(1.96 * per_day.std(ddof=1) / math.sqrt(seeds)),
            "per_seed": per_day.tolist(), "actions_per_year": {a: float(c.mean() / days * 365) for a, c in counts.items()}}


def table_policy(acts):
    lut = np.array([a for a, _ in acts], dtype=object)
    rag = np.array([m for _, m in acts])

    def f(x, since, logged, t):
        xi = np.minimum(x, NX - 1)
        return lut[xi], rag[xi]
    return f


def threshold_policy(s_units, rag=False):
    def f(x, since, logged, t):
        return np.where(x >= s_units, "full", "noop").astype(object), np.full(len(x), rag)
    return f


def calendar_policy(T, rag=False):
    def f(x, since, logged, t):
        return np.where(since >= T, "full", "noop").astype(object), np.full(len(x), rag)
    return f


def alarm_policy(k, rag=False):
    def f(x, since, logged, t):
        return np.where(logged >= k, "full", "noop").astype(object), np.full(len(x), rag)
    return f


def best_over(make, grid, alpha, **kw):
    res = [(g, simulate(make(g), alpha, seeds=20, days=1825, **kw)["mean"]) for g in grid]
    return min(res, key=lambda r: r[1])[0]


def main():
    out = {}
    gamma = 0.519
    for alpha in (1.0, 3.0, 10.0):
        print(f"== alpha = {alpha} (cost units per pp-day)", flush=True)
        g_full, acts_full = rvi(alpha, ["noop", "edit", "lora", "full"])
        g_two, acts_two = rvi(alpha, ["noop", "full"])
        used = sorted({a for a, _ in acts_full[:400]})
        thr_full = next(i for i, (a, _) in enumerate(acts_full) if a == "full")
        thr_edit = next((i for i, (a, _) in enumerate(acts_full) if a == "edit"), None)
        thr_two = next(i for i, (a, _) in enumerate(acts_two) if a == "full")
        lora_chosen = any(a == "lora" for a, _ in acts_full)
        s_fluid = math.sqrt(2 * COST["full"] * gamma / alpha) / STEP
        T_best = best_over(calendar_policy, list(range(5, 121, 5)), alpha)
        T_best = best_over(calendar_policy, list(range(max(1, T_best - 4), T_best + 5)), alpha)
        k_best = best_over(alarm_policy, list(range(10, 361, 10)), alpha)
        k_best = best_over(alarm_policy, list(range(max(1, k_best - 9), k_best + 10)), alpha)
        pols = {
            "MDP-optimal, full menu": table_policy(acts_full),
            "MDP-optimal, no-op/full only": table_policy(acts_two),
            "Closed-form threshold (12)": threshold_policy(s_fluid),
            "Calendar, weekly": calendar_policy(7),
            "Calendar, monthly (30 d)": calendar_policy(30),
            "Calendar, quarterly (90 d)": calendar_policy(90),
            f"Calendar, best period ({T_best} d)": calendar_policy(T_best),
            f"Drift alarm, best trigger ({k_best} logged events)": alarm_policy(k_best),
        }
        res = {name: simulate(p, alpha) for name, p in pols.items()}
        base = np.array(res["MDP-optimal, full menu"]["per_seed"])
        for name, r in res.items():
            diff = np.array(r["per_seed"]) / base - 1
            r["excess_pct"] = float(100 * diff.mean())
            r["excess_ci95_pct"] = float(100 * 1.96 * diff.std(ddof=1) / math.sqrt(len(diff)))
            print(f"  {name:48s} {r['mean']:8.2f} ± {r['ci95']:.2f}  (+{r['excess_pct']:.1f}%)  "
                  f"edits/yr {r['actions_per_year']['edit']:.1f} full/yr {r['actions_per_year']['full']:.1f}", flush=True)
        print(f"  exact RVI gains: full menu {g_full:.2f}, no-op/full {g_two:.2f}; thresholds (pp): edit "
              f"{None if thr_edit is None else round(thr_edit*STEP,2)}, full {thr_full*STEP:.2f}, two-action {thr_two*STEP:.2f}; "
              f"LoRA ever chosen: {lora_chosen}; actions used {used}", flush=True)
        # retrieval inside the action set vs as an outer decision
        be = math.sqrt(2 * COST["full"] * gamma * alpha) * (1 - math.sqrt(1 - ABSORB))
        rag_res = {}
        for c_rag in (0.5 * be, be, 2 * be):
            g_joint, acts_joint = rvi(alpha, ["noop", "edit", "lora", "full"], rag=c_rag)
            # outer decision: best of always-on and always-off
            g_off = g_full
            pm_on = rvi_on(alpha, c_rag)
            g_outer = min(g_off, pm_on)
            reach = acts_joint[:int(3 * thr_full) + 1]
            on_share = float(np.mean([m for _, m in reach]))
            rag_res[f"{c_rag:.1f}"] = {"g_joint": g_joint, "g_always_on": pm_on, "g_off": g_off, "g_outer": g_outer,
                                       "gap_pct": 100 * (g_outer - g_joint) / g_joint, "share_on_in_operating_range": on_share}
            print(f"  RAG upkeep {c_rag:6.1f}/day (break-even (25) = {be:.1f}): joint {g_joint:.2f}, outer {g_outer:.2f} "
                  f"(on {pm_on:.2f}, off {g_off:.2f}); gap {100*(g_outer-g_joint)/g_joint:.2f}%; RAG on in {100*on_share:.0f}% of operating states", flush=True)
        out[str(alpha)] = {"policies": {k: {kk: vv for kk, vv in v.items() if kk != "per_seed"} for k, v in res.items()},
                           "rvi": {"g_full_menu": g_full, "g_two_action": g_two,
                                   "threshold_edit_pp": None if thr_edit is None else thr_edit * STEP,
                                   "threshold_full_pp": thr_full * STEP, "threshold_two_action_pp": thr_two * STEP,
                                   "lora_ever_chosen": lora_chosen, "s_fluid_pp": s_fluid * STEP},
                           "rag": rag_res, "rag_break_even_25": be}
    json.dump(out, open("results_closed_loop.json", "w"), indent=1)


def rvi_on(alpha, c_rag):
    """Average cost with retrieval always on (upkeep c_rag per day) and the full menu optimized."""
    pm = pmf(LAM * (1 - ABSORB))
    V = np.zeros(NX)
    loss = alpha * STEP * X
    actions = ["noop", "edit", "lora", "full"]
    for it in range(200000):
        W = expect(V, pm)
        Q = np.stack([loss + COST[a] + W[POST[a]] for a in actions])
        TV = Q.min(0)
        D = TV - V
        lo, hi = D.min(), D.max()
        V = V + 0.5 * D
        V -= V[0]
        if hi - lo < 1e-9:
            break
    return 0.5 * (lo + hi) + c_rag


if __name__ == "__main__":
    main()
