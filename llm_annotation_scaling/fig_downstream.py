"""Figure: estimated prevalence by coder for five constructs, uncorrected and corrected with 100 human labels (PPI++).

One fixed random draw of 100 human-labelled items (seed 0) is used for every coder within a construct, so the
corrected estimates are comparable; intervals are 95% intervals (bootstrap for the uncorrected estimate, plug-in
normal for PPI++). The dashed line is the estimate from human labels on all 1,000 items.

    python fig_downstream.py      # results/fig_downstream.png
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

import tasks as T  # noqa: E402
from downstream2 import POSITIVE, TASK, ppi  # noqa: E402
from run import MODELS  # noqa: E402

RES = Path(__file__).parent / "results"
LABEL = {"gemma3-4b": "Gemma 3 4B", "gemma3-12b": "Gemma 3 12B", "gemma3-27b": "Gemma 3 27B",
         "llama-3b": "Llama 3.2 3B", "llama-8b": "Llama 3.1 8B", "llama-70b": "Llama 3.1 70B",
         "qwen3-14b": "Qwen3 14B", "qwen3-32b": "Qwen3 32B", "large-ref": "Qwen3.6-Plus",
         "gpt": "GPT-6.2 Sol", "claude": "Claude Sonnet 5.5"}
TITLE = {"hate": "Hate speech (MHS comments)", "sentiment": "Negative sentiment (tweets)",
         "stance": "Stance 'against' (tweets)", "complaint": "Customer complaint (tweets)",
         "misinfo": "COVID-19 misinformation (posts)"}
BLUE, ORANGE, INK, MUTED = "#257de0", "#f47230", "#1f1f1f", "#6b6b6b"


def main():
    recs = [json.loads(l) for l in (RES / "replies.jsonl").read_text(encoding="utf-8").splitlines()]
    order = sorted([m for m in MODELS], key=lambda m: (MODELS[m][2] or 1e9, list(MODELS).index(m)))
    fig, axs = plt.subplots(2, 3, figsize=(10, 8.4), sharey=True)
    axes = axs.ravel()
    for ax, (construct, task) in zip(axes, TASK.items()):
        items = T.load(task, 1000)
        ids = [it["id"] for it in items]
        pos = POSITIVE[construct]
        y = np.array([1.0 if it["gold"] == pos else 0.0 for it in items])
        preds = {}
        for r in recs:
            if r["task"] == task and r.get("variant", "definition") == "definition":
                preds.setdefault(r["model"], {})[r["id"]] = 1.0 if r["label"] == pos else 0.0
        coders = [m for m in order if m in preds and all(i in preds[m] for i in ids)]
        rng = np.random.default_rng(0)
        N = len(items)
        lab = rng.choice(N, 100, replace=False)
        unl = np.setdiff1d(np.arange(N), lab)
        X = np.ones((N, 1))
        ys = np.arange(len(coders))[::-1]
        for yi, m in zip(ys, coders):
            f = np.array([preds[m][i] for i in ids])
            nb = np.percentile([f[rng.choice(N, N)].mean() for _ in range(1000)], [2.5, 97.5])
            est, hw, _ = ppi(X, y, f, lab, unl, 0, True)
            ax.plot(nb, [yi + 0.17] * 2, color=BLUE, lw=2, solid_capstyle="round")
            ax.plot(f.mean(), yi + 0.17, "o", color=BLUE, ms=7, mec="white", mew=1.2, zorder=3)
            ax.plot([est - hw, est + hw], [yi - 0.17] * 2, color=ORANGE, lw=2, solid_capstyle="round")
            ax.plot(est, yi - 0.17, "D", color="white", mec=ORANGE, mew=1.8, ms=6, zorder=3)
        ax.axvline(y.mean(), color=INK, lw=1, ls=(0, (4, 3)))
        ax.text(y.mean(), -0.75, f" human coding {y.mean():.0%}", color=INK, fontsize=8, va="center")
        ax.set_title(TITLE[construct], fontsize=9.5, color=INK, loc="left", pad=8)
        ax.set_ylim(-1.1, len(coders) - 0.5)
        ax.set_yticks(ys)
        ax.set_yticklabels([LABEL[m] for m in coders], fontsize=8.5, color=INK)
        ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
        ax.grid(axis="x", color="#e6e6e6", lw=0.8)
        ax.set_axisbelow(True)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.spines["bottom"].set_color("#bdbdbd")
        ax.tick_params(colors=MUTED, length=0, labelsize=8)
    for ax in axes[2:5]:
        ax.set_xlabel("estimated share of items", fontsize=9, color=INK)
    axes[5].axis("off")
    h1 = plt.Line2D([], [], color=BLUE, marker="o", ms=7, lw=2, label="LLM codes, uncorrected")
    h2 = plt.Line2D([], [], color=ORANGE, marker="D", mfc="white", ms=6, lw=2,
                    label="corrected with 100 random\nhuman codes (PPI++)")
    fig.tight_layout()
    axes[5].legend(handles=[h1, h2], loc="center left", bbox_to_anchor=(-0.05, 0.5), fontsize=9, frameon=False)
    fig.savefig(RES / "fig_downstream.png", dpi=200)
    print("wrote", RES / "fig_downstream.png")


if __name__ == "__main__":
    main()
