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


def bursty_counts(seeds, units, seed, return_regime=False):
    rng = np.random.default_rng(seed)
    reg = rng.random(seeds) < share
    K = np.zeros((units, seeds), dtype=int)
    R = np.zeros((units, seeds), dtype=bool)
    for t in range(units):
        R[t] = reg
        K[t] = rng.poisson(np.where(reg, busy, quiet))
        reg = np.where(reg, rng.random(seeds) < stay_busy, rng.random(seeds) >= stay_quiet)
    return (K, R) if return_regime else K


counts = bursty_counts(50, 3650, 777)
c = counts.mean()
print(f"bursty drift: mean {c:.2f}/day (target {p['lam']:.2f}), dispersion of daily counts {counts.var() / c:.2f}")
tune_counts = bursty_counts(50, 3650, 4242)              # independent tuning sample
res = C.evaluate(p, alphas=(ALPHA,), counts=counts, tune_counts=tune_counts, rag=False)[str(ALPHA)]
out["bursty"] = {"mean_rate": float(c), "dispersion": float(counts.var() / c), **res}

# 1b. regime-aware MDP: the state is (excess error, regime), with the regime observed (for example from the
# monitored event rate). This is the MDP correctly specified for this drift process.
P_reg = np.array([[stay_quiet, 1 - stay_quiet], [1 - stay_busy, stay_busy]])     # rows: quiet, busy
pm = [M.pmf(quiet), M.pmf(busy)]
acts_r = ["noop", "lora", "full"]
V = np.zeros((M.nx, 2))
loss = ALPHA * M.step * M.X
for _ in range(500000):
    Ws = [M.expect(P_reg[r, 0] * V[:, 0] + P_reg[r, 1] * V[:, 1], pm[r]) for r in (0, 1)]
    Q = np.stack([np.stack([loss + M.cost[a] + Ws[r][M.post[a]] for a in acts_r]) for r in (0, 1)], axis=-1)
    TV = Q.min(0)
    D = TV - V
    lo, hi = D.min(), D.max()
    V = V + 0.5 * D
    V -= V[0, 0]
    if hi - lo < 1e-7:
        break
g_reg = 0.5 * (lo + hi)
pol = Q.argmin(0)                                          # (nx, 2) index into acts_r
thr_reg = {["quiet", "busy"][r]: next((i * M.step for i in range(M.nx) if pol[i, r] != 0), None) for r in (0, 1)}
K, R = bursty_counts(50, 3650, 777, return_regime=True)
x = np.zeros(50, dtype=int); total = np.zeros(50)
for tt in range(3650):
    a = pol[np.minimum(x, M.nx - 1), R[tt].astype(int)]
    total += ALPHA * M.step * x
    for ai, an in enumerate(acts_r):
        m = a == ai
        total[m] += M.cost[an]
        if an == "lora":
            x[m] = np.maximum(np.rint((1 - M.rho["lora"]) * x[m]), 0).astype(int)
        elif an == "full":
            x[m] = 0
    x = x + K[tt]
per = total / 3650
base = res["policies"]["MDP-optimal, measured menu"]["mean"]
out["bursty"]["regime_aware_mdp"] = {"gain_rvi": g_reg, "mean": float(per.mean()), "ci95": float(1.96 * per.std(ddof=1) / math.sqrt(50)),
                                     "excess_vs_regime_blind_pct": 100 * (per.mean() / base - 1), "thresholds_pp": thr_reg}
print(f"  regime-aware MDP: RVI gain {g_reg:.2f}, simulated {per.mean():.2f} ({100*(per.mean()/base-1):+.1f}% vs regime-blind MDP), "
      f"thresholds {thr_reg}", flush=True)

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
