"""Figures for the paper (PNG, 200 dpi)."""
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA, FIGS = ROOT / "data", ROOT / "figs"
DIMS = ["coding", "math", "knowledge", "agentic", "visual"]
LABEL = {"coding": "Coding", "math": "Math", "knowledge": "Knowledge", "agentic": "Agentic", "visual": "Visual-spatial"}
COL = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]
INK, MUT, GRID = "#1f2328", "#6b7076", "#e3e5e8"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": MUT, "axes.labelcolor": INK,
                     "xtick.color": MUT, "ytick.color": MUT, "axes.spines.top": False, "axes.spines.right": False})


def fig_frontier():
    F = pd.read_csv(DATA / "frontier_monthly.csv", index_col=0, parse_dates=True)
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    ends = []
    for d, c in zip(DIMS, COL):
        ax.step(F.index, F[d], where="post", color=c, lw=2)
        ends.append([F[d].iloc[-1], d, c])
    ends.sort()
    for k in range(1, len(ends)):
        if ends[k][0] - ends[k - 1][0] < 0.22:
            ends[k][0] = ends[k - 1][0] + 0.22
    for y, d, c in ends:
        ax.annotate("\u2014 " + LABEL[d], (F.index[-1], y), xytext=(6, 0), textcoords="offset points", va="center",
                    color=INK, fontsize=9)
        ax.annotate("\u2014", (F.index[-1], y), xytext=(6, 0), textcoords="offset points", va="center",
                    color=c, fontsize=9, fontweight="bold")
    import matplotlib.dates as mdates
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    ax.legend([plt.Line2D([], [], color=c, lw=2) for c in COL], [LABEL[d] for d in DIMS], frameon=False,
              ncol=5, fontsize=8.5, loc="upper center", bbox_to_anchor=(0.45, -0.1))
    ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
    ax.set_ylabel("Frontier latent capability (s.d. units)")
    ax.set_xlim(F.index[0], F.index[-1] + pd.Timedelta(days=120))
    ax.set_title("Figure 1. Frontier capability by dimension, Aug 2024 – Nov 2026", loc="left", fontsize=10.5, color=INK)
    fig.tight_layout(); fig.savefig(FIGS / "fig1_frontier.png", dpi=200); plt.close(fig)


def fig_B():
    e = json.loads((DATA / "estimates.json").read_text())
    B, lo, hi = np.array(e["B"]), np.array(e["B_lo90"]), np.array(e["B_hi90"])
    cmap = LinearSegmentedColormap.from_list("div", ["#c0392b", "#efefef", "#257de0"])
    fig, ax = plt.subplots(figsize=(6.2, 4.6))
    vmax = np.abs(B).max()
    ax.imshow(B, cmap=cmap, norm=TwoSlopeNorm(0, -vmax, vmax))
    for i in range(5):
        for j in range(5):
            sig = (lo[i, j] > 0) or (hi[i, j] < 0)
            ax.text(j, i - 0.12, f"{B[i, j]:+.2f}", ha="center", va="center", fontsize=10, color=INK,
                    fontweight="bold" if sig else "normal")
            ax.text(j, i + 0.22, f"[{lo[i, j]:.2f}, {hi[i, j]:.2f}]", ha="center", va="center", fontsize=6.8, color=MUT)
    ax.set_xticks(range(5), [LABEL[d] for d in DIMS], rotation=20)
    ax.set_yticks(range(5), [LABEL[d] for d in DIMS])
    ax.set_xlabel("level of dimension j (source)"); ax.set_ylabel("growth of dimension i (target)")
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_title("Figure 2. Estimated B = A − I (bold: 90% block-bootstrap\ninterval excludes 0; red = negative, blue = positive)",
                 loc="left", fontsize=10, color=INK)
    fig.tight_layout(); fig.savefig(FIGS / "fig2_B.png", dpi=200); plt.close(fig)


def fig_power():
    S = pd.DataFrame(json.loads((DATA / "synthetic.json").read_text()))
    S = S[S.estimator_trend]
    names = {"S": "S: explosive spillovers (ρ = 1.30)", "M": "M: stable spillovers (ρ = 0.97)", "N": "N: no spillovers, common trend"}
    fig, axs = plt.subplots(1, 2, figsize=(8.6, 4.0), sharex=True)
    for (dgp, c, ls) in [("S", COL[0], "-"), ("M", COL[2], "-"), ("N", INK, "--")]:
        x = S[S.dgp == dgp]
        if dgp == "S":
            x = x[x["T"] == 28]  # longer explosive paths hit the simulator's numerical cap
        axs[0].plot(x["T"], x.P_eig_gt_1, ls, color=c, marker="o", ms=5, lw=2, label=names[dgp])
        axs[1].plot(x["T"], x["P_coding_to_agentic_gt_0.05"], ls, color=c, marker="o", ms=5, lw=2)
    for ax, t in zip(axs, ["P(estimated dominant eigenvalue of A > 1)", "P(estimated coding→agentic > 0.05)"]):
        ax.set_title(t, loc="left", fontsize=9.5, color=INK); ax.set_ylim(-0.03, 1.05)
        ax.set_xticks([28, 60, 120]); ax.set_xlabel("sample length (months)")
        ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
        ax.axvline(28, color=MUT, lw=0.8, ls=":")
    axs[0].annotate("current data", (28, 0.62), xytext=(4, 0), textcoords="offset points", color=MUT, fontsize=8)
    fig.legend(*axs[0].get_legend_handles_labels(), frameon=False, fontsize=8.5, ncol=3, loc="lower center")
    fig.suptitle("Figure 3. Monte Carlo identification study (100 replications per cell, estimator with trend)",
                 x=0.01, ha="left", fontsize=10.5, color=INK)
    fig.tight_layout(rect=(0, 0.08, 1, 1)); fig.savefig(FIGS / "fig3_power.png", dpi=200); plt.close(fig)


if __name__ == "__main__":
    fig_frontier(); fig_B(); fig_power(); print("figures written")
