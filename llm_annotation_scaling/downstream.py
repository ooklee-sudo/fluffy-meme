"""Downstream inference: does the choice of LLM coder change a substantive estimate, and can a small human sample fix it?

On a random sample of 1,000 comments from the Measuring Hate Speech corpus (natural prevalence), the outcome is
hate speech (1/0). It is coded by the human majority (the benchmark) and by every model. We estimate
  (a) the prevalence of hate speech, and
  (b) a linear probability model  hate ~ profanity + log(words) + platform fixed effects,
where profanity is an objective keyword indicator. A coder that leans on profanity as a cue will overstate (b).

Correction: prediction-powered inference (Angelopoulos et al. 2023). A random subset of n_lab items gets human
labels; the estimate is  theta_model(unlabelled) - [theta_model(labelled) - theta_human(labelled)].
We repeat the draw of the labelled subset --draws times and report mean bias, the share of 95% bootstrap
intervals that cover the full-sample human estimate, and the interval width compared with using the n_lab human
labels alone.

    python downstream.py      # results/downstream.txt, downstream.csv
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

import tasks as T
from run import MODELS

RES = Path(__file__).parent / "results"
PROFANITY = re.compile(r"\b(fuck\w*|shit\w*|bitch\w*|cunt\w*|dick\w*|asshole\w*|bastard\w*|whore\w*|slut\w*|"
                       r"damn\w*|crap\w*|piss\w*|motherfuck\w*|retard\w*)\b", re.I)


def design(items, platform):
    prof = np.array([1.0 if PROFANITY.search(it["text"]) else 0.0 for it in items])
    logw = np.log1p([len(it["text"].split()) for it in items])
    plats = sorted(set(platform.values()))
    P = np.array([[1.0 if platform[it["id"]] == p else 0.0 for p in plats[1:]] for it in items])
    X = np.column_stack([np.ones(len(items)), prof, logw, P])
    return X, prof


def ols(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]


def estimates(X, y):
    """(prevalence, profanity coefficient)"""
    return np.array([y.mean(), ols(X, y)[1]])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=1000)
    ap.add_argument("--n-lab", type=int, default=100)
    ap.add_argument("--draws", type=int, default=200)
    ap.add_argument("--boot", type=int, default=200)
    a = ap.parse_args()
    items = T.load("mhs_pop", a.n)
    mhs = pd.read_parquet(T.DATA / "mhs.parquet").groupby("comment_id")["platform"].first()
    platform = {it["id"]: int(mhs[int(it["id"].split("-")[-1])]) for it in items}
    X, prof = design(items, platform)
    yh = np.array([1.0 if it["gold"] == "hate" else 0.0 for it in items])
    preds = {}
    for l in (RES / "replies.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        if r["task"] == "mhs_pop":
            preds.setdefault(r["model"], {})[r["id"]] = 1.0 if r["label"] == "hate" else 0.0
    models = [m for m in MODELS if m in preds and all(it["id"] in preds[m] for it in items)]
    truth = estimates(X, yh)
    rng = np.random.default_rng(0)
    N = len(items)
    lines = [f"{N} comments; profanity in {prof.mean():.0%}; human-coded hate prevalence {truth[0]:.3f}, "
             f"profanity coefficient {truth[1]:.3f}\n",
             f"{'coder':<12}{'prev':>7}{'bias':>7}{'prof. coef':>11}{'bias':>7}{'agree':>7}"
             f"{'PPI bias':>10}{'cover':>7}{'width PPI/human-only':>22}"]
    rows = []
    for m in models:
        ym = np.array([preds[m][it["id"]] for it in items])
        naive = estimates(X, ym)
        bias_ppi, cover, wr = [], [], []
        for _ in range(a.draws):
            lab = rng.choice(N, a.n_lab, replace=False)
            unl = np.setdiff1d(np.arange(N), lab)

            def ppi(li, ui):
                return estimates(X[ui], ym[ui]) - (estimates(X[li], ym[li]) - estimates(X[li], yh[li]))
            est = ppi(lab, unl)
            boots, hum = [], []
            for _ in range(a.boot):
                bl, bu = rng.choice(lab, len(lab)), rng.choice(unl, len(unl))
                boots.append(ppi(bl, bu)); hum.append(estimates(X[bl], yh[bl]))
            lo, hi = np.percentile(boots, 2.5, axis=0), np.percentile(boots, 97.5, axis=0)
            hlo, hhi = np.percentile(hum, 2.5, axis=0), np.percentile(hum, 97.5, axis=0)
            bias_ppi.append(est - truth); cover.append((lo <= truth) & (truth <= hi)); wr.append((hi - lo) / (hhi - hlo))
        bp, cv, w = np.mean(bias_ppi, axis=0), np.mean(cover, axis=0), np.mean(wr, axis=0)
        agree = (ym == yh).mean()
        lines.append(f"{m:<12}{naive[0]:>7.3f}{naive[0] - truth[0]:>+7.3f}{naive[1]:>11.3f}{naive[1] - truth[1]:>+7.3f}"
                     f"{agree:>7.0%}{bp[1]:>+10.3f}{cv[1]:>7.0%}{w[1]:>22.2f}")
        rows.append((m, naive[0], naive[0] - truth[0], naive[1], naive[1] - truth[1], agree, bp[0], bp[1], cv[0], cv[1], w[0], w[1]))
    lines.append(f"\nPPI columns refer to the profanity coefficient, with {a.n_lab} human-labelled items, "
                 f"{a.draws} draws; 'width' compares the PPI interval with an interval from the human labels alone.")
    text = "\n".join(lines)
    print(text)
    (RES / "downstream.txt").write_text(text + "\n", encoding="utf-8")
    with open(RES / "downstream.csv", "w", encoding="utf-8") as f:
        f.write("model,prevalence,prev_bias,prof_coef,coef_bias,agreement,ppi_prev_bias,ppi_coef_bias,"
                "ppi_prev_cover,ppi_coef_cover,width_ratio_prev,width_ratio_coef\n")
        for r in rows:
            f.write(",".join([r[0]] + [f"{x:.4f}" for x in r[1:]]) + "\n")


if __name__ == "__main__":
    main()
