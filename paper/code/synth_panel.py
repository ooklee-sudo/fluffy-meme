"""Step 8: Monte Carlo for the lab-panel design.

Each of L labs has its own capability stock u_l(t), driven by
    ln g_{l,t,i} = c_i + gamma_{l,i} + tau_t + sum_j B_ij u_{l,j}(t) + lambda * k_l(t) + eps
k_l(t) is the lab's own compute (log10 FLOP), growing at a lab-specific rate; tau_t is a common
trend shared by every lab. Labs release models at random dates; each release is observed on a
random subset of dimensions, below the lab's stock and with noise (as in synth.py).

DGPs
  N  : no spillovers (B diagonal), common accelerating trend, compute effect lambda = 0.3
  NK : as N, but the estimator does not see compute (omitted-variable stress test)
  M  : stable spillovers (dominant eig of A = 0.97), no common trend
  S  : explosive spillovers (dominant eig of A = 1.30), no common trend
Estimators
  pooled  : industry frontier (max over labs), linear trend, Section 6 estimator
  twfe    : lab x dimension and month x dimension fixed effects + own compute (Section 8)

Also writes one synthetic benchmark-level data set per DGP for the Bayesian simulation check.
"""
import json
import sys
import numpy as np
import pandas as pd
from pathlib import Path

import estimate as E
import panel as P

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
D = len(P.DIMS)
P_OBS = np.array([0.6, 0.6, 0.6, 0.3, 0.5])


def calib():
    est = json.loads((DATA / "estimates.json").read_text())
    Bhat = np.array(est["no_trend"]["B"])
    F = pd.read_csv(DATA / "frontier_monthly.csv", index_col=0)[E.DIMS].to_numpy()
    _, chat, _ = E.estimate_B(*E.design(F, trend=False))
    return Bhat, chat - np.log(E.H), F[0].copy()


def dgp_params(dgp, Bhat, chat):
    K = np.eye(D)
    if dgp == "S":
        return Bhat, chat, 0.0, 0.0
    if dgp == "M":
        return Bhat - (E.dom_eig(K + Bhat) - 0.97) * K, chat + 0.3, 0.0, 0.0
    return np.diag(np.diag(Bhat)), chat - 0.06 * 12, 0.06, 0.3          # N, NK


def simulate_labs(B, c, trend, lam, u0, T, L, rng, sub=10, cap=40.0):
    gam = rng.normal(0, 0.3, (L, D))
    k0 = rng.normal(0, 0.4, L); kg = rng.uniform(0.2, 0.8, L) / 12      # log10 FLOP per month
    u = u0[None] + rng.normal(0, 0.5, (L, D))
    U = np.empty((L, T, D)); k = k0[:, None] + kg[:, None] * np.arange(T)[None]
    U[:, 0] = u
    for t in range(1, T):
        e = rng.normal(0, 0.3, (L, D))
        for s in range(sub):
            tt = t - 1 + s / sub
            lg = c + gam + trend * tt + u @ B.T + lam * (k0 + kg * tt)[:, None] + e
            u = np.minimum(u + np.exp(np.clip(lg, -30, 3)) / sub, cap)
        U[:, t] = u
    return U, k


def releases(U, rng, rate=None):
    """Synthetic model releases: list of (lab, month, theta vector, observed mask)."""
    L, T, _ = U.shape
    rate = rng.uniform(0.3, 1.2, L) if rate is None else rate
    out = []
    for l in range(L):
        for t in range(T):
            for _ in range(rng.poisson(rate[l])):
                th = U[l, t] - rng.exponential(0.3, D) + rng.normal(0, 0.25, D)
                out.append((l, t, th, rng.random(D) < P_OBS))
    return out


def frontiers(rel, L, T):
    Ul = np.full((L, T, D), -np.inf)
    for l, t, th, ob in rel:
        Ul[l, t, ob] = np.maximum(Ul[l, t, ob], th[ob])
    Ul = np.maximum.accumulate(Ul, axis=1)
    Ul[~np.isfinite(Ul)] = np.nan
    G = np.nanmax(np.where(np.isfinite(Ul), Ul, -np.inf), axis=0)
    for d in range(D):                              # industry frontier: fill leading gaps
        f = np.argmax(np.isfinite(G[:, d])); G[:f, d] = G[f, d]
    return Ul, G


def one_rep(dgp, T, L, rng, Bhat, chat, u0):
    B, c, trend, lam = dgp_params(dgp, Bhat, chat)
    U, k = simulate_labs(B, c, trend, lam, u0, T, L, rng)
    Ul, G = frontiers(releases(U, rng), L, T)
    res = {}
    Bp, _, _ = E.estimate_B(*E.design(G, trend=True)); res["pooled"] = Bp
    X, Y, lab, mon, kk = P.panel_design(Ul, k)
    if len(X) > 30 and len(np.unique(lab)) > 2:
        Bt, _ = P.estimate_panel(X, Y, lab, mon, None if dgp == "NK" else kk, time_fe=True); res["twfe"] = Bt
    return res, B, U


def run(dgp, T, L, reps, seed):
    Bhat, chat, u0 = calib()
    rng = np.random.default_rng(seed)
    acc = {"pooled": [], "twfe": []}
    for r in range(reps):
        res, B, _ = one_rep(dgp, T, L, rng, Bhat, chat, u0)
        for k_, v in res.items():
            acc[k_].append(v)
    out = []
    true_eig = E.dom_eig(np.eye(D) + B) if dgp in ("S", "M") else None
    for est, Bs in acc.items():
        if not Bs:
            continue
        Bs = np.array(Bs); rho = np.array([E.dom_eig(np.eye(D) + b) for b in Bs])
        out.append({"dgp": dgp, "T": T, "L": L, "estimator": est, "reps": len(Bs), "true_dominant_eig": true_eig,
                    "true_coding_to_agentic": float(B[3, 0]),
                    "mean_eig": float(rho.mean()), "P_eig_gt_1": float((rho > 1).mean()),
                    "mean_coding_to_agentic": float(Bs[:, 3, 0].mean()),
                    "P_coding_to_agentic_gt_0.05": float((Bs[:, 3, 0] > 0.05).mean()),
                    "mean_offdiag": float(Bs[:, ~np.eye(D, dtype=bool)].mean())})
    return out


def synthetic_scores(dgp, T=35, seed=11):
    """Benchmark-level synthetic data (same format as scores_long.csv) for the Bayesian check.
    Uses the real labs' release counts, real benchmark loadings and a logit noise s.d. of 0.5."""
    Bhat, chat, u0 = calib()
    rng = np.random.default_rng(seed)
    B, c, trend, lam = dgp_params(dgp, Bhat, chat)
    L = len(P.LABS)
    U, k = simulate_labs(B, c, trend, lam, u0, T, L, rng)
    real = pd.read_csv(DATA / "scores_long.csv", parse_dates=["release"])
    real["lab"] = real.org.map(P.lab_of)
    g = P.grid()
    real = real[real.lab.isin(P.LABS) & (real.release >= g[0])]
    rate = real.groupby("lab").model.nunique().reindex(P.LABS).fillna(1).to_numpy() / T
    bp = pd.read_csv(DATA / "benchmark_params.csv")
    bp = bp[bp.benchmark.isin(real.benchmark.unique())]
    per_model = real.groupby("model").size().mean()
    rows = []
    for n, (l, t, th, ob) in enumerate(releases(U, rng, rate)):
        if not ob.any():
            continue
        nb = max(1, rng.poisson(per_model))
        cand = bp[bp.dim.isin(np.array(P.DIMS)[ob])]
        for _, b in cand.sample(min(nb, len(cand)), random_state=int(rng.integers(1e9))).iterrows():
            th_d = th[P.DIMS.index(b.dim)]
            rows.append({"model": f"syn{n}", "org": P.LABS[l], "release": g[t] + pd.Timedelta(days=10),
                         "benchmark": b.benchmark, "dim": b.dim, "y": b.a * th_d + b.c + rng.normal(0, 0.5)})
    return pd.DataFrame(rows), B, U, k


if __name__ == "__main__":
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    out = []
    for dgp in ("N", "NK", "M", "S"):
        for T in (35, 60, 120):
            if dgp == "S" and T > 35:
                continue                                   # explosive paths hit the numerical cap
            res = run(dgp, T, L=10, reps=reps, seed=21)
            for r in res:
                print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})
            out += res
    (DATA / "synthetic_panel.json").write_text(json.dumps(out, indent=1))
