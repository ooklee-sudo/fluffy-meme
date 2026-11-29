"""Item-level test of Proposition 1: do larger models gain most on items that the words alone do not decide?

Items are split by whether a bag-of-words classifier (lexical.py) codes them correctly ("surface" items) or not
("beyond-surface" items). For each group we estimate the change in accuracy per doubling of parameters across
the eight open-weight models, with family fixed effects, under the main prompt. Proposition 1 predicts a steeper
slope for beyond-surface items. Intervals: 500 bootstrap resamples of items within each task; the pooled
estimate weighs tasks equally.

    python item_level.py      # results/item_level.txt, item_level.csv
"""
from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

import tasks as T
from run import MODELS

RES = Path(__file__).parent / "results"


def slope(acc: dict, models, items):
    """Within-family slope of mean accuracy on log2(size) over the given items."""
    if not items:
        return np.nan
    X, Y, F = [], [], []
    for m in models:
        X.append(np.log2(MODELS[m][2])); Y.append(np.mean([acc[(m, i)] for i in items])); F.append(MODELS[m][1])
    X, Y, F = np.array(X), np.array(Y), np.array(F)
    for f in set(F):
        k = F == f
        X[k] -= X[k].mean(); Y[k] -= Y[k].mean()
    return float((X * Y).sum() / (X * X).sum())


def main():
    lex = {(r["task"], r["id"]): int(r["lexical_correct"]) for r in csv.DictReader(open(RES / "lexical_items.csv"))}
    models = [m for m in MODELS if MODELS[m][2]]
    acc = defaultdict(dict)
    for l in (RES / "replies.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        if r.get("variant", "definition") == "definition":
            acc[r["task"]][(r["model"], r["id"])] = float(r["label"] == r["gold"])
    tasks = [t for t in T.TASKS + list(T.HH_TASKS) if all((m, it["id"]) in acc[t] for m in models for it in T.load(t, 200))]
    rng = np.random.default_rng(0)
    out, rows, pooled = [], [], {"surface": [], "beyond": [], "diff": []}
    out.append(f"{'task':<16}{'n surf.':>8}{'n beyond':>9}{'slope surface':>15}{'slope beyond':>14}{'difference':>12}{'95% CI':>18}")
    boots_all = []
    for t in tasks:
        ids = [it["id"] for it in T.load(t, 200)]
        s_ids = [i for i in ids if lex.get((t, i)) == 1]
        b_ids = [i for i in ids if lex.get((t, i)) == 0]
        ss, sb = slope(acc[t], models, s_ids), slope(acc[t], models, b_ids)
        bs = []
        for _ in range(500):
            s2 = list(rng.choice(s_ids, len(s_ids))) if s_ids else []
            b2 = list(rng.choice(b_ids, len(b_ids))) if b_ids else []
            bs.append(slope(acc[t], models, b2) - slope(acc[t], models, s2))
        boots_all.append(bs)
        lo, hi = np.percentile(bs, 2.5), np.percentile(bs, 97.5)
        out.append(f"{t:<16}{len(s_ids):>8}{len(b_ids):>9}{ss:>15.3f}{sb:>14.3f}{sb - ss:>+12.3f}   [{lo:+.3f}, {hi:+.3f}]")
        rows.append((t, len(s_ids), len(b_ids), ss, sb, sb - ss, lo, hi))
        pooled["surface"].append(ss); pooled["beyond"].append(sb); pooled["diff"].append(sb - ss)
    pb = np.mean(np.array(boots_all), axis=0)
    out.append(f"\npooled over {len(tasks)} tasks (equal weight): slope surface {np.mean(pooled['surface']):.3f}, "
               f"beyond {np.mean(pooled['beyond']):.3f}, difference {np.mean(pooled['diff']):+.3f} "
               f"[{np.percentile(pb, 2.5):+.3f}, {np.percentile(pb, 97.5):+.3f}]; "
               f"difference positive in {sum(d > 0 for d in pooled['diff'])} of {len(tasks)} tasks")
    text = "\n".join(out)
    print(text)
    (RES / "item_level.txt").write_text(text + "\n", encoding="utf-8")
    with open(RES / "item_level.csv", "w", encoding="utf-8") as f:
        f.write("task,n_surface,n_beyond,slope_surface,slope_beyond,difference,ci_lo,ci_hi\n")
        for r in rows:
            f.write(",".join([r[0], str(r[1]), str(r[2])] + [f"{x:.4f}" for x in r[3:]]) + "\n")


if __name__ == "__main__":
    main()
