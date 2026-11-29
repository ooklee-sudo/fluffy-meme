"""Downstream inference for three constructs at natural prevalence, with prediction-powered correction.

Constructs (1,000 random items each; complaint = customer complaints (Preotiuc-Pietro et al. 2019), misinfo = COVID-19 misinformation (Patwa et al. 2021), coded by the human labels and by every LLM coder under the main prompt):
  hate       Measuring Hate Speech comments; outcome hate (1/0); cue = profanity keyword; groups = platform
  sentiment  TweetEval sentiment test tweets; outcome negative (1/0); cue = negation word; controls: hashtag, '!'
  stance     TweetEval stance test tweets (5 targets); outcome against (1/0); cue = tweet names the target;
             groups = target
For hate, coders are also run with a "boundary" prompt that spells out the codebook's exclusions.

Estimands: prevalence; the cue coefficient in a linear probability model (cue + log words + controls + group fixed
effects: the "simple" model); and, for hate and stance, the coefficient of a cue x group interaction in a "rich"
model with all cue x group interactions and extra text controls.

Estimators, for each of --draws random labelled subsets of --n-lab items:
  human-only  OLS on the labelled items alone, heteroskedasticity-robust (HC0) interval; 'not identified' when the
              labelled design matrix is rank-deficient
  PPI         prediction-powered OLS (Angelopoulos et al. 2023): theta = S^-1 [ mean_U(x yhat) + mean_L(x (y - yhat)) ]
              with S = X'X / N from all items (features are known for every item)
  PPI++       the same with the model term weighted by lambda in [0, 1], chosen per coefficient to minimise the
              estimated variance (Angelopoulos, Duchi and Zrnic 2023); lambda = 0 ignores the model
Intervals for PPI and PPI++ are normal intervals from the plug-in variance. The benchmark is OLS on human labels for
all 1,000 items.

    python downstream2.py      # results/downstream2.txt, downstream2.csv
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

import tasks as T
from downstream import PROFANITY
from run import MODELS

RES = Path(__file__).parent / "results"
NEGATION = re.compile(r"\b(?:not|no|never|nothing|nobody|none|nor|cannot)\b|n't\b", re.I)
TARGET_WORDS = {"stance_abortion": r"abortion", "stance_atheism": r"atheis", "stance_climate": r"climate|global warming",
                "stance_feminist": r"feminis", "stance_hillary": r"hillary|clinton"}
POSITIVE = {"hate": "hate", "sentiment": "negative", "stance": "against", "complaint": "complaint",
            "misinfo": "misinformation"}
TASK = {"hate": "mhs_pop", "sentiment": "sent_pop", "stance": "stance_pop", "complaint": "complaint_pop",
        "misinfo": "covid_pop"}


def text_controls(texts, question=True):
    cols = [np.log1p([len(t.split()) for t in texts]), [1.0 if "!" in t else 0.0 for t in texts]]
    if question:
        cols.append([1.0 if "?" in t else 0.0 for t in texts])
    cols.append([1.0 if re.search(r"\byou\b|\byour\b", t, re.I) else 0.0 for t in texts])
    return np.column_stack(cols)


def fe(groups, base):
    levels = [g for g in sorted(set(groups), key=str) if g != base]
    return np.array([[1.0 if g == l else 0.0 for l in levels] for g in groups]), levels


def designs(construct, items):
    """-> dict name -> (X, index of the target coefficient, label of the target)"""
    texts = [it["text"] for it in items]
    logw = np.log1p([len(t.split()) for t in texts])[:, None]
    one = np.ones((len(items), 1))
    out = {"prevalence": (one, 0, "prevalence")}
    if construct == "hate":
        mhs = pd.read_parquet(T.DATA / "mhs.parquet").groupby("comment_id")["platform"].first()
        g = [int(mhs[int(it["id"].split("-")[-1])]) for it in items]
        cue = np.array([1.0 if PROFANITY.search(t) else 0.0 for t in texts])[:, None]
        base, focus = 0, 3
    elif construct == "stance":
        g = [it["base"] for it in items]
        cue = np.array([1.0 if re.search(TARGET_WORDS[it["base"]], it["text"], re.I) else 0.0 for it in items])[:, None]
        base, focus = "stance_hillary", "stance_abortion"
    elif construct == "complaint":
        g = [it["domain"] for it in items]
        cue = np.array([1.0 if "?" in t else 0.0 for t in texts])[:, None]
        base, focus = "random_reply", "transport"
    else:
        g = None
        if construct == "misinfo":
            cue = np.array([1.0 if "http" in t else 0.0 for t in texts])[:, None]
        else:
            cue = np.array([1.0 if NEGATION.search(t) else 0.0 for t in texts])[:, None]
    if g is None:
        ctrl = np.column_stack([[1.0 if "#" in t else 0.0 for t in texts], [1.0 if "!" in t else 0.0 for t in texts]])
        out["cue"] = (np.hstack([one, cue, logw, ctrl]), 1, "link" if construct == "misinfo" else "negation")
        return out
    F, levels = fe(g, base)
    name = {"hate": "profanity", "stance": "names target", "complaint": "question"}[construct]
    out["cue"] = (np.hstack([one, cue, logw, F]), 1, name)
    inter = F * cue
    X = np.hstack([one, cue, F, inter, text_controls(texts, question=construct != "complaint")])
    j = 2 + len(levels) + levels.index(focus)
    out["interaction"] = (X, j, f"cue x {focus}")
    return out


def ols(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]


def human_only(X, y, j):
    if np.linalg.matrix_rank(X) < X.shape[1]:
        return None
    XtX_inv = np.linalg.inv(X.T @ X)
    b = XtX_inv @ X.T @ y
    e = y - X @ b
    V = XtX_inv @ (X.T * e ** 2) @ X @ XtX_inv
    return b[j], 1.96 * np.sqrt(V[j, j])


def ppi(X, y, yhat, lab, unl, j, tuned, rng=None):
    """Prediction-powered OLS coefficient j with S from all items; lambda = 1 (PPI) or variance-optimal (PPI++).

    For PPI++ lambda is cross-fitted: the labelled items are split in two halves and each half uses the lambda
    estimated on the other, which removes the small-sample bias of estimating lambda on the same items."""
    S_inv = np.linalg.pinv(X.T @ X / len(X))
    w = X @ S_inv[j]  # influence weights for coefficient j
    a_all = w * yhat
    a_l, a_u = a_all[lab], a_all[unl]
    b_l = w[lab] * y[lab]
    n, nu = len(lab), len(unl)
    var_f = np.var(a_all, ddof=1)

    def lam_of(k):
        if var_f <= 0 or len(k) < 3:
            return 0.0
        return float(np.clip(np.cov(b_l[k], a_l[k])[0, 1] / ((1 + n / nu) * var_f), 0, 1))
    if tuned:
        perm = (rng or np.random.default_rng(0)).permutation(n)
        h1, h2 = perm[: n // 2], perm[n // 2:]
        lam_i = np.empty(n)
        lam_i[h1], lam_i[h2] = lam_of(h2), lam_of(h1)
    else:
        lam_i = np.ones(n)
    lam = lam_i.mean()
    resid = b_l - lam_i * a_l
    est = lam * a_u.mean() + resid.mean()
    var = lam ** 2 * np.var(a_u, ddof=1) / nu + np.var(resid, ddof=1) / n
    return est, 1.96 * np.sqrt(var), lam


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-lab", type=int, default=100)
    ap.add_argument("--draws", type=int, default=500)
    a = ap.parse_args()
    recs = [json.loads(l) for l in (RES / "replies.jsonl").read_text(encoding="utf-8").splitlines()]
    lines, rows = [], []
    for construct, task in TASK.items():
        items = T.load(task, 1000)
        ids = [it["id"] for it in items]
        pos = POSITIVE[construct]
        y = np.array([1.0 if it["gold"] == pos else 0.0 for it in items])
        preds = {}
        for r in recs:
            if r["task"] == task and r.get("variant", "definition") in ("definition", "boundary"):
                key = r["model"] + ("+boundary" if r.get("variant") == "boundary" else "")
                preds.setdefault(key, {})[r["id"]] = 1.0 if r["label"] == pos else 0.0
        coders = [c for c in list(MODELS) + [m + "+boundary" for m in MODELS]
                  if c in preds and all(i in preds[c] for i in ids)]
        D = designs(construct, items)
        N = len(items)
        lines.append(f"\n=== {construct}: {N} items, outcome '{pos}', human prevalence {y.mean():.3f}, var(y) {y.var():.3f}")
        rng = np.random.default_rng(0)
        draws = [rng.choice(N, a.n_lab, replace=False) for _ in range(a.draws)]
        draws = [(lab, np.setdiff1d(np.arange(N), lab)) for lab in draws]
        for est_name, (X, j, label) in D.items():
            truth = ols(X, y)[j]
            ho = [human_only(X[lab], y[lab], j) for lab, _ in draws]
            ok = [h for h in ho if h is not None]
            ho_width = np.mean([2 * h[1] for h in ok]) if ok else np.nan
            ho_cover = np.mean([abs(h[0] - truth) <= h[1] for h in ok]) if ok else np.nan
            ho_bias = np.mean([h[0] for h in ok]) - truth if ok else np.nan
            ho_sd = np.std([h[0] for h in ok]) if ok else np.nan
            lines.append(f"\n  {est_name} [{label}]: human (all items) {truth:.3f}; human-only with {a.n_lab}: "
                         f"not identified in {1 - len(ok) / len(ho):.0%} of draws, bias {ho_bias:+.3f}, "
                         f"sd {ho_sd:.3f}, width {ho_width:.3f}, cover {ho_cover:.0%}")
            lines.append(f"  {'coder':<20}{'agree':>6}{'naive':>8}{'bias':>8}{'PPI bias':>9}{'cover':>6}{'w/ho':>6}"
                         f"{'PPI++ bias':>11}{'cover':>6}{'w/ho':>6}{'lambda':>7}{'var(y-f)':>9}")
            for c in coders:
                f = np.array([preds[c][i] for i in ids])
                naive = ols(X, f)[j]
                res = {}
                for tuned in (False, True):
                    out = [ppi(X, y, f, lab, unl, j, tuned) for lab, unl in draws]
                    est = np.array([o[0] for o in out]); hw = np.array([o[1] for o in out])
                    res[tuned] = (est.mean() - truth, np.mean(np.abs(est - truth) <= hw), np.mean(2 * hw) / ho_width,
                                  np.mean([o[2] for o in out]), est.std())
                vd = np.var(y - f)
                lines.append(f"  {c:<20}{(f == y).mean():>6.0%}{naive:>8.3f}{naive - truth:>+8.3f}"
                             f"{res[False][0]:>+9.3f}{res[False][1]:>6.0%}{res[False][2]:>6.2f}"
                             f"{res[True][0]:>+11.3f}{res[True][1]:>6.0%}{res[True][2]:>6.2f}{res[True][3]:>7.2f}{vd:>9.3f}")
                rows.append(dict(construct=construct, estimand=est_name, target=label, coder=c, truth=truth,
                                 agree=(f == y).mean(), naive=naive, naive_bias=naive - truth,
                                 fp=((f == 1) & (y == 0)).mean(), fn=((f == 0) & (y == 1)).mean(), var_diff=vd,
                                 var_y=y.var(), ppi_bias=res[False][0], ppi_cover=res[False][1],
                                 ppi_width_ratio=res[False][2], ppi_sd=res[False][4],
                                 ppipp_bias=res[True][0], ppipp_cover=res[True][1], ppipp_width_ratio=res[True][2],
                                 ppipp_lambda=res[True][3], ppipp_sd=res[True][4],
                                 ho_not_identified=1 - len(ok) / len(ho), ho_bias=ho_bias, ho_sd=ho_sd,
                                 ho_width=ho_width, ho_cover=ho_cover))
    lines.append(f"\nw/ho = mean interval width relative to the human-only interval (identified draws); "
                 f"{a.draws} draws of {a.n_lab} labelled items.")
    text = "\n".join(lines)
    print(text)
    (RES / "downstream2.txt").write_text(text + "\n", encoding="utf-8")
    pd.DataFrame(rows).to_csv(RES / "downstream2.csv", index=False, float_format="%.4f")


if __name__ == "__main__":
    main()
