"""Confidence intervals and statistical tests for the case study (reviewer 3, second round, comments 6 and 8).

(1) For every world and model: mean and Student-t 95% confidence interval over seeds of the staleness slope, and,
    for every mechanism, of the error removed and the change in retention error (per seed, mean of the two
    interventions).
(2) Paired comparisons over seeds (paired t-test, Holm correction within each family):
    error removed: LoRA vs full fine-tune; each mechanism vs zero (one-sample);
    retention change: LoRA vs full fine-tune.
(3) Effect of the deployed accuracy (comment 8): within each world, correlation across runs between the lowest
    deployment accuracy and the staleness slope, absorbed share, error removed and retention change, after removing
    model means (partial correlation over the 20 runs of the world), with its p-value.

Usage: python3 stats_case_study.py  (writes results_stats.json)
"""
import glob
import json
from collections import defaultdict

import numpy as np
from scipy import stats

R = "experiments/results"
MODELS = ["pythia-70m", "pythia-160m", "pythia-410m", "qwen2.5-0.5b"]


def ci(x):
    x = np.asarray(x, float)
    m, h = x.mean(), stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return {"mean": float(m), "lo": float(m - h), "hi": float(m + h), "sd": float(x.std(ddof=1)), "n": len(x)}


def holm(ps):
    order = np.argsort(ps)
    adj = np.empty(len(ps))
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        adj[i] = running
    return adj.tolist()


def main():
    runs = defaultdict(list)
    for f in sorted(glob.glob(f"{R}/*_seed[0-9].json")):
        r = json.load(open(f))
        runs[(r["world"], r["model"])].append(r)
    out = {"ci": {}, "tests": {}, "deploy_effect": {}}
    fam = defaultdict(list)
    for (w, m), rs in sorted(runs.items()):
        per = lambda mech, key: [float(np.mean([key(x) for x in r["mechanisms"][mech]])) for r in rs]
        rem = {k: per(k, lambda x: x["total_before"] - x["total_after"]) for k in ("edit", "lora", "full")}
        ret = {k: per(k, lambda x: x["static_after"] - x["static_before"]) for k in ("edit", "lora", "full")}
        out["ci"][f"{w}/{m}"] = {"slope": ci([r["slope_no_retrieval"][0] for r in rs]),
                                 "slope_retrieval": ci([r["slope_retrieval"][0] for r in rs]),
                                 "absorbed": ci([r["absorbed_share"] for r in rs]),
                                 "removed": {k: ci(v) for k, v in rem.items()}, "retention": {k: ci(v) for k, v in ret.items()}}
        t = {}
        t["removed_lora_vs_full"] = stats.ttest_rel(rem["lora"], rem["full"]).pvalue
        t["retention_lora_vs_full"] = stats.ttest_rel(ret["lora"], ret["full"]).pvalue
        for k in ("edit", "lora", "full"):
            t[f"removed_{k}_vs_0"] = stats.ttest_1samp(rem[k], 0.0).pvalue
        out["tests"][f"{w}/{m}"] = {k: float(v) for k, v in t.items()}
        for k, v in t.items():
            fam[k].append((f"{w}/{m}", float(v)))
    for k, lst in fam.items():                           # Holm correction across the 8 configurations of each family
        adj = holm([p for _, p in lst])
        for (cfg, _), a in zip(lst, adj):
            out["tests"][cfg][k + "_holm"] = a
    for w in ("synthetic", "wikidata"):
        X = defaultdict(list)
        for m in MODELS:
            rs = runs[(w, m)]
            acc = np.array([min(r["deploy_accuracy"].values()) for r in rs])
            vals = {"slope": [r["slope_no_retrieval"][0] for r in rs], "absorbed": [r["absorbed_share"] for r in rs],
                    "removed_lora": [np.mean([x["total_before"] - x["total_after"] for x in r["mechanisms"]["lora"]]) for r in rs],
                    "removed_full": [np.mean([x["total_before"] - x["total_after"] for x in r["mechanisms"]["full"]]) for r in rs],
                    "retention_lora": [np.mean([x["static_after"] - x["static_before"] for x in r["mechanisms"]["lora"]]) for r in rs]}
            X["acc"] += list(acc - acc.mean())
            for k, v in vals.items():
                v = np.array(v, float)
                X[k] += list(v - v.mean())
        res = {}
        for k in ("slope", "absorbed", "removed_lora", "removed_full", "retention_lora"):
            if np.std(X["acc"]) > 0:
                r, p = stats.pearsonr(X["acc"], X[k])
                res[k] = {"r": float(r), "p": float(p)}
        res["acc_range"] = [float(min(min(r["deploy_accuracy"].values()) for m in MODELS for r in runs[(w, m)])),
                            float(max(min(r["deploy_accuracy"].values()) for m in MODELS for r in runs[(w, m)]))]
        out["deploy_effect"][w] = res
        print(w, {k: (round(v["r"], 2), round(v["p"], 3)) for k, v in res.items() if isinstance(v, dict)}, res["acc_range"])
    for cfg, t in out["tests"].items():
        print(cfg, {k: round(v, 4) for k, v in t.items() if k.endswith("holm")})
    json.dump(out, open("results_stats.json", "w"), indent=1)


if __name__ == "__main__":
    main()
