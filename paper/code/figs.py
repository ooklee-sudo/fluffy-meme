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
import os
DATA = ROOT / "data"
FIGS = Path(os.environ.get("FIGDIR", ROOT / "figs"))
FIGS.mkdir(parents=True, exist_ok=True)
PLAIN = os.environ.get("FIG_PLAIN") == "1"   # journal version: no in-figure titles (captions carry them)


def _t(s):
    return "" if PLAIN else s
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
    ax.set_title(_t("Frontier capability by dimension, Aug 2024 – Nov 2026"), loc="left", fontsize=10.5, color=INK)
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
            dark = abs(B[i, j]) / vmax > 0.6
            ax.text(j, i - 0.12, f"{B[i, j]:+.2f}", ha="center", va="center", fontsize=10, color="white" if dark else INK,
                    fontweight="bold" if sig else "normal")
            ax.text(j, i + 0.22, f"[{lo[i, j]:.2f}, {hi[i, j]:.2f}]", ha="center", va="center", fontsize=6.8,
                    color="white" if dark else MUT)
    ax.set_xticks(range(5), [LABEL[d] for d in DIMS], rotation=20)
    ax.set_yticks(range(5), [LABEL[d] for d in DIMS])
    ax.set_xlabel("level of dimension j (source)"); ax.set_ylabel("growth of dimension i (target)")
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_title(_t("Estimated B = A − I (bold: 90% block-bootstrap\ninterval excludes 0; red = negative, blue = positive)"),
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
    fig.suptitle(_t("Monte Carlo identification study (100 replications per cell, estimator with trend)"),
                 x=0.01, ha="left", fontsize=10.5, color=INK)
    fig.tight_layout(rect=(0, 0.08, 1, 1)); fig.savefig(FIGS / "fig3_power.png", dpi=200); plt.close(fig)


def _kde(x, grid, bw=None):
    x = np.asarray(x); bw = bw or 1.06 * x.std() * len(x) ** -0.2
    return np.exp(-0.5 * ((grid[:, None] - x[None]) / bw) ** 2).sum(1) / (len(x) * bw * np.sqrt(2 * np.pi))


def fig_posterior():
    """Prior vs posterior of the dominant eigenvalue of A (hierarchical Bayesian models)."""
    import os
    os.environ.setdefault("PRIOR", "neutral")
    import sys; sys.path.insert(0, str(Path(__file__).parent))
    r = np.random.default_rng(0); n = 40000; i = np.arange(5)
    Bp = np.abs(r.normal(0, 1, (n, 5, 5))) * np.abs(r.normal(0, 0.1, n))[:, None, None]
    Bp[:, i, i] = r.normal(-0.33, 0.3, n)[:, None] + 0.15 * r.normal(0, 1, (n, 5))
    prior = np.max(np.linalg.eigvals(np.eye(5) + Bp).real, 1)
    g = np.linspace(0, 2.2, 400)
    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.fill_between(g, _kde(prior, g), color=GRID, lw=0, label="prior (P(ρ>1) = %.2f)" % (prior > 1).mean())
    for tag, c, lab in [("pooled", COL[1], "industry frontier, linear trend"), ("panel", COL[0], "lab panel, month effects + own compute")]:
        f = DATA / f"bayes_{tag}_draws.npz"
        if f.exists():
            rho = np.load(f)["rho"]
            ax.plot(g, _kde(rho, g), color=c, lw=2.2, label=f"{lab} (P(ρ>1) = {(rho > 1).mean():.2f})")
    ax.set_ylim(0, ax.get_ylim()[1] * 1.45)
    ax.axvline(1, color=INK, lw=0.9, ls="--")
    ax.text(0.98, ax.get_ylim()[1] * 0.04, "explosion\nthreshold", color=MUT, fontsize=8, ha="right")
    ax.set_xlabel("dominant eigenvalue of A"); ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.legend(frameon=False, fontsize=8.5, loc="upper right")
    ax.set_title(_t("Hierarchical Bayesian posterior of the explosion criterion (eigenvalue-neutral prior)"),
                 loc="left", fontsize=10.5, color=INK)
    fig.tight_layout(); fig.savefig(FIGS / "fig4_posterior.png", dpi=200); plt.close(fig)


def fig_panel_mc():
    S = pd.DataFrame(json.loads((DATA / "synthetic_panel.json").read_text()))
    names = {"N": "N: no spillovers, common trend", "M": "M: stable spillovers (ρ = 0.97)", "S": "S: explosive (ρ = 1.30)"}
    fig, axs = plt.subplots(2, 2, figsize=(8.6, 6.6), sharey=True, sharex=True)
    cols = [("pooled", "Industry frontier + linear trend"), ("twfe", "Lab panel, two-way FE + own compute")]
    rows = [("P_eig_gt_1", "P(estimated dominant\neigenvalue > 1)"), ("P_coding_to_agentic_gt_0.05", "P(estimated\ncoding→agentic > 0.05)")]
    for c_, (est, ttl) in enumerate(cols):
        for r_, (col, ylab) in enumerate(rows):
            ax = axs[r_, c_]
            for dgp, c, ls in [("S", COL[0], "-"), ("M", COL[2], "-"), ("N", INK, "--")]:
                x = S[(S.dgp == dgp) & (S.estimator == est)].sort_values("T")
                if dgp == "N":
                    x = x[x["T"] < 120]  # common-trend paths hit the simulator's numerical cap at 120 months
                ax.plot(x["T"], x[col], ls, color=c, marker="o", ms=5, lw=2, label=names[dgp])
            if r_ == 0:
                ax.set_title(ttl, loc="left", fontsize=9.5, color=INK)
            if c_ == 0:
                ax.set_ylabel(ylab, fontsize=9)
            ax.set_ylim(-0.03, 1.05); ax.set_xticks([35, 60, 120])
            if r_ == 1:
                ax.set_xlabel("sample length (months)")
            ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True); ax.axvline(35, color=MUT, lw=0.8, ls=":")
    fig.legend(*axs[0, 0].get_legend_handles_labels(), frameon=False, fontsize=8.5, ncol=3, loc="lower center")
    fig.suptitle(_t("Monte Carlo, 10 labs, 40 replications per cell: pooled vs lab-panel estimator"),
                 x=0.01, ha="left", fontsize=10.5, color=INK)
    fig.tight_layout(rect=(0, 0.05, 1, 1)); fig.savefig(FIGS / "fig5_panel_mc.png", dpi=200); plt.close(fig)

LABCOL = {"OpenAI": "#257de0", "Anthropic": "#f47230", "Google DeepMind": "#00b894", "Meta AI": "#f2a600",
          "xAI": "#1f2328", "Alibaba": "#ee7fac", "Mistral AI": "#8e6bd8", "DeepSeek": "#5aa9a1",
          "Moonshot": "#b07a4f", "Z.ai (Zhipu AI)": "#9aa0a6"}


def fig_compute():
    import panel as P
    cap = pd.read_csv(DATA / "lab_capacity.csv", index_col=0, parse_dates=True)
    kl = np.load(DATA / "bayes_panel_latentk_klatent.npy")            # (3, L, T), centred units
    runs = pd.read_csv(DATA / "lab_training_runs.csv")
    g = cap.index
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.2))
    for lab in P.LABS:
        if cap[lab].notna().any():
            axs[0].step(g, cap[lab], where="post", color=LABCOL[lab], lw=2, label=lab)
    axs[0].set_ylabel("log10 H100-equivalents in use")
    axs[0].set_title("Capacity index (frontier data centres)", loc="left", fontsize=9.5, color=INK)
    for li, lab in enumerate(P.LABS):
        axs[1].plot(g, kl[1, li], color=LABCOL[lab], lw=2, label=lab)
        axs[1].fill_between(g, kl[0, li], kl[2, li], color=LABCOL[lab], alpha=0.10, lw=0)
    axs[1].set_ylabel("latent compute (log10, centred)")
    axs[1].set_title("Posterior latent compute (median, 90% band)", loc="left", fontsize=9.5, color=INK)
    import matplotlib.dates as mdates
    for ax in axs:
        ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7])); ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
        ax.tick_params(axis="x", labelsize=8); ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
    fig.legend(*axs[1].get_legend_handles_labels(), frameon=False, fontsize=8, ncol=5, loc="lower center")
    fig.suptitle(_t("Lab compute: capacity index and latent compute from capacity plus training runs"),
                 x=0.01, ha="left", fontsize=10.5, color=INK)
    fig.tight_layout(rect=(0, 0.1, 1, 1)); fig.savefig(FIGS / "fig6_compute.png", dpi=200); plt.close(fig)


def fig_calibration():
    C = pd.DataFrame(json.loads((DATA / "calibration.json").read_text()))
    worlds = [("N", "N: no spillovers"), ("M", "M: stable spillovers"), ("S", "S: mildly explosive")]
    metrics = [("share_P_rho_gt_1_above_0.9", "share of fits with P(ρ>1) > 0.9"),
               ("share_P_ca_above_0.9", "share of fits with P(c→a > 0.05) > 0.9"),
               ("ca_median_mean", "mean posterior median of c→a (◆ = truth)")]
    fig, axs = plt.subplots(1, 3, figsize=(10, 3.8), sharey=True)
    w = 0.38; x = np.arange(len(worlds))
    for ax, (m, ttl) in zip(axs, metrics):
        for j, (var, c, lab) in enumerate([("stale", MUT, "stale compute index"), ("latent", COL[0], "latent compute")]):
            v = [C[(C.dgp == d) & (C.variant == var)][m].mean() for d, _ in worlds]
            bars = ax.bar(x + (j - 0.5) * w, v, w, color=c, label=lab)
            for b_, vv in zip(bars, v):
                ax.text(b_.get_x() + b_.get_width() / 2, vv + 0.02, f"{vv:.2f}", ha="center", fontsize=7.5, color=INK)
        ax.set_xticks(x, [d for d, _ in worlds]); ax.set_ylim(0, 1.12)
        ax.set_title(ttl, loc="left", fontsize=9, color=INK)
        ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
        if m == "ca_median_mean":
            tr = [C[C.dgp == d].true_ca.iloc[0] for d, _ in worlds]
            ax.scatter(x, tr, marker="D", s=28, color=COL[1], zorder=3)
    fig.legend(*axs[0].get_legend_handles_labels(), frameon=False, fontsize=8.5, ncol=2, loc="lower center")
    fig.suptitle(_t("Calibration of the Bayesian lab panel (N: 16, M: 10, S: 6 synthetic data sets; fits with R̂ < 1.1)"),
                 x=0.01, ha="left", fontsize=10.5, color=INK)
    fig.tight_layout(rect=(0, 0.08, 1, 1)); fig.savefig(FIGS / "fig7_calibration.png", dpi=200); plt.close(fig)


def fig_platform():
    """Study 2: partial-residual plot of usage on coding, and the coding x agentic interaction."""
    import adoption as AD
    df = pd.read_csv(DATA / "platform_models.csv", parse_dates=["listed"])
    est = json.loads((DATA / "platform_estimates.json").read_text())
    caps = ["coding", "agentic", "knowledge"]
    sub = df.dropna(subset=caps).copy()
    for c in caps:
        sub[c] = (sub[c] - sub[c].mean()) / sub[c].std()
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.9))
    # (a) partial residuals: log tokens on coding, net of other regressors
    X, names = AD.design(sub, caps, True)
    y = sub.log_tokens.to_numpy(float)
    Xc = np.column_stack([np.ones(len(y)), X]); b, *_ = np.linalg.lstsq(Xc, y, rcond=None)
    res = y - Xc @ b + b[1] * sub.coding.to_numpy()
    ax = axs[0]
    ax.scatter(sub.coding, res - res.mean(), s=16, color=COL[0], alpha=0.7, edgecolor="none")
    g = np.linspace(sub.coding.min(), sub.coding.max(), 50)
    ax.plot(g, b[1] * (g - sub.coding.mean()), color=INK, lw=1.5)
    ax.set_xlabel("coding capability (SD)"); ax.set_ylabel("log tokens, partial residual")
    ax.set_title("(a) Usage and coding capability", loc="left", fontsize=9.5, color=INK)
    ax.grid(color=GRID, lw=0.8); ax.set_axisbelow(True)
    # (b) predicted tool calls per request across coding, at low and high agentic capability
    r = est["log_tool_rate|interaction"]
    g = np.linspace(-2, sub.coding.max(), 50)
    ax = axs[1]
    for a_, c, lab in ((-1, MUT, "agentic capability −1 SD"), (1, COL[1], "agentic capability +1 SD")):
        pred = r["coding"]["b"] * g + r["agentic"]["b"] * a_ + r["coding_x_agentic"]["b"] * g * a_
        base = np.log1p(sub.tool_rate.mean())
        ax.plot(g, np.expm1(base + pred), color=c, lw=2, label=lab)
    ax.set_xlabel("coding capability (SD)"); ax.set_ylabel("predicted tool calls per request")
    ax.set_title("(b) Agentic use: coding × agentic complementarity", loc="left", fontsize=9.5, color=INK)
    ax.legend(frameon=False, fontsize=8.5); ax.grid(color=GRID, lw=0.8); ax.set_axisbelow(True)
    fig.tight_layout(); fig.savefig(FIGS / "fig8_platform.png", dpi=200); plt.close(fig)


def fig_el_identification():
    """Economics Letters figure: (a) false positives of the frontier regression by strength of the common
    acceleration, with the acceleration measured in the real data; (b) error rates of three designs."""
    W = json.loads((DATA / "synthetic_sweep.json").read_text())
    R = pd.DataFrame(W["rows"]); A = W["anchors"]
    km, (klo, khi) = A["month_effects_slope_median"], A["month_effects_slope_ci90"]
    at = R.set_index("k_per_month")
    k0 = min(at.index, key=lambda x: abs(x - km))
    P = pd.DataFrame(json.loads((DATA / "synthetic_panel.json").read_text()))
    C = pd.DataFrame(json.loads((DATA / "calibration.json").read_text()))
    F = pd.DataFrame(json.loads((DATA / "synthetic.json").read_text()))
    F = F[F.estimator_trend & (F["T"] == 28)].set_index("dgp")
    tw = P[(P.estimator == "twfe") & (P["T"] == 35)].set_index("dgp")
    cl = C[C.variant == "latent"].set_index("dgp")
    designs = ["Frontier\nregression", "Two-way FE\npanel", "Bayesian panel,\nlatent compute"]
    vals = {
        "False explosion (N)": [at.loc[k0, "P_eig_gt_1"], tw.loc["N", "P_eig_gt_1"], cl.loc["N", "share_P_rho_gt_1_above_0.9"]],
        "False spillover (N)": [at.loc[k0, "P_ca_gt_005"], tw.loc["N", "P_coding_to_agentic_gt_0.05"], cl.loc["N", "share_P_ca_above_0.9"]],
        "Detects explosion (S)": [F.loc["S", "P_eig_gt_1"], tw.loc["S", "P_eig_gt_1"], cl.loc["S", "share_P_rho_gt_1_above_0.9"]],
        "Detects spillover (M)": [F.loc["M", "P_coding_to_agentic_gt_0.05"], tw.loc["M", "P_coding_to_agentic_gt_0.05"], cl.loc["M", "share_P_ca_above_0.9"]],
    }
    fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.9), gridspec_kw={"width_ratios": [1, 1.45]})
    ax = axs[0]
    ax.axvspan(klo, khi, color=GRID, lw=0, zorder=0)
    ax.axvline(km, color=MUT, lw=1, ls=":")
    ax.annotate("measured\n(90% band)", (khi, 0.04), xytext=(3, 0), textcoords="offset points", color=MUT, fontsize=7.5)
    ax.plot(R.k_per_month, R.P_eig_gt_1_M, "-", color=COL[0], marker="o", ms=3.5, lw=2, label="false explosion, world M (stable spillovers)")
    ax.plot(R.k_per_month, R.P_eig_gt_1, "-", color=COL[1], marker="o", ms=3.5, lw=2, label="false explosion, world N (no spillovers)")
    ax.plot(R.k_per_month, R.P_ca_gt_005, "--", color=INK, marker="o", ms=3.5, lw=2, label="false spillover, world N")
    ax.set_xlabel("common acceleration $k$ (per month)"); ax.set_ylim(-0.03, 1.05)
    ax.set_ylabel("share of samples (28 months)")
    ax.set_title("(a) Frontier regression", loc="left", fontsize=9.5, color=INK)
    ax.legend(frameon=False, fontsize=7.5, loc="upper center", bbox_to_anchor=(0.5, -0.2)); ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
    ax = axs[1]
    x = np.arange(3); w = 0.2
    cols = [COL[1], INK, "#9ecae1", COL[2]]
    for k, (lab, v) in enumerate(vals.items()):
        ax.bar(x + (k - 1.5) * w, v, w, color=cols[k], label=lab)
        for xi, vi in zip(x + (k - 1.5) * w, v):
            if vi < 0.005:
                ax.text(xi, 0.01, "0", ha="center", va="bottom", fontsize=8, color=MUT)
    ax.set_xticks(x); ax.set_xticklabels(designs, fontsize=8.5); ax.set_ylim(0, 1.05)
    ax.set_ylabel("share of synthetic samples")
    ax.set_title("(b) Error rates and power at the current sample length", loc="left", fontsize=9.5, color=INK)
    ax.legend(frameon=False, fontsize=8, ncol=2, loc="upper center", bbox_to_anchor=(0.5, -0.2))
    ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
    fig.tight_layout(); fig.savefig(FIGS / "fig_el_identification.png", dpi=200); plt.close(fig)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        globals()[sys.argv[1]](); raise SystemExit
    fig_frontier(); fig_B(); fig_power(); fig_posterior()
    if (DATA / "synthetic_panel.json").exists():
        fig_panel_mc()
    if (DATA / "bayes_panel_latentk_klatent.npy").exists():
        fig_compute()
    if (DATA / "calibration.json").exists():
        fig_calibration()
    if (DATA / "platform_estimates.json").exists():
        fig_platform()
    print("figures written")
