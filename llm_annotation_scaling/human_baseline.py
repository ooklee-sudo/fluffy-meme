"""Human-human baseline: how well does one human agree with the other humans, compared with each model?

For every item of the three annotator-level datasets (hate: Measuring Hate Speech; emotion: GoEmotions;
irony: EPIC), one annotator is held out at random and the majority label of the remaining annotators is the
reference (items whose remaining annotators tie are skipped in that draw). The held-out human and every
model are scored against the same reference. This is repeated over --draws random hold-outs, and the
macro-F1 is averaged. Krippendorff's alpha over all annotators is reported as well.

    python human_baseline.py      # results/human_baseline.txt, human_baseline.csv
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

import tasks as T
from analyze import macro_f1
from run import MODELS

RES = Path(__file__).parent / "results"


def kripp_alpha_nominal(units: list[list[str]]) -> float:
    units = [u for u in units if len(u) >= 2]
    vals = sorted({v for u in units for v in u})
    ix = {v: i for i, v in enumerate(vals)}
    o = np.zeros((len(vals), len(vals)))
    for u in units:
        m = len(u)
        for i in range(m):
            for j in range(m):
                if i != j:
                    o[ix[u[i]], ix[u[j]]] += 1 / (m - 1)
    n_c, n = o.sum(1), o.sum()
    d_o = (o * (1 - np.eye(len(vals)))).sum() / n
    d_e = (np.outer(n_c, n_c) * (1 - np.eye(len(vals)))).sum() / (n * (n - 1))
    return 1 - d_o / d_e


def majority(labels_):
    c = Counter(labels_).most_common()
    return c[0][0] if len(c) == 1 or c[0][1] > c[1][1] else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--draws", type=int, default=200)
    a = ap.parse_args()
    preds = defaultdict(dict)  # (model, task) -> id -> label
    for l in (RES / "replies.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        if r["task"] in T.HH_TASKS:
            preds[(r["model"], r["task"])][r["id"]] = r["label"] or "__invalid__"
    models = [m for m in MODELS if any(k[0] == m for k in preds)]
    rng = np.random.default_rng(0)
    lines, rows = [], []
    out = lines.append
    out("Agreement with the majority of the other human annotators (macro-F1, mean over random hold-outs)\n")
    for task in T.HH_TASKS:
        items = T.load(task, a.n)
        labs = T.labels(task)
        alpha = kripp_alpha_nominal([it["annotators"] for it in items])
        human, model = [], defaultdict(list)
        for _ in range(a.draws):
            gold, hum, keep = [], [], []
            for it in items:
                anns = list(it["annotators"])
                k = rng.integers(len(anns))
                held = anns.pop(k)
                g = majority(anns)
                if g is None:
                    continue
                gold.append(g); hum.append(held); keep.append(it["id"])
            human.append(macro_f1(gold, hum, labs))
            for m in models:
                p = preds.get((m, task), {})
                if all(i in p for i in keep):
                    model[m].append(macro_f1(gold, [p[i] for i in keep], labs))
        h, lo, hi = np.mean(human), np.percentile(human, 2.5), np.percentile(human, 97.5)
        out(f"{task}  ({len(items)} items, {np.mean([len(i['annotators']) for i in items]):.1f} annotators per item, "
            f"Krippendorff's alpha among humans {alpha:.2f})")
        out(f"  {'one human vs others':<24}{h:>6.2f}   [{lo:.2f}, {hi:.2f}] over hold-outs")
        rows.append((task, "human", h, alpha))
        for m in models:
            if model[m]:
                v = np.mean(model[m])
                tag = "  >= human" if v >= h else ("  within 0.05" if v >= h - 0.05 else "")
                out(f"  {m:<24}{v:>6.2f}{tag}")
                rows.append((task, m, v, alpha))
        out("")
    text = "\n".join(lines)
    print(text)
    (RES / "human_baseline.txt").write_text(text, encoding="utf-8")
    with open(RES / "human_baseline.csv", "w", encoding="utf-8") as f:
        f.write("task,rater,macro_f1_vs_other_humans,human_alpha\n")
        for t, m, v, al in rows:
            f.write(f"{t},{m},{v:.4f},{al:.4f}\n")


if __name__ == "__main__":
    main()
