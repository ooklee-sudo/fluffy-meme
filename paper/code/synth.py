"""Step 5: Monte Carlo identification study.

Simulates the theory's log-growth system, generates noisy 'model releases' around the
true capability path, rebuilds a running-maximum frontier, and re-runs the estimator.

DGP-S  (spillover truth): B, c = point estimates from estimate.py
DGP-N  (null / placebo):  no spillovers (B diagonal only) but an exogenous accelerating
                          trend, ln du_i/dt = c_i + B_ii u_i + k*t  (compute-driven growth).
For each DGP and sample length T we report how often the estimator finds a dominant
eigenvalue of A above 1, and the coding->agentic coefficient.
"""
import json
import numpy as np
from pathlib import Path
import estimate as E

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
K = len(E.DIMS)


def simulate_path(B, c, u0, T, trend=0.0, dt=0.05, cap=40.0):
    u = u0.copy(); out = [u.copy()]
    steps = int(round(1 / dt))
    for m in range(T - 1):
        for s in range(steps):
            t = m + s * dt
            g = np.exp(np.clip(c + B @ u + trend * t, -30, 3))
            u = np.minimum(u + g * dt, cap)
        out.append(u.copy())
    return np.array(out)


def noisy_frontier(path, rng, rate=12, lag=0.5, noise=0.25, p_obs=0.5):
    T = len(path)
    F = np.full((T, K), -np.inf)
    for m in range(T):
        n = rng.poisson(rate)
        for _ in range(n):
            th = path[m] - rng.exponential(lag, K) + rng.normal(0, noise, K)
            obs = rng.random(K) < p_obs
            F[m, obs] = np.maximum(F[m, obs], th[obs])
        if m:
            F[m] = np.maximum(F[m], F[m - 1])
    # fill leading -inf with first observed value
    for d in range(K):
        first = np.argmax(np.isfinite(F[:, d]))
        F[:first, d] = F[first, d]
    return F


def run(dgp, T, reps, seed=0):
    est = json.loads((DATA / "estimates.json").read_text())
    Bhat = np.array(est["no_trend"]["B"])  # spillover truth = naive point estimate
    rng = np.random.default_rng(seed)
    lat_c = None
    if dgp == "S":
        B = Bhat; trend = 0.0
        c = CHAT
    elif dgp == "M":  # spillovers present but stable: shift diagonal so dominant eig(A) = 0.97
        B = Bhat - (E.dom_eig(np.eye(K) + Bhat) - 0.97) * np.eye(K); trend = 0.0
        c = CHAT + 0.3
    else:
        B = np.diag(np.diag(Bhat)); trend = 0.06
        c = CHAT - 0.06 * 12  # similar average growth over the window
    u0 = U0
    eig, ca = [], []
    for r in range(reps):
        path = simulate_path(B, c, u0, T, trend)
        F = noisy_frontier(path, rng)
        Bh, _, _ = E.estimate_B(*E.design(F, trend=TREND))
        eig.append(E.dom_eig(np.eye(K) + Bh)); ca.append(Bh[3, 0])
    eig = np.array(eig); ca = np.array(ca)
    true_eig = E.dom_eig(np.eye(K) + B) if trend == 0 else None
    capped = float(np.mean(path[-1] >= 39.9))
    return {"dgp": dgp, "T": T, "reps": reps, "true_dominant_eig": true_eig,
            "mean_eig": float(eig.mean()), "P_eig_gt_1": float((eig > 1).mean()),
            "mean_coding_to_agentic": float(ca.mean()), "P_coding_to_agentic_gt_0.05": float((ca > 0.05).mean()),
            "true_coding_to_agentic": float(B[3, 0]), "share_dims_capped_last_rep": capped}


if __name__ == "__main__":
    import pandas as pd
    F = pd.read_csv(DATA / "frontier_monthly.csv", index_col=0)[E.DIMS].to_numpy()
    _, CHAT, _ = E.estimate_B(*E.design(F, trend=False))
    CHAT = CHAT - np.log(E.H)  # per-month rate for the continuous-time simulator
    U0 = F[0].copy()
    out = []
    for TREND in (False, True):
        for dgp in ("S", "M", "N"):
            for T in (28, 60, 120):
                res = run(dgp, T, reps=100, seed=7)
                res["estimator_trend"] = TREND
                out.append(res); print(res)
    (DATA / "synthetic.json").write_text(json.dumps(out, indent=1))
