"""Step 14: how strong must a common acceleration be to produce spurious explosions?

Worlds N (no spillovers) and M (stable spillovers, rho = 0.97) are both run with acceleration k.

World N of synth.py (no spillovers, own effects only) with the common acceleration k, in
ln du_i/dt = c_i + B_ii u_i + k t, varied from 0 upward. The intercept is lowered by 12k as in synth.py, so
average growth over the window is similar. For each k we apply the frontier estimator with a linear trend
at T = 28 months and record false-positive rates. Empirical anchors for k (per month) are written alongside:
the compute-implied acceleration lambda * (compute growth) from the latent-compute panel, and the frontier
trend estimates.
Usage: python synth_sweep.py [REPS]
"""
import sys
import json
import numpy as np
import pandas as pd
import estimate as E
import synth as SY

KS = [0.0, 0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.042, 0.05, 0.06, 0.075]


def main(reps=100, T=28, seed=7):
    F = pd.read_csv(SY.DATA / "frontier_monthly.csv", index_col=0)[E.DIMS].to_numpy()
    _, chat, _ = E.estimate_B(*E.design(F, trend=False))
    chat = chat - np.log(E.H)
    u0 = F[0].copy()
    est = json.loads((SY.DATA / "estimates.json").read_text())
    Bhat = np.array(est["no_trend"]["B"]); D = len(E.DIMS)
    worlds = {"N": (np.diag(np.diag(Bhat)), chat),                                        # no spillovers
              "M": (Bhat - (E.dom_eig(np.eye(D) + Bhat) - 0.97) * np.eye(D), chat + 0.3)}  # stable spillovers
    out = []
    for k in KS:
        row = {"k_per_month": k, "T": T, "reps": reps}
        for w, (B, c0) in worlds.items():
            rng = np.random.default_rng(seed)
            eig, ca = [], []
            for r in range(reps):
                path = SY.simulate_path(B, c0 - k * 12, u0, T, k)
                Bh, _, _ = E.estimate_B(*E.design(SY.noisy_frontier(path, rng), trend=True))
                eig.append(E.dom_eig(np.eye(D) + Bh)); ca.append(Bh[3, 0])
            eig, ca = np.array(eig), np.array(ca)
            sfx = "" if w == "N" else "_M"
            row.update({"P_eig_gt_1" + sfx: float((eig > 1).mean()), "mean_eig" + sfx: float(eig.mean()),
                        "P_eig_ge_1.24" + sfx: float((eig >= 1.24).mean()), "P_ca_gt_005" + sfx: float((ca > 0.05).mean())})
        out.append(row); print(row, flush=True)
    b = json.loads((SY.DATA / "bayes_panel_latentk.json").read_text())
    lam = np.array(b["lambda_median"]); r = b["compute_measurement"]["r_bar"]
    tr = np.array(est["trend_per_year"]) / 12
    anchors = {"compute_implied_mean": float(lam.mean() * r), "compute_implied_max": float(lam.max() * r),
               "frontier_trend_mean": float(tr.mean()), "frontier_trend_max": float(tr.max())}
    ca = SY.DATA / "common_accel.json"
    if ca.exists():
        a = json.loads(ca.read_text())
        anchors.update(month_effects_slope_median=a["mean_slope_median"], month_effects_slope_ci90=a["mean_slope_ci90"])
    print(anchors)
    (SY.DATA / "synthetic_sweep.json").write_text(json.dumps({"rows": out, "anchors": anchors}, indent=1))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 100)
