"""Surface recoverability of each construct: how well a bag-of-words classifier recovers the human labels.

A TF-IDF (word uni- and bigrams) logistic regression is trained on each task's training data and scored on the
same evaluation items the LLMs coded. A high macro-F1 means the construct can largely be read from which words
occur (low inferential distance); a low score means coding needs more than the words (high inferential
distance). This gives an objective, model-independent measure to test Proposition 1 at the task level.

Training data: TweetEval train splits; SciFact train claims (claim + abstract); PUBHEALTH train split; for the
annotator-level datasets, all qualifying items not used for evaluation (majority label).

    python lexical.py      # results/lexical.csv (per task), results/lexical_items.csv (per item)
"""
from __future__ import annotations

from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

import tasks as T
from analyze import macro_f1

RES = Path(__file__).parent / "results"


def train_items(task: str) -> list[dict]:
    eval_ids = {it["id"] for it in T.load(task, 200)}
    if task in T.TWEET_TASKS:
        pool = T._tweet_items(task, "train")
    elif task == "scifact":
        pool = T._scifact_items("train")
    elif task == "pubhealth":
        pool = T._pubhealth_items("train")
    else:
        pool = T._hh_items(task)
    return [p for p in pool if p["id"] not in eval_ids]


def main():
    rows, items = [], []
    for task in T.TASKS + list(T.HH_TASKS):
        tr, ev = train_items(task), T.load(task, 200)
        vec = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True, max_features=200_000)
        X = vec.fit_transform([t["text"] for t in tr])
        clf = LogisticRegression(max_iter=3000, class_weight="balanced", C=4.0)
        clf.fit(X, [t["gold"] for t in tr])
        pred = clf.predict(vec.transform([t["text"] for t in ev]))
        f1 = macro_f1([t["gold"] for t in ev], list(pred), T.labels(task))
        rows.append((task, len(tr), f1))
        items += [(task, t["id"], int(p == t["gold"])) for t, p in zip(ev, pred)]
        print(f"{task:<16} train={len(tr):>6}  lexical macro-F1={f1:.3f}")
    with open(RES / "lexical.csv", "w", encoding="utf-8") as f:
        f.write("task,n_train,lexical_macro_f1\n")
        for t, n, v in rows:
            f.write(f"{t},{n},{v:.4f}\n")
    # per-item: did the bag-of-words model get the item right? (surface-recoverable item)
    with open(RES / "lexical_items.csv", "w", encoding="utf-8") as f:
        f.write("task,id,lexical_correct\n")
        for t, i, c in items:
            f.write(f"{t},{i},{c}\n")


if __name__ == "__main__":
    main()
