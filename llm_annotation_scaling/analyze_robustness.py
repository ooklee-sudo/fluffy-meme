"""Prompt robustness: does the "small model is enough" conclusion survive changes of prompt?

For every (model, task) the macro-F1 under each prompt variant (definition, minimal, paraphrase, fewshot),
its range across variants, and whether the model stays within --margin of the reference model under the
same variant. A (model, task) is called robustly small-model safe only if it is within the margin under
every variant.

    python analyze_robustness.py      # results/robustness.txt, robustness.csv, fig_robustness.png
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

import tasks as T
from analyze import macro_f1
from run import MODELS

RES = Path(__file__).parent / "results"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--margin", type=float, default=0.05)
    ap.add_argument("--reference", default="large-ref")
    a = ap.parse_args()
    eval_ids = {t: {it["id"] for it in T.load(t, 200)} for t in T.TASKS}  # drop items from smoke tests
    last = {}
    for l in (RES / "replies.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        last[(r["model"], r["task"], r.get("variant", "definition"), r["id"])] = r
    by = defaultdict(list)
    for (m, t, v, _), r in last.items():
        if t in T.TASKS and r["id"] in eval_ids[t]:
            by[(m, t, v)].append(r)
    f1 = {}
    for (m, t, v), rs in by.items():
        if len(rs) >= 150:  # ignore smoke-test fragments
            f1[(m, t, v)] = macro_f1([r["gold"] for r in rs], [r["label"] or "__invalid__" for r in rs], T.labels(t))
    models = [m for m in MODELS if any(k[0] == m for k in f1)]
    tasks = [t for t in T.TASKS if any(k[1] == t for k in f1)]
    variants = [v for v in T.VARIANTS if any(k[2] == v for k in f1)]
    lines = []
    out = lines.append
    short = {t: t.replace("stance_abortion", "stance").replace("offensive", "offens.") for t in tasks}

    out("Macro-F1 range across prompt variants (max - min), by model and task\n")
    out(f"{'model':<11}" + "".join(f"{short[t]:>10}" for t in tasks) + f"{'mean':>8}")
    rng_all = []
    for m in models:
        cells, rr = [], []
        for t in tasks:
            vals = [f1[(m, t, v)] for v in variants if (m, t, v) in f1]
            if len(vals) == len(variants):
                rr.append(max(vals) - min(vals)); cells.append(f"{rr[-1]:>10.2f}")
            else:
                cells.append(f"{'':>10}")
        rng_all += rr
        out(f"{m:<11}" + "".join(cells) + (f"{np.mean(rr):>8.2f}" if rr else ""))
    out(f"\nmedian range over all (model, task): {np.median(rng_all):.2f}")

    out("\nMean macro-F1 over tasks, by variant\n")
    out(f"{'model':<11}" + "".join(f"{v:>12}" for v in variants))
    for m in models:
        out(f"{m:<11}" + "".join(f"{np.mean([f1[(m, t, v)] for t in tasks if (m, t, v) in f1]):>12.2f}" for v in variants))

    out(f"\nSmall-model safe (within {a.margin:.2f} of {a.reference} under the same variant): "
        f"number of variants out of {len(variants)}; '!' = safe under the definition prompt but not under all\n")
    out(f"{'model':<11}" + "".join(f"{short[t]:>10}" for t in tasks) + f"{'robust':>8}")
    flips = 0
    for m in models:
        if m == a.reference:
            continue
        cells, robust = [], 0
        for t in tasks:
            ok = [f1[(m, t, v)] >= f1[(a.reference, t, v)] - a.margin for v in variants
                  if (m, t, v) in f1 and (a.reference, t, v) in f1]
            if len(ok) == len(variants):
                base = f1[(m, t, "definition")] >= f1[(a.reference, t, "definition")] - a.margin
                flag = "!" if base and not all(ok) else " "
                flips += flag == "!"
                robust += all(ok)
                cells.append(f"{sum(ok):>8}/{len(ok)}{flag}")
            else:
                cells.append(f"{'':>10}")
        out(f"{m:<11}" + "".join(cells) + f"{robust:>8}")
    out(f"\n(model, task) pairs safe under the definition prompt but not under every variant: {flips}")
    text = "\n".join(lines)
    print(text)
    (RES / "robustness.txt").write_text(text + "\n", encoding="utf-8")
    with open(RES / "robustness.csv", "w", encoding="utf-8") as f:
        f.write("model,task,variant,macro_f1\n")
        for (m, t, v), x in sorted(f1.items()):
            f.write(f"{m},{t},{v},{x:.4f}\n")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import matplotlib.ticker
        rows_ = (len(tasks) + 3) // 4
        fig, axes = plt.subplots(rows_, 4, figsize=(13, 3.1 * rows_), sharey=True)
        colors = {"Gemma 3": "tab:blue", "Llama 3": "tab:orange", "Qwen3": "tab:green"}
        for ax, t in zip(axes.flat, tasks):
            for fam, c in colors.items():
                ms = [m for m in models if MODELS[m][1] == fam]
                x = [MODELS[m][2] for m in ms]
                vals = [[f1.get((m, t, v), np.nan) for v in variants] for m in ms]
                ax.plot(x, [np.nanmean(v) for v in vals], "-o", color=c, ms=4, label=fam)
                ax.fill_between(x, [np.nanmin(v) for v in vals], [np.nanmax(v) for v in vals], color=c, alpha=.18)
            ref = [f1.get((a.reference, t, v)) for v in variants if (a.reference, t, v) in f1]
            if ref:
                ax.axhspan(min(ref), max(ref), color="grey", alpha=.15)
                ax.axhline(np.mean(ref), color="grey", ls="--", lw=1, label="reference (range)")
            ax.set_xscale("log"); ax.set_xticks([3, 8, 14, 27, 70]); ax.set_xticklabels(["3", "8", "14", "27", "70"])
            ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
            ax.set_title(t); ax.set_ylim(0, 1); ax.grid(alpha=.3)
        for ax in axes[-1]:
            ax.set_xlabel("parameters (B, log scale)")
        for ax in axes[:, 0]:
            ax.set_ylabel("macro-F1 vs human")
        axes.flat[0].legend(fontsize=7, loc="lower right")
        fig.suptitle("Mean over four prompt variants; band = min to max across variants", fontsize=10)
        fig.tight_layout()
        fig.savefig(RES / "fig_robustness.png", dpi=150)
    except ImportError:
        pass


if __name__ == "__main__":
    main()
