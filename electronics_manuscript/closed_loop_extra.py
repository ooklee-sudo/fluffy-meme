"""Additional closed-loop checks (reviewer 2): bursty drift, cost accounting of the edit,
where the joint policy switches retrieval off, and harmful retrieval.

Usage: python3 closed_loop_extra.py  (writes results_closed_loop_extra.json)
"""
import json
import math

import numpy as np

import closed_loop as C

ALPHA = 3.0
out = {}

# ---------------------------------------------------------------- 1. bursty drift
# Two drift regimes with the same long-run rate (3 events/day): busy 9.0/day (mean 10 days),
# quiet 0.6/day (mean 25 days). Stationary busy share = 10/35 = 0.286; 0.286*9 + 0.714*0.6 = 3.0.
RATES = np.array([0.6, 9.0])
STAY = np.array([1 - 1 / 25, 1 - 1 / 10])


def simulate_bursty(policy, alpha, seeds=50, days=3650, seed=777):
    rng = np.random.default_rng(seed)
    reg = (rng.random(seeds) < 10 / 35).astype(int)
    x = np.zeros(seeds, dtype=int); since = np.zeros(seeds, dtype=int); logged = np.zeros(seeds, dtype=int)
    total = np.zeros(seeds); fulls = np.zeros(seeds)
    for t in range(days):
        act, _ = policy(x, since, logged, t)
        total += alpha * C.STEP * x
        full = act == "full"
        total[full] += C.COST["full"]; fulls[full] += 1
        x = np.where(full, 0, x); since[full] = 0; logged[full] = 0
        k = rng.poisson(RATES[reg])
        x = x + k
        logged += rng.binomial(k, 0.7)
        since += 1
        reg = np.where(rng.random(seeds) < STAY[reg], reg, 1 - reg)
    per = total / days
    return per, fulls.mean() / days * 365


def best(make, grid, seeds=20, days=1825):
    res = [(g, simulate_bursty(make(g), ALPHA, seeds=seeds, days=days)[0].mean()) for g in grid]
    return min(res, key=lambda r: r[1])[0]


s_best = best(C.threshold_policy, list(range(40, 260, 10)))
s_best = best(C.threshold_policy, list(range(s_best - 9, s_best + 10)))
T_best = best(C.calendar_policy, list(range(10, 91, 5)))
T_best = best(C.calendar_policy, list(range(max(1, T_best - 4), T_best + 5)))
k_best = best(C.alarm_policy, list(range(20, 260, 10)))
k_best = best(C.alarm_policy, list(range(max(1, k_best - 9), k_best + 10)))
s_fluid = math.sqrt(2 * C.COST["full"] * 0.519 / ALPHA) / C.STEP
pols = {"Best error threshold": C.threshold_policy(s_best),
        "Closed-form threshold (12)": C.threshold_policy(s_fluid),
        f"Best calendar period ({T_best} d)": C.calendar_policy(T_best),
        f"Best drift alarm ({k_best} logged events)": C.alarm_policy(k_best),
        "Calendar, monthly (30 d)": C.calendar_policy(30)}
res = {n: simulate_bursty(p, ALPHA) for n, p in pols.items()}
base = res["Best error threshold"][0]
print(f"== bursty drift, alpha={ALPHA}: best threshold {s_best*C.STEP:.1f} pp")
out["bursty"] = {}
for n, (per, fy) in res.items():
    d = per / base - 1
    out["bursty"][n] = {"mean": float(per.mean()), "ci95": float(1.96 * per.std(ddof=1) / math.sqrt(len(per))),
                        "excess_pct": float(100 * d.mean()), "excess_ci95_pct": float(100 * 1.96 * d.std(ddof=1) / math.sqrt(len(d))),
                        "full_per_year": float(fy)}
    print(f"  {n:40s} {per.mean():7.2f}  (+{100*d.mean():.1f}% ± {100*1.96*d.std(ddof=1)/math.sqrt(len(d)):.1f})  full/yr {fy:.1f}")

# ---------------------------------------------------------------- 2. edit at the trainable-parameter cost (6)
out["edit_cost"] = {}
for c_edit in (240.0, 14.0):
    C.COST["edit"] = c_edit
    g_menu, acts = C.rvi(ALPHA, ["noop", "edit", "lora", "full"])
    g_two, _ = C.rvi(ALPHA, ["noop", "full"])
    used = sorted({a for a, _ in acts[:300]})
    thr_edit = next((i * C.STEP for i, (a, _) in enumerate(acts) if a == "edit"), None)
    thr_full = next(i * C.STEP for i, (a, _) in enumerate(acts) if a == "full")
    out["edit_cost"][str(c_edit)] = {"g_menu": g_menu, "g_two": g_two, "saving_pct": 100 * (g_two - g_menu) / g_two,
                                     "actions": used, "edit_threshold_pp": thr_edit, "full_threshold_pp": thr_full}
    print(f"== edit cost {c_edit}: menu {g_menu:.2f} vs no-op/full {g_two:.2f} ({100*(g_two-g_menu)/g_two:.1f}% saving); "
          f"actions {used}; edit from {thr_edit} pp, full from {thr_full:.2f} pp")
C.COST["edit"] = 240.0

# ---------------------------------------------------------------- 3. where retrieval is switched off; 4. harmful retrieval
be = math.sqrt(2 * C.COST["full"] * 0.519 * ALPHA) * (1 - math.sqrt(1 - C.ABSORB))
g_joint, acts = C.rvi(ALPHA, ["noop", "edit", "lora", "full"], rag=be)
thr = next(i for i, (a, _) in enumerate(acts) if a == "full")
off = [i * C.STEP for i, (a, m) in enumerate(acts[:thr]) if not m]
out["rag_off_region_pp"] = [min(off), max(off)] if off else None
out["rag_full_threshold_pp"] = thr * C.STEP
print(f"== joint policy at upkeep {be:.1f}: full retrain from {thr*C.STEP:.2f} pp; retrieval off for X in "
      f"[{min(off):.2f}, {max(off):.2f}] pp" if off else "never off")

# harmful retrieval: with the store on, misretrieved evidence adds extra error events
orig_pmf = C.pmf
out["harm"] = {}
for harm in (0.0, 0.3, 0.6):
    def pmf_h(lam, _h=harm):
        if abs(lam - C.LAM * (1 - C.ABSORB)) < 1e-12:
            return orig_pmf(lam + _h)
        return orig_pmf(lam)
    C.pmf = pmf_h
    g_j, _ = C.rvi(ALPHA, ["noop", "edit", "lora", "full"], rag=be)
    g_on = C.rvi_on(ALPHA, be)
    C.pmf = orig_pmf
    g_off, _ = C.rvi(ALPHA, ["noop", "edit", "lora", "full"])
    out["harm"][str(harm)] = {"g_joint": g_j, "g_always_on": g_on, "g_off": g_off}
    print(f"== harm {harm} extra events/day with retrieval on: joint {g_j:.2f}, always on {g_on:.2f}, off {g_off:.2f}")
json.dump(out, open("results_closed_loop_extra.json", "w"), indent=1)
