"""Figure: estimated hate-speech prevalence by coder, uncorrected and prediction-powered (PPI) corrected.

One fixed random draw of 100 human-labelled items (seed 0) is used for every coder so the corrected estimates
are comparable; intervals are 95% bootstrap intervals (1,000 resamples). The vertical line is the estimate from
human-majority labels on all 1,000 comments.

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
from run import MODELS  # noqa: E402

RES = Path(__file__).parent / "results"
LABEL = {"gemma3-4b": "Gemma 3 4B", "gemma3-12b": "Gemma 3 12B", "gemma3-27b": "Gemma 3 27B",
         "llama-3b": "Llama 3.2 3B", "llama-8b": "Llama 3.1 8B", "llama-70b": "Llama 3.1 70B",
         "qwen3-14b": "Qwen3 14B", "qwen3-32b": "Qwen3 32B", "large-ref": "Reference"}
BLUE, ORANGE, INK, MUTED = "#257de0", "#f47230", "#1f1f1f", "#6b6b6b"


def main():
    items = T.load("mhs_pop", 1000)
    yh = np.array([1.0 if it["gold"] == "hate" else 0.0 for it in items])
    preds = {}
    for l in (RES / "replies.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        if r["task"] == "mhs_pop":
            preds.setdefault(r["model"], {})[r["id"]] = 1.0 if r["label"] == "hate" else 0.0
    order = sorted([m for m in MODELS if m in preds], key=lambda m: (MODELS[m][2] or 1e9))
    rng = np.random.default_rng(0)
    N, n_lab = len(items), 100
    lab = rng.choice(N, n_lab, replace=False)
    unl = np.setdiff1d(np.arange(N), lab)
    rows = []
    for m in order:
        ym = np.array([preds[m][it["id"]] for it in items])
        naive = ym.mean()
        nb = [ym[rng.choice(N, N)].mean() for _ in range(1000)]
        ppi = ym[unl].mean() - (ym[lab].mean() - yh[lab].mean())
        pb = []
        for _ in range(1000):
            bl, bu = rng.choice(lab, n_lab), rng.choice(unl, len(unl))
            pb.append(ym[bu].mean() - (ym[bl].mean() - yh[bl].mean()))
        rows.append((m, naive, *np.percentile(nb, [2.5, 97.5]), ppi, *np.percentile(pb, [2.5, 97.5])))
    truth = yh.mean()

    fig, ax = plt.subplots(figsize=(6.5, 4.0))
    y = np.arange(len(rows))[::-1]
    for yi, (m, nv, nlo, nhi, pv, plo, phi) in zip(y, rows):
        ax.plot([nlo, nhi], [yi + 0.15, yi + 0.15], color=BLUE, lw=2, solid_capstyle="round")
        ax.plot(nv, yi + 0.15, "o", color=BLUE, ms=8, mec="white", mew=1.5, zorder=3)
        ax.plot([plo, phi], [yi - 0.15, yi - 0.15], color=ORANGE, lw=2, solid_capstyle="round")
        ax.plot(pv, yi - 0.15, "D", color="white", mec=ORANGE, mew=2, ms=7, zorder=3)
    ax.axvline(truth, color=INK, lw=1, ls=(0, (4, 3)))
    ax.text(truth + 0.005, len(rows) - 0.35, f"human coding {truth:.1%}", color=INK, fontsize=8, va="bottom")
    ax.set_yticks(y)
    ax.set_yticklabels([LABEL[r[0]] for r in rows], fontsize=9, color=INK)
    ax.set_xlabel("estimated share of comments that are hate speech", fontsize=9, color=INK)
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    ax.set_xlim(0.1, 0.72)
    ax.grid(axis="x", color="#e6e6e6", lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#bdbdbd")
    ax.tick_params(colors=MUTED, length=0)
    h1 = plt.Line2D([], [], color=BLUE, marker="o", ms=7, lw=2, label="LLM labels, uncorrected")
    h2 = plt.Line2D([], [], color=ORANGE, marker="D", mfc="white", ms=6, lw=2,
                    label="corrected with 100 human labels (PPI)")
    ax.legend(handles=[h1, h2], loc="lower right", fontsize=8, frameon=False)
    fig.tight_layout()
    fig.savefig(RES / "fig_downstream.png", dpi=200)
    for r in rows:
        print(f"{r[0]:<11} naive {r[1]:.3f} [{r[2]:.3f}, {r[3]:.3f}]  PPI {r[4]:.3f} [{r[5]:.3f}, {r[6]:.3f}]")
    print(f"human {truth:.3f}")


if __name__ == "__main__":
    main()
