"""Step 12: can time-varying human talent masquerade as a coding->agentic complementarity?

World T has no capability spillovers (B diagonal, as in world N) but a talent channel that mimics the
"coding revenue -> aggressive hiring" story:
  - each lab's log10 headcount h grows at a lab-specific base rate plus KAPPA times the lab's coding
    level six months earlier (relative to the cross-lab mean): labs that lead in coding hire faster;
  - headcount raises capability growth, mostly in the agentic dimension (MU).
Benchmark, compute and headcount data are generated with the real data's gaps (headcount is observed
with noise at the months of the real headcount reports). Each data set is fitted three ways:
  latent         : latent compute only (the paper's main specification)
  latent_staff   : + log10 headcount control
  latent_trend   : + lab-by-dimension linear trends
Usage:  python calib_talent.py worker REP VARIANT    |    python calib_talent.py summary
"""
import os
import sys
import json
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = DATA / "calib_talent"
D = 5
LAM = 0.3
KAPPA = 0.25 / 12          # log10 headcount per month, per SD of relative coding lead (~0.25 log10/yr)
LAG = 6                    # months from coding lead to hiring
MU = np.array([0.1, 0.1, 0.1, 0.6, 0.1])   # effect of log10 headcount on log growth, agentic-heavy


def simulate_talent(B, c, trend, lam, u0, T, L, rng, sub=10, cap=40.0):
    gam = rng.normal(0, 0.3, (L, D))
    k0 = rng.normal(0, 0.4, L); kg = rng.uniform(0.2, 0.8, L) / 12
    h0 = rng.normal(0, 0.4, L); hg = rng.uniform(0.15, 0.45, L) / 12      # base hiring 1.4x-2.8x per year
    u = u0[None] + rng.normal(0, 0.5, (L, D))
    U = np.empty((L, T, D)); H = np.empty((L, T)); h = h0.copy()
    k = k0[:, None] + kg[:, None] * np.arange(T)[None]
    U[:, 0] = u; H[:, 0] = h
    for t in range(1, T):
        lead = U[:, max(t - 1 - LAG, 0), 0]
        dh = hg + KAPPA * (lead - lead.mean())
        e = rng.normal(0, 0.3, (L, D))
        for s in range(sub):
            tt = t - 1 + s / sub
            lg = c + gam + trend * tt + u @ B.T + lam * (k0 + kg * tt)[:, None] + MU * h[:, None] + e
            u = np.minimum(u + np.exp(np.clip(lg, -30, 3)) / sub, cap)
            h = h + dh / sub
        U[:, t] = u; H[:, t] = h
    return U, k, H


def make_dataset(rep):
    import calib
    import synth_panel as SP
    import bayes
    store = {}
    orig = SP.simulate_labs

    def patched(B, c, trend, lam, u0, T, L, rng, **kw):
        U, k, H = simulate_talent(B, c, trend, lam, u0, T, L, rng)
        store["H"] = H
        return U, k
    SP.simulate_labs = patched
    try:
        rng_seed_rep = 5000 + rep
        scores, B, cap, runs, stale, k = calib.make_dataset("N", rng_seed_rep)
    finally:
        SP.simulate_labs = orig
    H = store["H"]
    L, T = H.shape
    obs = bayes.staff_obs()
    rng = np.random.default_rng(9000 + rep)
    rows = []
    for l, t, _ in obs:
        tt = int(min(max(t, 0), T - 1))
        rows.append([l, tt, H[int(l), tt] + rng.normal(0, 0.05)])
    staff = bayes.staff_series(np.array(rows), L, T)
    return scores, B, cap, runs, staff, H


def worker(rep, variant, warm=500):
    os.environ.setdefault("XLA_FLAGS", "--xla_force_host_platform_device_count=2")
    import bayes
    scores, B, cap, runs, staff, H = make_dataset(rep)
    data = bayes.build("panel", scores=scores, compute="latent", cap=cap, runs=runs, staff=staff,
                       use_staff=(variant == "latent_staff"), use_trend=(variant == "latent_trend"))
    mcmc = bayes.fit(data, warmup=warm, samples=warm, chains=2, seed=rep)
    res, rho, Bd = bayes.summarise(mcmc, data)
    ca = Bd[:, 3, 0]
    r = {"rep": rep, "variant": variant, "true_rho": float(np.max(np.linalg.eigvals(np.eye(D) + B).real)),
         "true_ca": float(B[3, 0]), "rho_median": float(np.median(rho)), "P_rho_gt_1": float((rho > 1).mean()),
         "ca_median": float(np.median(ca)), "P_ca_gt_005": float((ca > 0.05).mean()),
         "P_ca_gt_mean_other_offdiag": res["P_ca_gt_mean_other_offdiag"],
         "ca_minus_other_median": res["ca_minus_mean_other_offdiag_median"],
         "max_rhat_B": res["max_rhat_B"], "divergences": res["divergences"],
         "hiring_dispersion_log10_per_yr": float(np.std((H[:, -1] - H[:, 0]) / (H.shape[1] / 12)))}
    OUT.mkdir(exist_ok=True)
    (OUT / f"T_{rep}_{variant}.json").write_text(json.dumps(r))
    print(r, flush=True)


def summary():
    import pandas as pd
    df = pd.DataFrame([json.loads(f.read_text()) for f in sorted(OUT.glob("*.json"))])
    out = []
    for v, x in df.groupby("variant"):
        ok = x[x.max_rhat_B < 1.1]
        out.append({"variant": v, "n": int(len(x)), "n_converged": int(len(ok)),
                    "ca_median_mean": float(ok.ca_median.mean()), "ca_median_max": float(ok.ca_median.max()),
                    "P_ca_mean": float(ok.P_ca_gt_005.mean()),
                    "share_P_ca_above_0.9": float((ok.P_ca_gt_005 > 0.9).mean()),
                    "P_ca_gt_other_mean": float(ok.P_ca_gt_mean_other_offdiag.mean()),
                    "share_P_ca_gt_other_above_0.9": float((ok.P_ca_gt_mean_other_offdiag > 0.9).mean()),
                    "P_rho_mean": float(ok.P_rho_gt_1.mean())})
    (DATA / "calibration_talent.json").write_text(json.dumps(out, indent=1))
    print(pd.DataFrame(out).round(3).to_string())


if __name__ == "__main__":
    if sys.argv[1] == "worker":
        worker(int(sys.argv[2]), sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 500)
    else:
        summary()
