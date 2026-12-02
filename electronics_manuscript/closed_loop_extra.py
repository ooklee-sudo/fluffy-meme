"""Additional closed-loop checks with the measured parameters (Section 8.5; reviewer 2, comments 3 and 5):
bursty drift with the same mean rate, and retrieval that itself introduces errors.
Calibration: synthetic world, Qwen2.5-0.5B (pooled over seeds), alpha = 3.

Usage: python3 closed_loop_extra.py  (writes results_closed_loop_extra.json)
"""
import json
import math

import numpy as np

import closed_loop as C

ALPHA = 3.0
p = C.calibrate("synthetic", "qwen2.5-0.5b")
M = C.Model(p)
out = {"calibration": p}

# 1. bursty drift: busy periods at 3x and quiet periods at 0.2x the mean rate (mean 10 and 25 days), same long-run rate
busy, quiet = 3.0 * p["lam"], 0.2 * p["lam"]
share = (p["lam"] - quiet) / (busy - quiet)                   # stationary busy share that preserves the mean
stay_busy, stay_quiet = 1 - 1 / 10, 1 - 1 / 25


def bursty_counts(seeds, units, seed):
    rng = np.random.default_rng(seed)
    reg = rng.random(seeds) < share
    K = np.zeros((units, seeds), dtype=int)
    for t in range(units):
        K[t] = rng.poisson(np.where(reg, busy, quiet))
        reg = np.where(reg, rng.random(seeds) < stay_busy, rng.random(seeds) >= stay_quiet)
    return K


counts = bursty_counts(50, 3650, 777)
c = counts.mean()
print(f"bursty drift: mean {c:.2f}/day (target {p['lam']:.2f}), dispersion of daily counts {counts.var() / c:.2f}")
tune_counts = bursty_counts(50, 3650, 4242)              # independent tuning sample
res = C.evaluate(p, alphas=(ALPHA,), counts=counts, tune_counts=tune_counts, rag=False)[str(ALPHA)]
out["bursty"] = {"mean_rate": float(c), "dispersion": float(counts.var() / c), **res}

# 2. harmful retrieval: with the store on, misretrieved evidence adds extra error events (share of the drift rate)
ra = res["baseline_action"]
be = math.sqrt(2 * M.cost[ra] * p["slope"] * ALPHA) * (1 - math.sqrt(1 - p["absorb"]))
g_off, _ = M.rvi(ALPHA, C.MENU)
out["harm"] = {"break_even_upkeep": be}
orig = M.pmf
for h in (0.0, 0.1, 0.2):
    def pmf_h(lam, _h=h):
        if abs(lam - M.lam * (1 - M.absorb)) < 1e-12:      # the rate when retrieval is on
            return orig(lam + _h * M.lam)
        return orig(lam)
    M.pmf = pmf_h
    g_j, _ = M.rvi(ALPHA, C.MENU, rag=be)
    g_on, _ = M.rvi(ALPHA, C.MENU, rag=be, rag_always=True)
    M.pmf = orig
    out["harm"][str(h)] = {"g_joint": g_j, "g_always_on": g_on, "g_off": g_off}
    print(f"harm {h:.1f} x drift rate: joint {g_j:.2f}, always on {g_on:.2f}, off {g_off:.2f}")
json.dump(out, open("results_closed_loop_extra.json", "w"), indent=1, default=float)
