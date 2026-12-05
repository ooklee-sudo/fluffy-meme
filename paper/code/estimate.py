"""Step 3-4: frontier capability series and estimation of the coupling matrix.

Theory (Section 3): ln du_i/dt = c_i + sum_j B_ij u_j + lambda_i ln K_t,  with B = A - I.
Empirical analogue on a monthly grid with an h-month forward difference:
    E[ u_i(t+h) - u_i(t) | u(t) ] = exp( c_i + sum_j B_ij u_j(t) [+ l_i lnK(t)] )
estimated equation by equation with ridge-penalised Poisson pseudo-maximum likelihood (PPML),
which accepts the many zero increments produced by a running-maximum frontier.
"""
import json
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DIMS = ["coding", "math", "knowledge", "agentic", "visual"]
MIN_OBS = 2          # a model enters a dimension's frontier only with >= 2 benchmark results there
H = 3                # forward-difference horizon (months)
RIDGE = 1.0          # L2 penalty on B (not on intercepts)


def frontier(lat: pd.DataFrame, start="2024-08-01", end="2026-11-01") -> pd.DataFrame:
    grid = pd.date_range(start, end, freq="MS")
    out = {}
    for d in DIMS:
        x = lat[lat["n_" + d] >= MIN_OBS][["release", d]].dropna().sort_values("release")
        out[d] = [x.loc[x.release < g + pd.offsets.MonthBegin(1), d].max() for g in grid]
    return pd.DataFrame(out, index=grid)


def compute_frontier(grid) -> pd.Series:
    m = pd.read_csv(DATA / "raw" / "all_ai_models.csv", low_memory=False,
                    usecols=["Publication date", "Training compute (FLOP)"])
    m["date"] = pd.to_datetime(m["Publication date"], errors="coerce")
    m = m.dropna()
    return pd.Series([np.log10(m.loc[m.date < g + pd.offsets.MonthBegin(1), "Training compute (FLOP)"].max())
                      for g in grid], index=grid, name="log10K")


def design(F, K=None, trend=True):
    """Regressors: levels u(t) [+ log10 compute] [+ linear time trend, the theory's lambda*kappa*t]."""
    U = F.to_numpy() if hasattr(F, "to_numpy") else np.asarray(F)
    X = U[:-H]
    Y = U[H:] - U[:-H]
    cols = [X]
    if K is not None:
        cols.append(np.asarray(K)[:-H, None])
    if trend:
        cols.append((np.arange(len(X)) / 12.0)[:, None])
    return np.hstack(cols), Y


def ppml(z: np.ndarray, y: np.ndarray, ridge: float = RIDGE, iters: int = 200) -> np.ndarray:
    """Poisson pseudo-ML with intercept; IRLS / Newton with L2 penalty on slopes."""
    X = np.c_[np.ones(len(z)), z]
    beta = np.zeros(X.shape[1]); beta[0] = np.log(max(y.mean(), 1e-6))
    P = np.eye(X.shape[1]) * ridge; P[0, 0] = 0
    for _ in range(iters):
        mu = np.exp(np.clip(X @ beta, -30, 30))
        g = X.T @ (y - mu) - P @ beta
        Hs = X.T @ (X * mu[:, None]) + P
        step = np.linalg.solve(Hs, g)
        beta += step
        if np.max(np.abs(step)) < 1e-9:
            break
    return beta


def ppml_metzler(z, y, i, ridge=RIDGE):
    """PPML with off-diagonal slopes constrained >= 0 (theory: spillovers are non-negative).
    Column i of z is the own level (unconstrained); extra columns beyond k are unconstrained."""
    from scipy.optimize import minimize
    X = np.c_[np.ones(len(z)), z]
    p = X.shape[1]
    k = z.shape[1]
    def f(b):
        eta = np.clip(X @ b, -30, 30); mu = np.exp(eta)
        val = np.sum(mu - y * eta) + 0.5 * ridge * np.sum(b[1:] ** 2)
        g = X.T @ (mu - y); g[1:] += ridge * b[1:]
        return val, g
    b0 = ppml(z, y, ridge)
    bounds = [(None, None)] + [((None, None) if (j == i or j >= Y_K[0]) else (0.0, None)) for j in range(k)]
    b0 = np.array([min(max(v, lo if lo is not None else -np.inf), np.inf) for v, (lo, _) in zip(b0, bounds)])
    r = minimize(f, b0, jac=True, method="L-BFGS-B", bounds=bounds)
    return r.x


Y_K = [len(DIMS)]


def estimate_B(Z, Y, ridge=RIDGE, metzler=True):
    k = Y.shape[1]
    Y_K[0] = k
    if metzler:
        coefs = np.array([ppml_metzler(Z, Y[:, i], i, ridge) for i in range(k)])
    else:
        coefs = np.array([ppml(Z, Y[:, i], ridge) for i in range(k)])  # rows: equation i
    return coefs[:, 1:1 + k], coefs[:, 0], coefs[:, 1 + k:]


def dom_eig(A):
    return float(np.max(np.linalg.eigvals(A).real))


def block_bootstrap(Z, Y, reps=1000, block=6, seed=1, ridge=RIDGE, metzler=True):
    rng = np.random.default_rng(seed)
    n = len(Z); k = Y.shape[1]
    Bs, rhos = [], []
    starts = np.arange(n - block + 1)
    for _ in range(reps):
        idx = np.concatenate([np.arange(s, s + block) for s in rng.choice(starts, int(np.ceil(n / block)))])[:n]
        B, _, _ = estimate_B(Z[idx], Y[idx], ridge, metzler)
        Bs.append(B); rhos.append(dom_eig(np.eye(k) + B))
    return np.array(Bs), np.array(rhos)


if __name__ == "__main__":
    lat = pd.read_csv(DATA / "latent_capability.csv", parse_dates=["release"])
    F = frontier(lat)
    K = compute_frontier(F.index)
    F.join(K).to_csv(DATA / "frontier_monthly.csv", index_label="month")
    Z, Y = design(F)
    B, c, trend_coef = estimate_B(Z, Y)
    Bs, rhos = block_bootstrap(Z, Y)
    lo, hi = np.percentile(Bs, [5, 95], axis=0)
    A = np.eye(len(DIMS)) + B
    res = {
        "dims": DIMS, "n_obs": int(len(Z)), "horizon_months": H, "ridge": RIDGE,
        "trend_per_year": trend_coef.ravel().round(4).tolist(), "c": c.round(4).tolist(),
        "B": B.round(4).tolist(), "B_lo90": lo.round(4).tolist(), "B_hi90": hi.round(4).tolist(),
        "A": A.round(4).tolist(), "dominant_eig_A": dom_eig(A),
        "dominant_eig_A_ci90": np.percentile(rhos, [5, 95]).round(4).tolist(),
        "P_dominant_eig_gt_1": float((rhos > 1).mean()),
        "share_positive_offdiag": {f"{DIMS[i]}<-{DIMS[j]}": float((Bs[:, i, j] > 0).mean())
                                   for i in range(len(DIMS)) for j in range(len(DIMS)) if i != j},
    }
    # robustness -1: no trend term (the naive specification)
    BN, _, _ = estimate_B(*design(F, trend=False))
    BsN, rhosN = block_bootstrap(*design(F, trend=False), reps=500)
    res["no_trend"] = {"B": BN.round(4).tolist(), "dominant_eig_A": dom_eig(np.eye(len(DIMS)) + BN),
                       "dominant_eig_A_ci90": np.percentile(rhosN, [5, 95]).round(4).tolist(),
                       "P_dominant_eig_gt_1": float((rhosN > 1).mean())}
    # robustness 0: unconstrained PPML
    BU, _, _ = estimate_B(Z, Y, metzler=False)
    BsU, rhosU = block_bootstrap(Z, Y, reps=500, metzler=False)
    res["unconstrained"] = {"B": BU.round(4).tolist(), "dominant_eig_A": dom_eig(np.eye(len(DIMS)) + BU),
                            "dominant_eig_A_ci90": np.percentile(rhosU, [5, 95]).round(4).tolist(),
                            "P_dominant_eig_gt_1": float((rhosU > 1).mean())}
    # robustness 1: add log frontier training compute
    BK, _, lK = estimate_B(*design(F, K))
    res["with_compute"] = {"B": BK.round(4).tolist(), "lambda_log10K": lK[:, 0].round(4).tolist(),
                           "trend_per_year": lK[:, 1].round(4).tolist(),
                           "dominant_eig_A": dom_eig(np.eye(len(DIMS)) + BK)}
    # robustness 2: other horizons / penalties
    rob = {}
    for h in (1, 3, 6):
        for r in (0.3, 1.0, 3.0):
            globals()["H"] = h
            Bh, _, _ = estimate_B(*design(F), ridge=r)
            rob[f"h{h}_ridge{r}"] = {"dominant_eig_A": round(dom_eig(np.eye(len(DIMS)) + Bh), 4),
                                     "coding_to_others_mean": round(float(np.mean(Bh[1:, 0])), 4)}
    globals()["H"] = 3
    res["robustness"] = rob
    (DATA / "estimates.json").write_text(json.dumps(res, indent=1))
    np.save(DATA / "bootstrap_B.npy", Bs)
    pd.set_option("display.width", 200)
    print("n obs per equation:", len(Z))
    print("B (rows = growth of dim i, cols = level of dim j):")
    print(pd.DataFrame(B, index=DIMS, columns=DIMS).round(3))
    print("90% lower:\n", pd.DataFrame(lo, index=DIMS, columns=DIMS).round(3))
    print("90% upper:\n", pd.DataFrame(hi, index=DIMS, columns=DIMS).round(3))
    print("dominant eig(A) =", round(res["dominant_eig_A"], 3), "CI90", res["dominant_eig_A_ci90"],
          "P(>1) =", res["P_dominant_eig_gt_1"])
    print("with compute:", res["with_compute"])
    print("robustness:", json.dumps(rob))
