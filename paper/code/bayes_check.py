"""Simulation check of the hierarchical Bayesian panel model.

Generates benchmark-level synthetic data from a known DGP (synth_panel.synthetic_scores), refits
bayes.model, and records whether the posterior recovers the truth. One data set per DGP: this is a
sanity check of the full pipeline, not a frequentist coverage study (each fit takes minutes).
"""
import json
import sys
import numpy as np
from pathlib import Path

import bayes
import synth_panel as SP

DATA = Path(__file__).resolve().parents[1] / "data"

if __name__ == "__main__":
    warm = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    out = []
    only = sys.argv[2].split(",") if len(sys.argv) > 2 else None
    out = json.loads((DATA / "bayes_check.json").read_text()) if only else []
    cells = [("N", "pooled", True), ("N", "panel", True), ("NK", "panel", False),
             ("M", "pooled", True), ("M", "panel", True), ("S", "pooled", True), ("S", "panel", True)]
    for dgp, version, sees_k in cells:
        if only and f"{dgp}-{version}" not in only:
            continue
        if True:
            scores, B, U, k = SP.synthetic_scores("N" if dgp == "NK" else dgp)
            # the panel model sees the synthetic labs' own compute, except in NK (compute omitted:
            # it is given the real labs' compute series, which is unrelated to the synthetic paths)
            data = bayes.build(version, scores=scores, k_override=k if (version == "panel" and sees_k) else None)
            mcmc = bayes.fit(data, warmup=warm, samples=warm, seed=5)
            res, rho, Bd = bayes.summarise(mcmc, data)
            r = {"dgp": dgp, "version": version, "model_sees_compute": bool(sees_k), "n_obs": data["n_obs"],
                 "true_dominant_eig": float(np.max(np.linalg.eigvals(np.eye(5) + B).real)),
                 "true_coding_to_agentic": float(B[3, 0]),
                 **{k_: res[k_] for k_ in ("dominant_eig_A_median", "dominant_eig_A_ci90", "P_dominant_eig_gt_1",
                                           "coding_to_agentic_median", "coding_to_agentic_ci90",
                                           "P_coding_to_agentic_gt_0.05", "divergences", "max_rhat_B")},
                 "mean_offdiag_median": float(np.median(Bd[:, ~np.eye(5, dtype=bool)].mean(1)))}
            print(r, flush=True)
            out = [o for o in out if not (o["dgp"] == dgp and o["version"] == version)] + [r]
            (DATA / "bayes_check.json").write_text(json.dumps(out, indent=1))
