"""Step 10: calibration study of the Bayesian lab-panel model.

For each world (DGP) and replication we simulate a ten-lab economy, generate benchmark-level data
with the real labs' release counts and the real benchmarks' loadings, and generate compute data with
the real data's gaps:
  - a capacity index observed only for the lab-months where Epoch's data-centre series exists,
    with a lab-specific coverage offset and small noise;
  - training-run records at the real labs' (lab, month) positions, which sit below the lab's
    compute frontier by a random amount.
The panel model is then fitted twice on the same data set:
  "stale"  : compute = running maximum of training-run records (the Section 10 specification)
  "latent" : latent compute measured by both sources (Section 10.5)
Worlds (all with an own-compute effect lambda = 0.3 per log10 and lab-specific compute growth):
  N  : no spillovers (true rho = 0.93) and a common accelerating trend
  M  : stable spillovers (rho = 0.97, coding->agentic = 0.47)
  S  : mildly explosive spillovers (rho = 1.10)

Usage:  python calib.py worker DGP REP VARIANT   (one fit; writes data/calib/DGP_REP_VARIANT.json)
        python calib.py summary                  (aggregates into data/calibration.json)
"""
import os
import sys
import json
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = DATA / "calib"
D = 5
LAM = 0.3


def world(dgp):
    import estimate as E
    import synth_panel as SP
    Bhat, chat, u0 = SP.calib()
    K = np.eye(D)
    if dgp == "N":
        B = np.diag(np.diag(Bhat)); c = chat - 0.06 * 12; trend = 0.06
    elif dgp == "M":
        B = Bhat - (E.dom_eig(K + Bhat) - 0.97) * K; c = chat + 0.3; trend = 0.0
    else:  # S: mildly explosive
        B = Bhat - (E.dom_eig(K + Bhat) - 1.10) * K; c = chat + 0.1; trend = 0.0
    return B, c - LAM * 0.0, trend, u0


def make_dataset(dgp, rep):
    import panel as P
    import synth_panel as SP
    rng = np.random.default_rng(1000 * "NMS".index(dgp) + rep)
    B, c, trend, u0 = world(dgp)
    g = P.grid(); T = len(g); L = len(P.LABS)
    U, k = SP.simulate_labs(B, c, trend, LAM, u0, T, L, rng)
    # benchmark data with the real labs' release intensity
    real = pd.read_csv(DATA / "scores_long.csv", parse_dates=["release"])
    real["lab"] = real.org.map(P.lab_of)
    real = real[real.lab.isin(P.LABS) & (real.release >= g[0])]
    rate = real.groupby("lab").model.nunique().reindex(P.LABS).fillna(1).to_numpy() / T
    bp = pd.read_csv(DATA / "benchmark_params.csv")
    bp = bp[bp.benchmark.isin(real.benchmark.unique())]
    per_model = real.groupby("model").size().mean()
    rows = []
    for n, (l, t, th, ob) in enumerate(SP.releases(U, rng, rate)):
        if not ob.any():
            continue
        cand = bp[bp.dim.isin(np.array(P.DIMS)[ob])]
        nb = max(1, rng.poisson(per_model))
        for _, b in cand.sample(min(nb, len(cand)), random_state=int(rng.integers(1e9))).iterrows():
            rows.append({"model": f"syn{n}", "org": P.LABS[l], "release": g[t] + pd.Timedelta(days=10),
                         "benchmark": b.benchmark, "dim": b.dim,
                         "y": b.a * th[P.DIMS.index(b.dim)] + b.c + rng.normal(0, 0.5)})
    scores = pd.DataFrame(rows)
    # compute data with the real gaps
    cap_real = pd.read_csv(DATA / "lab_capacity.csv", index_col=0)[P.LABS].to_numpy().T
    runs_real = pd.read_csv(DATA / "lab_training_runs.csv")
    off = rng.normal(0, 0.3, L)
    cap = np.where(np.isfinite(cap_real), k + off[:, None] + rng.normal(0, 0.1, k.shape), np.nan)
    rl = runs_real.l.to_numpy(); rt = runs_real.t.to_numpy()
    rv = k[rl, rt] + 0.5 - rng.exponential(0.5, len(rl)) + rng.normal(0, 0.3, len(rl))
    runs = np.c_[rl, rt, rv]
    # stale index: running max of training runs, forward-filled, back-filled; labs without runs get the mean
    stale = np.full((L, T), np.nan)
    for l in range(L):
        for t in range(T):
            v = rv[(rl == l) & (rt <= t)]
            if len(v):
                stale[l, t] = v.max()
        f = np.where(np.isfinite(stale[l]))[0]
        if len(f):
            stale[l, :f[0]] = stale[l, f[0]]
    stale = np.where(np.isfinite(stale), stale, np.nanmean(stale))
    return scores, B, cap, runs, stale, k


def worker(dgp, rep, variant, warm=500):
    os.environ.setdefault("XLA_FLAGS", "--xla_force_host_platform_device_count=2")
    import bayes
    scores, B, cap, runs, stale, k = make_dataset(dgp, rep)
    if variant == "latent":
        data = bayes.build("panel", scores=scores, compute="latent", cap=cap, runs=runs)
    else:
        data = bayes.build("panel", scores=scores, compute="given", k_override=stale)
    mcmc = bayes.fit(data, warmup=warm, samples=warm, chains=2, seed=rep)
    res, rho, Bd = bayes.summarise(mcmc, data)
    true_rho = float(np.max(np.linalg.eigvals(np.eye(D) + B).real))
    ca = Bd[:, 3, 0]
    lam = np.asarray(mcmc.get_samples()["lambda"])
    r = {"dgp": dgp, "rep": rep, "variant": variant, "true_rho": true_rho, "true_ca": float(B[3, 0]),
         "rho_median": float(np.median(rho)), "rho_lo": float(np.percentile(rho, 5)), "rho_hi": float(np.percentile(rho, 95)),
         "P_rho_gt_1": float((rho > 1).mean()),
         "ca_median": float(np.median(ca)), "ca_lo": float(np.percentile(ca, 5)), "ca_hi": float(np.percentile(ca, 95)),
         "P_ca_gt_005": float((ca > 0.05).mean()),
         "lambda_mean_median": float(np.median(lam.mean(1))),
         "offdiag_mean_median": float(np.median(Bd[:, ~np.eye(D, dtype=bool)].mean(1))),
         "max_rhat_B": res["max_rhat_B"], "divergences": res["divergences"]}
    OUT.mkdir(exist_ok=True)
    (OUT / f"{dgp}_{rep}_{variant}.json").write_text(json.dumps(r))
    print(r, flush=True)


def summary():
    rs = [json.loads(f.read_text()) for f in sorted(OUT.glob("*.json"))]
    df = pd.DataFrame(rs)
    out = []
    for (dgp, var), x in df.groupby(["dgp", "variant"]):
        ok = x[x.max_rhat_B < 1.1]
        out.append({"dgp": dgp, "variant": var, "n": int(len(x)), "n_converged": int(len(ok)),
                    "true_rho": float(x.true_rho.iloc[0]), "true_ca": float(x.true_ca.iloc[0]),
                    "rho_median_mean": float(ok.rho_median.mean()),
                    "rho_cover90": float(((ok.rho_lo <= ok.true_rho) & (ok.true_rho <= ok.rho_hi)).mean()),
                    "P_rho_gt_1_mean": float(ok.P_rho_gt_1.mean()),
                    "share_P_rho_gt_1_above_0.9": float((ok.P_rho_gt_1 > 0.9).mean()),
                    "ca_median_mean": float(ok.ca_median.mean()),
                    "ca_cover90": float(((ok.ca_lo <= ok.true_ca) & (ok.true_ca <= ok.ca_hi)).mean()),
                    "P_ca_mean": float(ok.P_ca_gt_005.mean()),
                    "share_P_ca_above_0.9": float((ok.P_ca_gt_005 > 0.9).mean()),
                    "lambda_mean": float(ok.lambda_mean_median.mean())})
    (DATA / "calibration.json").write_text(json.dumps(out, indent=1))
    pd.set_option("display.width", 250)
    print(pd.DataFrame(out).round(3).to_string())


if __name__ == "__main__":
    if sys.argv[1] == "worker":
        worker(sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5]) if len(sys.argv) > 5 else 500)
    else:
        summary()
