"""Step 13: sensitivity of the H1 estimate to the assignment of benchmarks to capabilities.

For each alternative assignment we refit the first-stage latent model (latent.py) and the paper's main
specification, the Bayesian developer panel with latent compute (COMPUTE=latent bayes.py panel), and record
the coding->agentic coefficient and the H2 criterion. Nothing in data/ used by the main analysis is
overwritten; results go to data/sensitivity/<variant>.json.

Usage:  python sensitivity.py worker VARIANT [WARMUP]   |   python sensitivity.py summary
"""
import os
import sys
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = DATA / "sensitivity"

BOUNDARY = ["SWE-Bench verified", "METR Time Horizons", "Terminal Bench"]
VARIANTS = {
    # name: (label, {benchmark: new dimension or None to drop})
    "swe_to_agentic": ("SWE-bench Verified moved to agentic", {"SWE-Bench verified": "agentic"}),
    "metr_to_agentic": ("METR time horizons moved to agentic", {"METR Time Horizons": "agentic"}),
    "boundary_to_agentic": ("SWE-bench Verified, METR, Terminal-Bench moved to agentic",
                            {b: "agentic" for b in BOUNDARY}),
    "boundary_dropped": ("SWE-bench Verified, METR, Terminal-Bench dropped", {b: None for b in BOUNDARY}),
    "narrow_agentic": ("Agentic restricted to computer-use and work tasks",
                       {b: None for b in ["Balrog", "SpireClimb", "Mystery Game Puzzles", "DeepResearch Bench"]}),
    "narrow_coding": ("Coding restricted to software engineering",
                      {b: None for b in ["Cybench", "ExploitBench", "PostTrainBench", "WeirdML", "WeirdML v3"]}),
}


def alt_scores(change):
    import latent
    dim_of = dict(latent.DIM_OF)
    for b, d in change.items():
        if d is None:
            dim_of.pop(b, None)
        else:
            dim_of[b] = d
    old = latent.DIM_OF
    latent.DIM_OF = dim_of
    try:
        df = latent.load_long()
        _, bpar, rmse, r2 = latent.fit_latent(df)
    finally:
        latent.DIM_OF = old
    return df, bpar, rmse, r2


def worker(variant, warm=1000):
    import numpy as np
    os.environ["COMPUTE"] = "latent"
    import bayes
    label, change = VARIANTS[variant]
    df, bpar, rmse, r2 = alt_scores(change)
    data = bayes.build("panel", scores=df, bpar=bpar, compute="latent")
    mcmc = bayes.fit(data, warmup=warm, samples=warm)
    res, rho, B = bayes.summarise(mcmc, data)
    ca = B[:, 3, 0]
    r = {"variant": variant, "label": label,
         "n_benchmarks": {d: int(n) for d, n in bpar.groupby("dim").size().items()},
         "first_stage_rmse": rmse, "first_stage_r2": r2, "n_obs_panel": int(data["n_obs"]),
         "ca_median": float(np.median(ca)), "ca_ci90": [float(x) for x in np.percentile(ca, [5, 95])],
         "P_ca_gt_005": float((ca > 0.05).mean()),
         "rho_median": float(np.median(rho)), "P_rho_gt_1": float((rho > 1).mean()),
         "max_rhat_B": res["max_rhat_B"], "divergences": res["divergences"]}
    OUT.mkdir(exist_ok=True)
    (OUT / f"{variant}.json").write_text(json.dumps(r, indent=1))
    print(json.dumps(r, indent=1), flush=True)


def summary():
    import pandas as pd
    base = json.loads((DATA / "bayes_panel_latentk.json").read_text())
    rows = [{"variant": "baseline", "label": "Baseline (Section 4.1)",
             "ca_median": base["coding_to_agentic_median"], "ca_ci90": base["coding_to_agentic_ci90"],
             "P_ca_gt_005": base["P_coding_to_agentic_gt_0.05"]}]
    rows += [json.loads((OUT / f"{v}.json").read_text()) for v in VARIANTS if (OUT / f"{v}.json").exists()]
    df = pd.DataFrame(rows)
    (DATA / "sensitivity_benchmarks.json").write_text(df.to_json(orient="records", indent=1))
    print(df.drop(columns=[c for c in ("label",) if c in df]).round(3).to_string())


if __name__ == "__main__":
    if sys.argv[1] == "worker":
        worker(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1000)
    else:
        summary()
