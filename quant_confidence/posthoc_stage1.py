"""Post hoc analysis of extension stage 1, written AFTER the fixed analysis failed.

    python posthoc_stage1.py [results/ext] [--splits 200]

It does not change the verdict of extension.py. It reports the planned Brier
score and abstention risk, the gap expected from sampling error alone, and how
the comparison varies over random halves of the same questions.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from extension import METHODS, abs_gaps, betas, cells, fit_beta, load, tune_mask
from recalibrate import arrays, softmax

SPLIT_METHODS = ("transfer", "soft", "agree", "match", "labels")


def secondary(cs, cal, ev):
    rows = []
    for model, cond, lang, zf, zq, y, _ in cs:
        for m, b in betas(zf[cal], zq[cal], y[cal], fit_beta(zf[cal], y[cal])).items():
            p = softmax(zq[ev] * b)
            hit, conf = p.argmax(1) == y[ev], p.max(1)
            keep = np.argsort(-conf, kind="stable")[:len(ev) // 2]
            hit_cal = zq[cal].argmax(1) == y[cal]
            rows.append(dict(model=model, condition=cond, lang=lang, method=m,
                             gap=conf.mean() - hit.mean(),
                             brier=((p - np.eye(4)[y[ev]]) ** 2).sum(1).mean(),
                             error_at_half_coverage=1 - hit[keep].mean(),
                             sampling_sd=np.sqrt(hit.var() / len(ev) + hit_cal.var() / len(cal))))
    return pd.DataFrame(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", nargs="?", default="results/ext")
    ap.add_argument("--splits", type=int, default=200)
    args = ap.parse_args()
    cs = cells({m: arrays(r) for m, r in load(args.folder).items()})
    n = len(cs[0][5])
    mask = tune_mask(n)
    t = secondary(cs, np.flatnonzero(mask), np.flatnonzero(~mask))
    t.to_csv(Path(args.folder) / "posthoc_secondary.csv", index=False)
    print(t.groupby("method")[["brier", "error_at_half_coverage"]].mean().loc[list(METHODS)].round(4).to_string())
    floor = np.sqrt(2 / np.pi) * t[t.method == "labels"].sampling_sd.mean()
    print(f"mean |gap| expected from sampling error alone: {100*floor:.2f} points")

    gaps = []
    for s in range(args.splits):
        o = np.random.default_rng(1000 + s).permutation(n)
        gaps.append(abs_gaps(cs, o[:n // 2], o[n // 2:], SPLIT_METHODS).mean(0))
    g = pd.DataFrame(100 * np.array(gaps), columns=SPLIT_METHODS)
    g.to_csv(Path(args.folder) / "posthoc_splits.csv", index_label="split")
    gain = g.transfer - g.soft
    print(g.mean().round(2).to_string())
    print(f"transfer - soft: mean {gain.mean():.2f}, positive in {100*(gain > 0).mean():.0f}% of splits")


if __name__ == "__main__":
    main()
