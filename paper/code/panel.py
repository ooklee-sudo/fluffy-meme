"""Step 6: lab-level panel and a two-way fixed-effects estimator of the coupling matrix.

Identification idea (Section 8). A common trend - compute growth shared by every lab, a
shared algorithmic advance, benchmark saturation - moves all labs together in month t and is
absorbed by a month x dimension effect alpha_{t,i}. Recursive self-improvement in the sense of
the theory is a within-lab channel: a lab's own coding capability speeds up the lab's own
progress in other dimensions. With labs indexed by l,

    E[ u_{l,i}(t+h) - u_{l,i}(t) ] = exp( gamma_{l,i} + alpha_{t,i} + sum_j B_ij u_{l,j}(t) + lambda_i k_l(t) )

where k_l(t) is the lab's own frontier training compute (log10 FLOP). B is identified from
cross-lab differences in levels within the same month, which a common trend cannot produce.
"""
import json
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DIMS = ["coding", "math", "knowledge", "agentic", "visual"]
LABS = ["OpenAI", "Anthropic", "Google DeepMind", "Alibaba", "DeepSeek", "Meta AI", "xAI",
        "Mistral AI", "Moonshot", "Z.ai (Zhipu AI)"]
START, END = "2024-01-01", "2026-11-01"
MIN_OBS = 2
H = 3
RIDGE = 1.0


def lab_of(org):
    s = str(org).split(",")[0].strip()
    return {"Google": "Google DeepMind"}.get(s, s)


def grid():
    return pd.date_range(START, END, freq="MS")


def lab_compute(g=None):
    """k[l, t]: log10 of the largest training run the lab had published by month t.
    Forward-filled; months before the lab's first record take its first record."""
    g = grid() if g is None else g
    m = pd.read_csv(DATA / "raw" / "all_ai_models.csv", low_memory=False,
                    usecols=["Organization", "Publication date", "Training compute (FLOP)"])
    m["lab"] = m.Organization.map(lab_of)
    m["date"] = pd.to_datetime(m["Publication date"], errors="coerce")
    m = m.dropna(subset=["date", "Training compute (FLOP)"])
    k = np.full((len(LABS), len(g)), np.nan)
    for li, lab in enumerate(LABS):
        x = m[m.lab == lab]
        for ti, t in enumerate(g):
            v = x.loc[x.date < t + pd.offsets.MonthBegin(1), "Training compute (FLOP)"]
            if len(v):
                k[li, ti] = np.log10(v.max())
        first = np.where(np.isfinite(k[li]))[0]
        k[li, :first[0]] = k[li, first[0]] if len(first) else np.nan
    return k


def lab_frontiers(lat):
    """U[l, t, d]: running max of the lab's own models' latent capability (NaN before first entry)."""
    g = grid()
    U = np.full((len(LABS), len(g), len(DIMS)), np.nan)
    for li, lab in enumerate(LABS):
        x = lat[lat.lab == lab]
        for di, d in enumerate(DIMS):
            y = x[x["n_" + d] >= MIN_OBS][["release", d]].dropna()
            for ti, t in enumerate(g):
                v = y.loc[y.release < t + pd.offsets.MonthBegin(1), d]
                if len(v):
                    U[li, ti, di] = v.max()
    return U


def panel_design(U, k=None, h=H):
    """Stack lab-month rows with all five levels observed. Returns levels X, increments Y,
    lab index, month index, compute."""
    L, T, D = U.shape
    rows = []
    for l in range(L):
        for t in range(T - h):
            x, y = U[l, t], U[l, t + h] - U[l, t]
            if np.all(np.isfinite(x)) and np.all(np.isfinite(y)):
                rows.append((l, t, x, y, np.nan if k is None else k[l, t]))
    lab = np.array([r[0] for r in rows]); mon = np.array([r[1] for r in rows])
    X = np.array([r[2] for r in rows]); Y = np.array([r[3] for r in rows])
    kk = np.array([r[4] for r in rows])
    return X, Y, lab, mon, kk


def fe_dummies(idx, drop_first=True):
    lv = np.unique(idx)
    M = (idx[:, None] == lv[None, :]).astype(float)
    return M[:, 1:] if drop_first else M


def ppml_fe(X, y, lab, mon, kk=None, own=None, ridge=RIDGE, metzler=True, time_fe=True, trend=False):
    """Poisson PML for one equation with lab and (optionally) month fixed effects.
    Slopes on the five levels are ridge-penalised; fixed effects get a tiny penalty for stability.
    Off-diagonal level slopes are constrained >= 0 when metzler=True."""
    parts = [np.ones((len(y), 1)), X]
    pen = [0.0] + [ridge] * X.shape[1]
    bounds = [(None, None)] + [((None, None) if (j == own or not metzler) else (0.0, None)) for j in range(X.shape[1])]
    extra = []
    if kk is not None:
        extra.append(kk[:, None])
    if trend:
        extra.append((mon / 12.0)[:, None])
    for e in extra:
        parts.append(e); pen.append(1e-4); bounds.append((None, None))
    for Dm in [fe_dummies(lab)] + ([fe_dummies(mon)] if time_fe else []):
        if Dm.shape[1]:
            parts.append(Dm); pen += [1e-3] * Dm.shape[1]; bounds += [(None, None)] * Dm.shape[1]
    Z = np.hstack(parts); P = np.array(pen)

    def f(b):
        eta = np.clip(Z @ b, -30, 30); mu = np.exp(eta)
        return np.sum(mu - y * eta) + 0.5 * np.sum(P * b * b), Z.T @ (mu - y) + P * b

    b0 = np.zeros(Z.shape[1]); b0[0] = np.log(max(y.mean(), 1e-6))
    r = minimize(f, b0, jac=True, method="L-BFGS-B", bounds=bounds, options={"maxiter": 2000})
    return r.x


def estimate_panel(X, Y, lab, mon, kk=None, **kw):
    D = Y.shape[1]
    B = np.zeros((D, D)); lam = np.full(D, np.nan)
    for i in range(D):
        b = ppml_fe(X, Y[:, i], lab, mon, kk, own=i, **kw)
        B[i] = b[1:1 + D]
        if kk is not None:
            lam[i] = b[1 + D]
    return B, lam


def dom_eig(B):
    return float(np.max(np.linalg.eigvals(np.eye(len(B)) + B).real))


def month_block_bootstrap(X, Y, lab, mon, kk, reps=300, block=6, seed=3, **kw):
    """Resample blocks of calendar months (all labs together), keeping cross-lab structure."""
    rng = np.random.default_rng(seed)
    months = np.unique(mon); n = len(months)
    starts = np.arange(n - block + 1)
    Bs = []
    for _ in range(reps):
        pick = np.concatenate([months[s:s + block] for s in rng.choice(starts, int(np.ceil(n / block)))])[:n]
        idx = np.concatenate([np.where(mon == m)[0] for m in pick])
        newmon = np.concatenate([np.full((mon == m).sum(), j) for j, m in enumerate(pick)])
        B, _ = estimate_panel(X[idx], Y[idx], lab[idx], newmon, None if kk is None else kk[idx], **kw)
        Bs.append(B)
    return np.array(Bs)


def load_lat():
    lat = pd.read_csv(DATA / "latent_capability.csv", parse_dates=["release"])
    lat["lab"] = lat.org.map(lab_of)
    return lat


if __name__ == "__main__":
    lat = load_lat()
    U = lab_frontiers(lat); k = lab_compute()
    np.savez(DATA / "lab_panel.npz", U=U, k=k, labs=np.array(LABS), months=grid().strftime("%Y-%m").to_numpy())
    X, Y, lab, mon, kk = panel_design(U, k)
    print("panel rows:", len(X), "labs:", sorted(set(np.array(LABS)[lab])))
    out = {"n_rows": int(len(X)), "labs_used": sorted(set(np.array(LABS)[lab].tolist())), "horizon_months": H}
    specs = {
        "twfe_compute": dict(kk=kk, time_fe=True),
        "twfe": dict(kk=None, time_fe=True),
        "lab_fe_trend": dict(kk=kk, time_fe=False, trend=True),   # no month effects: comparable to pooled spec
    }
    for name, s in specs.items():
        kk_ = s.pop("kk")
        B, lam = estimate_panel(X, Y, lab, mon, kk_, **s)
        Bs = month_block_bootstrap(X, Y, lab, mon, kk_, **s)
        rho = np.array([dom_eig(b) for b in Bs])
        lo, hi = np.percentile(Bs, [5, 95], axis=0)
        out[name] = {"B": B.round(4).tolist(), "B_lo90": lo.round(4).tolist(), "B_hi90": hi.round(4).tolist(),
                     "dominant_eig_A": dom_eig(B), "dominant_eig_A_ci90": np.percentile(rho, [5, 95]).round(4).tolist(),
                     "P_dominant_eig_gt_1": float((rho > 1).mean()),
                     "coding_to_agentic": float(B[3, 0]),
                     "coding_to_agentic_ci90": [float(lo[3, 0]), float(hi[3, 0])],
                     "lambda_log10K": None if kk_ is None else lam.round(4).tolist()}
        print(name, "eig", round(dom_eig(B), 3), out[name]["dominant_eig_A_ci90"], "P>1", out[name]["P_dominant_eig_gt_1"],
              "c->a", round(B[3, 0], 3), out[name]["coding_to_agentic_ci90"])
        print(pd.DataFrame(B, index=DIMS, columns=DIMS).round(3))
    (DATA / "panel_estimates.json").write_text(json.dumps(out, indent=1))
