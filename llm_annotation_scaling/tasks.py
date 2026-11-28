"""Annotation tasks with public human gold labels, and their prompts.

Each task returns items {"id", "text", "gold"} and has a fixed label set. Data are downloaded once from
Hugging Face parquet conversions pinned by commit (so results are reproducible) into data/.
"""
from __future__ import annotations

import ast
import random
import urllib.request
from pathlib import Path

import pandas as pd

HF = "https://huggingface.co/datasets"
TWEET_EVAL = f"{HF}/cardiffnlp/tweet_eval/resolve/516d99f5a6ce0bea9960fe3079f25a7907f3f544"
SCIFACT = f"{HF}/allenai/scifact/resolve/62f5afb47a6d7f9b228d51eaeffc1d7ed0a87e65"
PUBHEALTH = f"{HF}/bigbio/pubhealth/resolve/8c7e1932b279adc2676e1a06a5b354480d56ca71/pubhealth_source/test/0000.parquet"
DATA = Path(__file__).parent / "data"


def _get(url: str, name: str) -> pd.DataFrame:
    path = DATA / name
    if not path.exists():
        DATA.mkdir(exist_ok=True)
        urllib.request.urlretrieve(url, path)
    return pd.read_parquet(path)


# name: (label names in dataset order, instruction). Instructions paraphrase the original annotation tasks.
TWEET_TASKS = {
    "sentiment": (["negative", "neutral", "positive"],
                  "Classify the overall sentiment the author of the tweet expresses."),
    "emotion": (["anger", "joy", "optimism", "sadness"],
                "Classify the main emotion the author of the tweet expresses."),
    "offensive": (["non-offensive", "offensive"],
                  "Decide whether the tweet contains offensive language: insults, threats, profanity or a targeted "
                  "attack, whether veiled or direct."),
    "irony": (["non-irony", "irony"],
              "Decide whether the tweet is ironic, i.e. it means something different from, often the opposite of, "
              "what it literally says (including sarcasm)."),
    "hate": (["non-hate", "hate"],
             "Decide whether the tweet is hate speech against immigrants or women: it attacks, demeans or incites "
             "violence against people because of these characteristics. Merely offensive or vulgar language that "
             "does not target these groups is non-hate."),
    "stance_abortion": (["none", "against", "favor"],
                        "Decide the tweet author's stance on legalization of abortion: 'favor' (supports legal "
                        "abortion / pro-choice), 'against' (opposes it / pro-life), or 'none' (neither, or cannot be "
                        "inferred)."),
}
SCIFACT_LABELS = ["supports", "contradicts", "not enough info"]
PUBHEALTH_LABELS = ["true", "false", "mixture", "unproven"]
PUBHEALTH_SRC = ["true", "false", "unproven", "mixture"]  # label order in the bigbio loader

TASKS = list(TWEET_TASKS) + ["scifact", "pubhealth"]


def labels(task: str) -> list[str]:
    if task in TWEET_TASKS:
        return TWEET_TASKS[task][0]
    return SCIFACT_LABELS if task == "scifact" else PUBHEALTH_LABELS


def load(task: str, n: int, seed: int = 0) -> list[dict]:
    """Up to n items, as balanced across gold labels as the data allow."""
    if task in TWEET_TASKS:
        df = _get(f"{TWEET_EVAL}/{task}/test/0000.parquet", f"tweet_eval_{task}.parquet")
        names = TWEET_TASKS[task][0]
        items = [{"id": f"{task}-{i}", "text": r.text, "gold": names[int(r.label)]} for i, r in enumerate(df.itertuples())]
    elif task == "scifact":
        claims = _get(f"{SCIFACT}/claims/validation/0000.parquet", "scifact_claims_dev.parquet")
        corpus = _get(f"{SCIFACT}/corpus/train/0000.parquet", "scifact_corpus.parquet")
        abstracts = {str(r.doc_id): (r.title, " ".join(ast.literal_eval(r.abstract) if isinstance(r.abstract, str)
                                                      else list(r.abstract))) for r in corpus.itertuples()}
        items, seen = [], set()
        for r in claims.itertuples():
            lab = {"SUPPORT": "supports", "CONTRADICT": "contradicts"}.get(r.evidence_label or "", "not enough info")
            doc = str(r.evidence_doc_id) if r.evidence_doc_id else (str(r.cited_doc_ids[0]) if len(r.cited_doc_ids) else "")
            key = (r.id, doc)
            if not doc or doc not in abstracts or key in seen:
                continue
            seen.add(key)
            title, abst = abstracts[doc]
            items.append({"id": f"scifact-{r.id}-{doc}", "gold": lab,
                          "text": f"CLAIM: {r.claim}\n\nABSTRACT ({title}): {abst[:2500]}"})
    elif task == "pubhealth":
        df = _get(PUBHEALTH, "pubhealth_test.parquet")
        df = df[df["label"].astype(str).isin(["0", "1", "2", "3"])]
        items = [{"id": f"pubhealth-{r.claim_id}", "gold": PUBHEALTH_SRC[int(r.label)],
                  "text": f"CLAIM: {r.claim}\n\nFACT-CHECK ARTICLE: {' '.join(str(r.main_text).split()[:400])}"}
                 for r in df.itertuples()]
    else:
        raise KeyError(task)
    rng = random.Random(seed)
    by = {}
    for it in items:
        by.setdefault(it["gold"], []).append(it)
    per = max(1, n // len(by))
    out = []
    for lab in sorted(by):
        pool = by[lab]
        rng.shuffle(pool)
        out += pool[:per]
    rest = [it for it in items if it not in out]
    rng.shuffle(rest)
    out += rest[: max(0, n - len(out))]
    rng.shuffle(out)
    return out


def prompt(task: str, text: str) -> tuple[str, str]:
    labs = labels(task)
    opts = ", ".join(f'"{l}"' for l in labs)
    if task in TWEET_TASKS:
        instr = TWEET_TASKS[task][1]
        body = f"TWEET:\n{text}"
    elif task == "scifact":
        instr = ("Judge whether the abstract supports the claim, contradicts it, or does not contain enough "
                 "information to decide. Use only the abstract.")
        body = text
    else:
        instr = ("Based only on the fact-check article, label the claim: 'true' (accurate), 'false' (inaccurate), "
                 "'mixture' (partly true and partly false), or 'unproven' (not enough evidence to decide).")
        body = text
    system = "You are a careful annotator. Answer with one label only."
    user = f"{instr}\nAllowed labels: {opts}.\n\n{body}\n\nReply with exactly one of the allowed labels and nothing else."
    return system, user


def parse(task: str, reply: str) -> str | None:
    """Map a free-text reply to a label (longest match first, so 'non-hate' wins over 'hate')."""
    r = reply.strip().lower().strip(" .\"'*`")
    labs = sorted(labels(task), key=len, reverse=True)
    for l in labs:
        if r == l:
            return l
    for l in labs:
        if l in r.replace("_", "-"):
            return l
    if task == "irony" and r.startswith("non"):
        return "non-irony"
    # misspellings and truncations ("mixure", "mix"): closest label, or a unique label the reply is a prefix of
    import difflib
    close = difflib.get_close_matches(r.split()[0] if r.split() else r, labs, n=1, cutoff=0.75)
    if close:
        return close[0]
    pref = [l for l in labs if len(r) >= 3 and l.startswith(r)]
    return pref[0] if len(pref) == 1 else None
