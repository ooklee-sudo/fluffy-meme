"""Control runs (reviewer 3, second round): LoRA with replay, and the Fisher-information forgetting model.

(1) Replay control: for every world and model, mean and 95% CI over seeds of the error removed and the change in
    retention error for LoRA (dynamic facts only), LoRA with replay (dynamic and static facts, as the full
    fine-tune), and the full fine-tune; paired t-tests (Holm across configurations) of LoRA with replay against
    LoRA (retention change) and against the full fine-tune (error removed).
(2) Fisher check: for every update, the predicted forgetting 1/2 Delta' F Delta (and with the first-order term
    g' Delta) against the measured increase of the static-suite loss; Spearman rank correlations by mechanism,
    within each world and model and pooled, and the ratio of predicted to measured forgetting for the mechanisms
    that do not train on the static facts.

Usage: python3 analyze_control.py  (writes results_control_summary.json)
"""
import glob
import json
from collections import defaultdict

import numpy as np
from scipy import stats

MODELS = ["pythia-70m", "pythia-160m", "pythia-410m", "qwen2.5-0.5b"]
MECH = ["edit", "lora", "lora_replay", "full"]


def ci(x):
    x = np.asarray(x, float)
    h = stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x)) if len(x) > 1 else float("nan")
    return {"mean": float(x.mean()), "lo": float(x.mean() - h), "hi": float(x.mean() + h), "n": len(x)}


def holm(ps):
    order, adj, run = np.argsort(ps), [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - rank) * ps[i])); adj[i] = run
    return adj


def main():
    runs = defaultdict(list)
    for f in sorted(glob.glob("experiments/results_control/*_seed[0-9].json")):
        d = json.load(open(f)); runs[(d["world"], d["model"])].append(d)
    out = {"replay": {}, "fisher": {}, "n_runs": sum(len(v) for v in runs.values())}
    fam = defaultdict(list)
    for (w, m), ds in sorted(runs.items()):
        def per(mech, key):
            return [float(np.mean([key(u) for u in d["updates"] if u["mechanism"] == mech])) for d in ds]
        rem = {k: per(k, lambda u: u["total_before"] - u["total_after"]) for k in MECH}
        ret = {k: per(k, lambda u: u["static_after"] - u["static_before"]) for k in MECH}
        cost = {k: per(k, lambda u: u["cost5"]) for k in MECH}
        r = {"removed": {k: ci(v) for k, v in rem.items()}, "retention": {k: ci(v) for k, v in ret.items()},
             "cost5": {k: float(np.mean(v)) for k, v in cost.items()}, "n": len(ds)}
        if len(ds) > 1:
            r["p_retention_replay_vs_lora"] = float(stats.ttest_rel(ret["lora_replay"], ret["lora"]).pvalue)
            r["p_removed_replay_vs_full"] = float(stats.ttest_rel(rem["lora_replay"], rem["full"]).pvalue)
            r["p_removed_replay_vs_lora"] = float(stats.ttest_rel(rem["lora_replay"], rem["lora"]).pvalue)
            for k in ("p_retention_replay_vs_lora", "p_removed_replay_vs_full", "p_removed_replay_vs_lora"):
                fam[k].append((f"{w}/{m}", r[k]))
        out["replay"][f"{w}/{m}"] = r
    for k, lst in fam.items():
        for (cfg, _), a in zip(lst, holm([p for _, p in lst])):
            out["replay"][cfg][k + "_holm"] = a
    ups = [(d["world"], d["model"], u) for ds in runs.values() for d in ds for u in d["updates"]]
    for group, mechs in (("no_replay", ("edit", "lora")), ("replay", ("lora_replay", "full")), ("all", MECH)):
        sel = [u for _, _, u in ups if u["mechanism"] in mechs]
        meas = np.array([u["static_loss_increase"] for u in sel])
        q = np.array([u["fisher_quadratic"] for u in sel]); ql = np.array([u["fisher_with_linear"] for u in sel])
        out["fisher"][group] = {"n": len(sel), "spearman_quadratic": float(stats.spearmanr(q, meas)[0]),
                                "p_quadratic": float(stats.spearmanr(q, meas)[1]),
                                "spearman_with_linear": float(stats.spearmanr(ql, meas)[0]),
                                "p_with_linear": float(stats.spearmanr(ql, meas)[1]),
                                "measured_mean": float(meas.mean()), "quadratic_mean": float(q.mean()), "with_linear_mean": float(ql.mean()),
                                "sign_agreement_with_linear": float(np.mean(np.sign(ql) == np.sign(meas)))}
    # within each world and model: rank correlation of the quadratic prediction for the unreplayed updates
    within = []
    for (w, m), ds in runs.items():
        sel = [u for d in ds for u in d["updates"] if u["mechanism"] in ("edit", "lora")]
        if len(sel) > 3:
            within.append(float(stats.spearmanr([u["fisher_quadratic"] for u in sel], [u["static_loss_increase"] for u in sel])[0]))
    out["fisher"]["no_replay_within_config_spearman"] = within
    nr = [u for _, _, u in ups if u["mechanism"] in ("edit", "lora") and u["static_loss_increase"] > 0.01]
    out["fisher"]["no_replay_ratio_pred_to_measured_median"] = float(np.median([u["fisher_quadratic"] / u["static_loss_increase"] for u in nr]))
    json.dump(out, open("results_control_summary.json", "w"), indent=1)
    print(json.dumps(out["fisher"], indent=1))
    for cfg, r in out["replay"].items():
        print(cfg, r["n"], {k: round(r["removed"][k]["mean"], 1) for k in MECH}, {k: round(r["retention"][k]["mean"], 1) for k in MECH},
              {k: round(v, 3) for k, v in r.items() if k.endswith("holm")})


if __name__ == "__main__":
    main()
