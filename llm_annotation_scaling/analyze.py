"""Agreement of each model with human gold labels, by task, and the gap to the largest model.

    python analyze.py            # tables to stdout, results/summary.csv, results/fig_scaling.png

Metrics per (model, task): macro-F1 and Cohen's kappa against the human label (invalid replies count as
wrong), the share of invalid replies, and 95% bootstrap intervals for macro-F1 (1,000 resamples of items).
A task is "small-model safe" for a model if its macro-F1 is within --margin of the reference model's.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

import tasks as T
from run import MODELS

RES = Path(__file__).parent / "results"


def macro_f1(gold, pred, labs):
    f = []
    for l in labs:
        tp = sum(g == l and p == l for g, p in zip(gold, pred))
        fp = sum(g != l and p == l for g, p in zip(gold, pred))
        fn = sum(g == l and p != l for g, p in zip(gold, pred))
        pr, rc = (tp / (tp + fp) if tp + fp else 0.0), (tp / (tp + fn) if tp + fn else 0.0)
        f.append(2 * pr * rc / (pr + rc) if pr + rc else 0.0)
    return float(np.mean(f))


def kappa(gold, pred, labs):
    n = len(gold)
    po = sum(g == p for g, p in zip(gold, pred)) / n
    pe = sum((sum(g == l for g in gold) / n) * (sum(p == l for p in pred) / n) for l in labs)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--margin", type=float, default=0.05)
    ap.add_argument("--reference", default="large-ref")
    ap.add_argument("--boot", type=int, default=1000)
    a = ap.parse_args()
    rows = [json.loads(l) for l in (RES / "replies.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    global EVAL_IDS
    EVAL_IDS = {t: {it["id"] for it in T.load(t, 200)} for t in T.TASKS}  # drop items from smoke tests
    # keep the last reply per (model, task, id)
    last = {}
    for r in rows:  # main condition only: the "definition" prompt on the main tasks
        if r.get("variant", "definition") == "definition" and r["task"] in T.TASKS and r["id"] in EVAL_IDS[r["task"]]:
            last[(r["model"], r["task"], r["id"])] = r
    by = defaultdict(list)
    for (m, t, _), r in last.items():
        by[(m, t)].append(r)
    by = {k: v for k, v in by.items() if len(v) >= 150}  # ignore smoke-test fragments
    models = [m for m in MODELS if any(k[0] == m for k in by)] + sorted({k[0] for k in by} - set(MODELS))
    tasks = [t for t in T.TASKS if any(k[1] == t for k in by)]
    rng = np.random.default_rng(0)
    res = {}
    for (m, t), rs in by.items():
        labs = T.labels(t)
        gold = [r["gold"] for r in rs]
        pred = [r["label"] if r["label"] else "__invalid__" for r in rs]
        f1 = macro_f1(gold, pred, labs)
        idx = np.arange(len(rs))
        boots = [macro_f1([gold[i] for i in s], [pred[i] for i in s], labs)
                 for s in (rng.choice(idx, len(idx)) for _ in range(a.boot))]
        res[(m, t)] = {"n": len(rs), "f1": f1, "lo": float(np.percentile(boots, 2.5)), "hi": float(np.percentile(boots, 97.5)),
                       "kappa": kappa(gold, pred, labs), "invalid": pred.count("__invalid__") / len(rs)}

    short = {t: t.replace("stance_abortion", "stance").replace("offensive", "offens.") for t in tasks}
    print("Macro-F1 against human labels (invalid replies count as wrong)\n")
    print(f"{'model':<11}{'params':>7} " + "".join(f"{short[t]:>10}" for t in tasks) + f"{'mean':>8}{'invalid':>9}")
    for m in models:
        p = MODELS.get(m, (None, None, None))[2]
        f1s = [res[(m, t)]["f1"] for t in tasks if (m, t) in res]
        inv = np.mean([res[(m, t)]["invalid"] for t in tasks if (m, t) in res])
        print(f"{m:<11}{(str(p) + 'B') if p else '-':>7} " + "".join(
            f"{res[(m, t)]['f1']:>10.2f}" if (m, t) in res else f"{'':>10}" for t in tasks) + f"{np.mean(f1s):>8.2f}{inv:>9.1%}")

    if any(k[0] == a.reference for k in res):
        print(f"\nGap to the reference model ({a.reference}); '*' = within {a.margin:.2f} macro-F1 (small-model safe)\n")
        print(f"{'model':<11} " + "".join(f"{short[t]:>10}" for t in tasks))
        for m in models:
            if m == a.reference:
                continue
            cells = []
            for t in tasks:
                if (m, t) in res and (a.reference, t) in res:
                    g = res[(m, t)]["f1"] - res[(a.reference, t)]["f1"]
                    cells.append(f"{g:>+9.2f}{'*' if g >= -a.margin else ' '}")
                else:
                    cells.append(f"{'':>10}")
            print(f"{m:<11} " + "".join(cells))

    with open(RES / "summary.csv", "w", encoding="utf-8") as f:
        f.write("model,family,params_b,task,n,macro_f1,f1_lo,f1_hi,kappa,invalid_rate\n")
        for (m, t), v in sorted(res.items()):
            fam, p = MODELS.get(m, (None, "other", None))[1:]
            f.write(f"{m},{fam},{p or ''},{t},{v['n']},{v['f1']:.4f},{v['lo']:.4f},{v['hi']:.4f},{v['kappa']:.4f},{v['invalid']:.4f}\n")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import matplotlib.ticker
        fams = {"Gemma 3": "o-", "Llama 3": "s-", "Qwen3": "^-"}
        cols = 4
        rows_ = (len(tasks) + cols - 1) // cols
        fig, axes = plt.subplots(rows_, cols, figsize=(13, 3.1 * rows_), sharey=True)
        for ax, t in zip(axes.flat, tasks):
            for fam, sty in fams.items():
                ms = [m for m in models if MODELS.get(m, (0, ""))[1] == fam and (m, t) in res]
                if ms:
                    x = [MODELS[m][2] for m in ms]
                    y = [res[(m, t)]["f1"] for m in ms]
                    e = [[res[(m, t)]["f1"] - res[(m, t)]["lo"] for m in ms], [res[(m, t)]["hi"] - res[(m, t)]["f1"] for m in ms]]
                    ax.errorbar(x, y, yerr=e, fmt=sty, capsize=2, label=fam, ms=5)
            if (a.reference, t) in res:
                ax.axhline(res[(a.reference, t)]["f1"], color="grey", ls="--", lw=1, label="large reference")
            ax.set_xscale("log"); ax.set_title(t); ax.set_ylim(0, 1); ax.grid(alpha=.3)
            ax.set_xticks([3, 8, 14, 27, 70]); ax.set_xticklabels(["3", "8", "14", "27", "70"])
            ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        for ax in axes[-1]:
            ax.set_xlabel("parameters (B, log scale)")
        for ax in axes[:, 0]:
            ax.set_ylabel("macro-F1 vs human")
        axes.flat[0].legend(fontsize=8, loc="lower right")
        fig.tight_layout()
        fig.savefig(RES / "fig_scaling.png", dpi=150)
        print(f"\nwrote {RES}/summary.csv and fig_scaling.png")
    except ImportError:
        print(f"\nwrote {RES}/summary.csv (matplotlib not installed: no figure)")


if __name__ == "__main__":
    main()
