"""Aggregate case-study results over seeds: mean, standard deviation and 95% confidence interval.

Usage: python3 aggregate.py  (reads results/*.json, writes results/summary.json and fig_case_study.png)
"""
import glob
import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262}
MODELS = ["pythia-70m", "pythia-160m", "pythia-410m", "qwen2.5-0.5b"]
NAMES = {"pythia-70m": "Pythia-70M", "pythia-160m": "Pythia-160M", "pythia-410m": "Pythia-410M", "qwen2.5-0.5b": "Qwen2.5-0.5B"}


def msd(xs):
    xs = np.array([x for x in xs if x is not None], float)
    n = len(xs)
    if n == 0:
        return None
    m = float(xs.mean())
    sd = float(xs.std(ddof=1)) if n > 1 else 0.0
    half = T975.get(n - 1, 1.96) * sd / math.sqrt(n) if n > 1 else 0.0
    return {"mean": m, "sd": sd, "ci95": [m - half, m + half], "n": n}


def main():
    runs = defaultdict(list)
    for f in sorted(glob.glob(str(HERE / "results" / "*_seed*.json"))):
        if "smoke" in f:
            continue
        r = json.load(open(f))
        runs[(r["world"], r["model"])].append(r)
    out = {}
    for (world, model), rs in sorted(runs.items()):
        key = f"{world}/{model}"
        s = {"seeds": sorted(r["seed"] for r in rs), "params": rs[0]["params_total"], "unit": rs[0]["unit"],
             "deploy_epochs": msd([r["deploy_epochs"] for r in rs]),
             "deploy_min_accuracy": msd([min(r["deploy_accuracy"].values()) for r in rs]),
             "slope_no_retrieval": msd([r["slope_no_retrieval"][0] for r in rs]),
             "r2_no_retrieval": msd([r["slope_no_retrieval"][2] for r in rs]),
             "slope_retrieval": msd([r["slope_retrieval"][0] for r in rs]),
             "r2_retrieval": msd([r["slope_retrieval"][2] for r in rs]),
             "absorbed_share": msd([r["absorbed_share"] for r in rs]),
             "intercept_no_retrieval": msd([r["slope_no_retrieval"][1] for r in rs]),
             "runtime_min": msd([r["runtime_s"] / 60 for r in rs]),
             "environment": rs[0]["environment"], "mechanisms": {}}
        for m in ("edit", "lora", "full"):
            def per_seed(fn):
                return [float(np.mean([fn(x) for x in r["mechanisms"][m]])) for r in rs]
            s["mechanisms"][m] = {
                "total_before": msd(per_seed(lambda x: x["total_before"])),
                "total_after": msd(per_seed(lambda x: x["total_after"])),
                "error_removed": msd(per_seed(lambda x: x["total_before"] - x["total_after"])),
                "retention_change": msd(per_seed(lambda x: x["static_after"] - x["static_before"])),
                "cost5": msd(per_seed(lambda x: x["cost5"])),
                "cost6": msd(per_seed(lambda x: x["cost6"])),
                "removed_per_1000_cost5": msd(per_seed(lambda x: 1000 * (x["total_before"] - x["total_after"]) / max(x["cost5"], 1e-9))),
                "removed_per_1000_cost6": msd(per_seed(lambda x: 1000 * (x["total_before"] - x["total_after"]) / max(x["cost6"], 1e-9))),
            }
        out[key] = s
        print(f"{key:28s} n={len(rs)} slope {s['slope_no_retrieval']['mean']:.3f}±{s['slope_no_retrieval']['sd']:.3f} "
              f"-> {s['slope_retrieval']['mean']:.3f}±{s['slope_retrieval']['sd']:.3f}; absorbed "
              f"{s['absorbed_share']['mean']:.3f} [{s['absorbed_share']['ci95'][0]:.3f}, {s['absorbed_share']['ci95'][1]:.3f}]")
        for m, v in s["mechanisms"].items():
            print(f"    {m:5s} removed {v['error_removed']['mean']:6.2f}±{v['error_removed']['sd']:.2f} pp, retention "
                  f"{v['retention_change']['mean']:+6.2f}±{v['retention_change']['sd']:.2f}, cost5 {v['cost5']['mean']:7.1f}, cost6 {v['cost6']['mean']:7.1f}")
    json.dump(out, open(HERE / "results" / "summary.json", "w"), indent=1)
    plot(runs)


def plot(runs):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "serif", "font.size": 8.5, "axes.linewidth": 0.8})
    worlds = [w for w in ("synthetic", "wikidata") if any(k[0] == w for k in runs)]
    fig, axes = plt.subplots(1, len(worlds), figsize=(7.0, 2.9), dpi=300, squeeze=False)
    styles = {"pythia-70m": ("o", "-"), "pythia-160m": ("s", "--"), "pythia-410m": ("^", "-."), "qwen2.5-0.5b": ("D", ":")}
    for ax, w in zip(axes[0], worlds):
        for model in MODELS:
            rs = runs.get((w, model))
            if not rs:
                continue
            t = rs[0]["trajectory"]["t"]
            for cond, color in (("no_retrieval", "black"), ("retrieval", "0.55")):
                y = np.array([r["trajectory"][cond] for r in rs])
                y = y - y[:, :1]                       # staleness = error minus the error at t = 0
                mk, ls = styles[model]
                ax.plot(t, y.mean(0), ls=ls, marker=mk, ms=2.8, markevery=4, color=color, lw=1.0, mfc="white",
                        label=f"{NAMES[model]}{'' if cond == 'no_retrieval' else ', retrieval'}")
        ax.set_xlabel("Days since deployment" if w == "synthetic" else "Months since deployment (1 January 2020)")
        ax.set_ylabel("Staleness (pp)")
        ax.set_title("(a) Synthetic world" if w == "synthetic" else "(b) Wikidata world", fontsize=8.5)
        ax.grid(True, lw=0.3, color="0.85")
        ax.set_xlim(0, 60)
    h, l = axes[0][0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=4, frameon=False, fontsize=7)
    fig.tight_layout(rect=(0, 0.17, 1, 1))
    fig.savefig(HERE / "results" / "fig_case_study.png")


if __name__ == "__main__":
    main()
