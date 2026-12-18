"""Figures 1 and 2 of the manuscript, drawn from data/defence_results.csv (s15_defence.py) and the Gemini judge scores.
python3 make_figures.py      ->  Figure1.png, Figure2.png (300 dpi) in the current directory
"""
import os
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from sklearn.metrics import roc_auc_score
from common import DATA

R = pd.read_csv(os.path.join(DATA, "defence_results.csv")); MAIN = R[R.target != "econ"]
GENS = [("claude", "Claude"), ("gpt4o", "GPT-4o"), ("llama", "Llama"), ("deepseek", "DeepSeek")]
CONDS = ["orig", "edit1.0", "rewrite", "hybrid1.0", "rewrite2", "noise10", "mix50", "bok_rw", "bok_mix"]
CL = {"orig": "None", "edit1.0": "Feature edit", "rewrite": "LLM rewrite", "hybrid1.0": "Rewrite + edit", "rewrite2": "Rewrite twice", "noise10": "10% typos",
      "mix50": "50% human sentences", "bok_rw": "Guided rewrite", "bok_mix": "Guided mixing"}
ML = {"sc": "Count screen", "ll": "Log-likelihood", "bi": "Binoculars", "fd": "Fast-DetectGPT", "tf": "TF-IDF classifier", "rb": "RoBERTa classifier",
      "dl": "Two-sided log-likelihood*", "mean4": "Ensemble, mean*", "top2": "Ensemble, top-2*", "judge": "Gemini 2.5 Pro judge"}
METH = ["sc", "ll", "bi", "fd", "tf", "rb", "dl", "mean4", "top2"]

def cell(m, g, c):
    x = MAIN[(MAIN.method == m) & (MAIN.generator == g) & (MAIN.cond == c)]
    return float(x.auc.iloc[0]) if len(x) else np.nan

# Judge AUCs: negatives are the Gemini scores of the evaluation humans; the judge was run on a subset of conditions.
# attack_judge_scores.csv (s8_attack_eval.py judge: unattacked, feature edit, rewrite, rewrite + edit) feeds those cells of the judge row;
# when it is absent, those cells are left blank.
samp = pd.read_csv(os.path.join(DATA, "judge_sample.csv")); jc = pd.read_csv(os.path.join(DATA, "judge_scores.csv"))
hum = jc[(jc.judge == "gemini") & jc.id.isin(samp[samp.generator == "human"].id)].p_ai.dropna().values
J = {}
for fn in ("attack_judge_scores", "attacked2_judge_scores", "attacked_bok_judge_scores", "attacked_ds_judge_scores", "attacked2_ds_judge_scores"):
    p = os.path.join(DATA, fn + ".csv")
    if not os.path.exists(p): continue
    j = pd.read_csv(p).dropna(subset=["p_ai"]); j["g"] = j.id.str.split(":").str[0]
    for (g, c), x in j.groupby(["g", "cond"]):
        J[(g, c)] = roc_auc_score(np.r_[np.zeros(len(hum)), np.ones(len(x))], np.r_[hum, x.p_ai.values])

# Figure 1: AUC of every method under every attack, by generator
fig, axs = plt.subplots(1, 4, figsize=(13.5, 4.1), sharey=True); rows_m = METH + ["judge"]
for ax, (g, gl) in zip(axs, GENS):
    mat = np.array([[J.get((g, c), np.nan) if m == "judge" else cell(m, g, c) for c in CONDS] for m in rows_m])
    im = ax.imshow(mat, vmin=0.3, vmax=1.0, cmap="viridis", aspect="auto")
    ax.set_xticks(range(len(CONDS))); ax.set_xticklabels([CL[c] for c in CONDS], rotation=60, ha="right", fontsize=7); ax.set_title(gl, fontsize=10)
    for i in range(mat.shape[0]):
        for k in range(mat.shape[1]):
            if not np.isnan(mat[i, k]): ax.text(k, i, f"{mat[i,k]:.2f}", ha="center", va="center", fontsize=5.8, color="white" if mat[i, k] < 0.7 else "black")
    ax.axhline(5.5, color="w", lw=1.5)
axs[0].set_yticks(range(len(rows_m))); axs[0].set_yticklabels([ML[m] for m in rows_m], fontsize=7.5)
fig.colorbar(im, ax=axs, shrink=0.8, label="AUC"); fig.savefig("Figure1.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# Figure 2: (a) worst case per method, (b) AUC on Claude papers by attack
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.5, 7.5))
worst = [MAIN[(MAIN.method == m) & (MAIN.cond != "orig") & MAIN.cond.isin(CONDS)].auc.min() for m in METH]
a1.barh(range(len(METH)), worst, color=["#7f7f7f"] * 6 + ["#2a6f97"] * 3); a1.set_yticks(range(len(METH))); a1.set_yticklabels([ML[m] for m in METH], fontsize=8)
a1.invert_yaxis(); a1.axvline(0.5, color="k", lw=0.6, ls="--"); a1.set_xlim(0, 1); a1.set_xlabel("Lowest AUC over 4 generators × 8 attacks"); a1.set_title("(a) Worst case", fontsize=9, loc="left")
for i, v in enumerate(worst): a1.text(v + 0.01, i, f"{v:.2f}", va="center", fontsize=7)
xs = np.arange(len(CONDS))
for m, col, ls in (("fd", "#7f7f7f", "-"), ("dl", "#6fa8c7", "--"), ("mean4", "#2a6f97", "-")):
    a2.plot(xs, [cell(m, "claude", c) for c in CONDS], marker="o", ms=3, color=col, ls=ls, label=ML[m].rstrip("*"))
a2.set_xticks(xs); a2.set_xticklabels([CL[c] for c in CONDS], rotation=55, ha="right", fontsize=7); a2.set_ylim(0.2, 1.02); a2.axhline(0.5, color="k", lw=0.6, ls=":")
a2.set_ylabel("AUC (Claude papers)"); a2.set_title("(b) Complementary failures", fontsize=9, loc="left"); a2.legend(fontsize=7, frameon=False, loc="lower left")
fig.tight_layout(); fig.savefig("Figure2.png", dpi=300); plt.close(fig)
print("wrote Figure1.png, Figure2.png; worst-case AUC:", dict(zip(METH, np.round(worst, 2))))
