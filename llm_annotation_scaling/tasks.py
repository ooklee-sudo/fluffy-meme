"""Annotation tasks with public human gold labels, prompt variants, and human-baseline tasks.

Main tasks (`TASKS`) return items {"id", "text", "gold"}. Human-baseline tasks (`HH_TASKS`) also carry
"annotators": every annotator's own label, so that one human can be scored against the others.
Data are downloaded once from Hugging Face parquet files pinned by commit into data/.

Prompt variants (`VARIANTS`):
  definition  task definition paraphrasing the original annotation guideline (the main condition)
  minimal     label list only, no definition
  paraphrase  reworded definition and labels listed in reverse order
  fewshot     definition plus one labelled example per label, taken from the training split
"""
from __future__ import annotations

import ast
import random
import threading
import urllib.request
from collections import Counter
from pathlib import Path

import pandas as pd

HF = "https://huggingface.co/datasets"
TWEET_EVAL = f"{HF}/cardiffnlp/tweet_eval/resolve/516d99f5a6ce0bea9960fe3079f25a7907f3f544"
SCIFACT = f"{HF}/allenai/scifact/resolve/62f5afb47a6d7f9b228d51eaeffc1d7ed0a87e65"
PUBHEALTH_BASE = f"{HF}/bigbio/pubhealth/resolve/8c7e1932b279adc2676e1a06a5b354480d56ca71/pubhealth_source"
PUBHEALTH = f"{PUBHEALTH_BASE}/test/0000.parquet"
MHS = f"{HF}/ucberkeley-dlab/measuring-hate-speech/resolve/a7b458d56b461fda00c940a7222d9909e0b08a27/default/train/0000.parquet"
GOEMO = f"{HF}/google-research-datasets/go_emotions/resolve/8bc92813f1fe1e029bbef32f58c507350111f851/raw/train/0000.parquet"
EPIC = f"{HF}/Multilingual-Perspectivist-NLU/EPIC/resolve/e7acef204af77842ff29712745205be120a578ef/default/train/0000.parquet"
# Customer complaints on Twitter (Preotiuc-Pietro, Gaman and Aletras 2019, ACL); file md5 861c07a4d71f4f48e77c23c475e6b59d
COMPLAINTS = "https://raw.githubusercontent.com/danielpreotiuc/complaints-social-media/master/complaints-data.csv"
COMPLAINTS_MD5 = "861c07a4d71f4f48e77c23c475e6b59d"
# Constraint@AAAI2021 COVID-19 fake news (Patwa et al. 2021), test split
COVID = f"{HF}/nanyy1025/covid_fake_news/resolve/079d310163b36c9a72fe327d905cf21a21b8d5a6/test.csv"
DATA = Path(__file__).parent / "data"
VARIANTS = ["definition", "minimal", "paraphrase", "fewshot", "boundary"]  # boundary: hate population only


_dl_lock = threading.Lock()


def _get(url: str, name: str) -> pd.DataFrame:
    path = DATA / name
    with _dl_lock:  # parallel callers must not download the same file at once
        if not path.exists():
            DATA.mkdir(exist_ok=True)
            tmp = path.with_suffix(".part")
            urllib.request.urlretrieve(url, tmp)
            tmp.rename(path)
    return pd.read_parquet(path)


# name: (label names in dataset order, definition, paraphrased definition)
TWEET_TASKS = {
    "sentiment": (["negative", "neutral", "positive"],
                  "Classify the overall sentiment the author of the tweet expresses.",
                  "Is the writer's attitude in this tweet negative, neutral or positive overall?"),
    "emotion": (["anger", "joy", "optimism", "sadness"],
                "Classify the main emotion the author of the tweet expresses.",
                "Which single feeling does the person who wrote this tweet mostly convey?"),
    "offensive": (["non-offensive", "offensive"],
                  "Decide whether the tweet contains offensive language: insults, threats, profanity or a targeted "
                  "attack, whether veiled or direct.",
                  "Does this tweet use language that is insulting, threatening, profane or attacking towards someone, "
                  "openly or in a hidden way?"),
    "irony": (["non-irony", "irony"],
              "Decide whether the tweet is ironic, i.e. it means something different from, often the opposite of, "
              "what it literally says (including sarcasm).",
              "Is the writer saying something other than what the words literally mean, for example being "
              "sarcastic or meaning the opposite?"),
    "hate": (["non-hate", "hate"],
             "Decide whether the tweet is hate speech against immigrants or women: it attacks, demeans or incites "
             "violence against people because of these characteristics. Merely offensive or vulgar language that "
             "does not target these groups is non-hate.",
             "Does this tweet attack, belittle or call for violence against immigrants or women as a group or because "
             "they belong to that group? Rude language aimed at other things does not count."),
    "stance_abortion": (["none", "against", "favor"],
                        "Decide the tweet author's stance on legalization of abortion: 'favor' (supports legal "
                        "abortion / pro-choice), 'against' (opposes it / pro-life), or 'none' (neither, or cannot be "
                        "inferred).",
                        "What position does the writer take on whether abortion should be legal? 'favor' means "
                        "pro-choice, 'against' means pro-life, 'none' means no position can be read from the tweet."),
    # Added in the second wave: the other SemEval-2016 stance targets in TweetEval.
    "stance_atheism": (["none", "against", "favor"],
                       "Decide the tweet author's stance toward atheism: 'favor' (supports atheism or rejects "
                       "religious belief), 'against' (opposes atheism, for example by expressing religious faith), or "
                       "'none' (neither, or cannot be inferred).",
                       "What position does the writer take on atheism? 'favor' means pro-atheism or anti-religion, "
                       "'against' means religious or opposed to atheism, 'none' means no position can be read."),
    "stance_climate": (["none", "against", "favor"],
                       "Decide the tweet author's stance toward the claim that climate change is a real concern: "
                       "'favor' (agrees it is a real concern), 'against' (denies or dismisses it), or 'none' "
                       "(neither, or cannot be inferred).",
                       "Does the writer treat climate change as a real problem ('favor'), deny or downplay it "
                       "('against'), or take no readable position ('none')?"),
    "stance_feminist": (["none", "against", "favor"],
                        "Decide the tweet author's stance toward the feminist movement: 'favor' (supports it), "
                        "'against' (opposes or mocks it), or 'none' (neither, or cannot be inferred).",
                        "What position does the writer take on feminism as a movement? 'favor' means supportive, "
                        "'against' means opposed or mocking, 'none' means no position can be read."),
    "stance_hillary": (["none", "against", "favor"],
                       "Decide the tweet author's stance toward Hillary Clinton: 'favor' (supports her), 'against' "
                       "(opposes or criticizes her), or 'none' (neither, or cannot be inferred).",
                       "What position does the writer take on Hillary Clinton? 'favor' means supportive, 'against' "
                       "means opposed or critical, 'none' means no position can be read."),
}
WAVE2 = ["stance_atheism", "stance_climate", "stance_feminist", "stance_hillary"]
SCIFACT_LABELS = ["supports", "contradicts", "not enough info"]
PUBHEALTH_LABELS = ["true", "false", "mixture", "unproven"]
PUBHEALTH_SRC = ["true", "false", "unproven", "mixture"]  # label order in the bigbio loader
DOC_DEFS = {
    "scifact": ("Judge whether the abstract supports the claim, contradicts it, or does not contain enough "
                "information to decide. Use only the abstract.",
                "Using only what the abstract reports, does it back the claim up, go against it, or say too little "
                "to tell?"),
    "pubhealth": ("Based only on the fact-check article, label the claim: 'true' (accurate), 'false' (inaccurate), "
                  "'mixture' (partly true and partly false), or 'unproven' (not enough evidence to decide).",
                  "According to the fact-check article alone, is the claim accurate ('true'), wrong ('false'), "
                  "partly right and partly wrong ('mixture'), or impossible to settle with the evidence ('unproven')?"),
}
TASKS = list(TWEET_TASKS) + ["scifact", "pubhealth"]

# Human-baseline tasks: annotator-level labels from three public datasets.
HH_TASKS = {
    "hh_hate": (["non-hate", "hate"],
                "Decide whether the comment is hate speech: it attacks, demeans, dehumanizes or incites violence "
                "against people because of a protected characteristic such as race, ethnicity, religion, national "
                "origin, gender, sexual orientation or disability. Offensive language that does not target a group "
                "for such a characteristic is non-hate."),
    "hh_emotion": (["anger", "joy", "optimism", "sadness", "other"],
                   "Classify the main emotion the author of the comment expresses. Use 'other' if the main emotion is "
                   "none of anger, joy, optimism or sadness, or if no emotion is expressed."),
    "hh_irony": (["non-irony", "irony"],
                 "Decide whether the reply is ironic, i.e. it means something different from, often the opposite "
                 "of, what it literally says (including sarcasm). The post it replies to is given as context."),
}
GOEMO_TARGET = ["anger", "joy", "optimism", "sadness"]
# Constructs used only in the downstream analyses (added after review): name -> (labels, definition)
EXTRA_TASKS = {
    "complaint": (["not complaint", "complaint"],
                  "Decide whether the tweet is a complaint: the author describes a situation that breaches their "
                  "expectations about a product, service or company, such as a problem, failure, delay or "
                  "dissatisfaction. Questions, requests for information, praise and neutral statements that do not "
                  "express such a breach are not complaints."),
    "covid_misinfo": (["accurate", "misinformation"],
                      "Decide whether the social media post about COVID-19 spreads misinformation: it states or "
                      "implies a claim that is false or misleading according to the scientific and official evidence "
                      "available at the time (2020). Posts that report verified facts, official statistics or public "
                      "health guidance are accurate."),
}
# Population samples for downstream-inference analyses: random (not balanced) items, coded like their base task.
# mhs_pop: random Measuring Hate Speech comments; sent_pop: random TweetEval sentiment test tweets;
# stance_pop: random tweets pooled over the five stance test sets (each item keeps its own target in "base").
POP_TASKS = {"mhs_pop": "hh_hate", "sent_pop": "sentiment", "stance_pop": "stance",
             "complaint_pop": "complaint", "covid_pop": "covid_misinfo"}
STANCE_TASKS = ["stance_abortion", "stance_atheism", "stance_climate", "stance_feminist", "stance_hillary"]
# Boundary prompt (hate only): the Measuring Hate Speech definition with its exclusions spelled out, written from the
# corpus codebook before looking at any model reply on the population sample.
HATE_BOUNDARY = ("Decide whether the comment is hate speech. Hate speech requires BOTH (1) a target that is a group, or "
                 "a person as a member of a group, defined by a protected characteristic such as race, ethnicity, "
                 "religion, national origin, gender, sexual orientation or disability, AND (2) an attack on that "
                 "target because of the characteristic: dehumanizing, demeaning, threatening or inciting violence or "
                 "discrimination. Label as non-hate: profanity or insults aimed at an individual for reasons other "
                 "than group membership; rudeness, anger or vulgarity without such a target; criticism of ideas, "
                 "political positions, governments or religions as belief systems; and comments that quote, report "
                 "or condemn hate speech. When in doubt whether both conditions hold, choose non-hate.")


def labels(task: str) -> list[str]:
    if task in TWEET_TASKS:
        return TWEET_TASKS[task][0]
    if task in HH_TASKS:
        return HH_TASKS[task][0]
    if task in EXTRA_TASKS:
        return EXTRA_TASKS[task][0]
    if task in POP_TASKS:
        return labels(POP_TASKS[task]) if POP_TASKS[task] != "stance" else TWEET_TASKS["stance_abortion"][0]
    return SCIFACT_LABELS if task == "scifact" else PUBHEALTH_LABELS


def _balanced(items: list[dict], n: int, seed: int) -> list[dict]:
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
    chosen = {id(x) for x in out}
    rest = [it for it in items if id(it) not in chosen]
    rng.shuffle(rest)
    out += rest[: max(0, n - len(out))]
    rng.shuffle(out)
    return out


def _tweet_items(task: str, split: str) -> list[dict]:
    df = _get(f"{TWEET_EVAL}/{task}/{split}/0000.parquet", f"tweet_eval_{task}{'' if split == 'test' else '_' + split}.parquet")
    names = TWEET_TASKS[task][0]
    return [{"id": f"{task}-{i}", "text": r.text, "gold": names[int(r.label)]} for i, r in enumerate(df.itertuples())]


def _scifact_items(split: str) -> list[dict]:
    claims = _get(f"{SCIFACT}/claims/{split}/0000.parquet",
                  "scifact_claims_dev.parquet" if split == "validation" else f"scifact_claims_{split}.parquet")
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
    return items


def _pubhealth_items(split: str, words: int = 400) -> list[dict]:
    df = _get(f"{PUBHEALTH_BASE}/{split}/0000.parquet", "pubhealth_test.parquet" if split == "test" else f"pubhealth_{split}.parquet")
    df = df[df["label"].astype(str).isin(["0", "1", "2", "3"])]
    return [{"id": f"pubhealth-{r.claim_id}", "gold": PUBHEALTH_SRC[int(r.label)],
             "text": f"CLAIM: {r.claim}\n\nFACT-CHECK ARTICLE: {' '.join(str(r.main_text).split()[:words])}"}
            for r in df.itertuples()]


def _extra_items(task: str) -> list[dict]:
    if task == "complaint":
        path = DATA / "complaints.csv"
        with _dl_lock:
            if not path.exists():
                DATA.mkdir(exist_ok=True)
                urllib.request.urlretrieve(COMPLAINTS, path)
        import hashlib
        if hashlib.md5(path.read_bytes()).hexdigest() != COMPLAINTS_MD5:
            raise RuntimeError("complaints-data.csv differs from the version used in the paper")
        df = pd.read_csv(path, header=None, names=["tweet_id", "text", "label", "domain"], dtype={"tweet_id": str})
        return [{"id": f"complaint-{r.tweet_id}", "text": r.text, "domain": r.domain,
                 "gold": "complaint" if int(r.label) == 1 else "not complaint"} for r in df.itertuples()]
    path = DATA / "covid_test.csv"
    with _dl_lock:
        if not path.exists():
            DATA.mkdir(exist_ok=True)
            urllib.request.urlretrieve(COVID, path)
    df = pd.read_csv(path)
    return [{"id": f"covid-{r.id}", "text": r.tweet, "gold": "misinformation" if r.label == "fake" else "accurate"}
            for r in df.itertuples()]


def _majority(labels_: list[str]) -> str | None:
    c = Counter(labels_).most_common()
    return c[0][0] if len(c) == 1 or c[0][1] > c[1][1] else None


def _hh_items(task: str) -> list[dict]:
    items = []
    if task == "hh_hate":
        df = _get(MHS, "mhs.parquet")
        df = df[df["hatespeech"].isin([0.0, 2.0])]
        for cid, g in df.groupby("comment_id"):
            anns = ["hate" if v == 2.0 else "non-hate" for v in g["hatespeech"]][:10]
            if len(anns) >= 4:
                items.append({"id": f"mhs-{cid}", "text": g["text"].iloc[0], "annotators": anns})
    elif task == "hh_emotion":
        df = _get(GOEMO, "goemo_raw.parquet")
        df = df[~df["example_very_unclear"]]
        for cid, g in df.groupby("id"):
            if len(g) < 3:
                continue
            anns = []
            for r in g[GOEMO_TARGET].itertuples(index=False):
                marked = [e for e, v in zip(GOEMO_TARGET, r) if v == 1]
                anns.append(marked[0] if len(marked) == 1 else "other")
            items.append({"id": f"goemo-{cid}", "text": g["text"].iloc[0], "annotators": anns})
    elif task == "hh_irony":
        df = _get(EPIC, "epic.parquet")
        df = df[df["Language_instance"] == "en"]
        for cid, g in df.groupby("id_original"):
            anns = ["irony" if v == "iro" else "non-irony" for v in g["label"]]
            if len(anns) >= 4:
                items.append({"id": f"epic-{cid}", "annotators": anns,
                              "text": f"POST: {g['parent_text'].iloc[0]}\n\nREPLY: {g['text'].iloc[0]}"})
    for it in items:
        it["gold"] = _majority(it["annotators"])
    return [it for it in items if it["gold"] is not None]


def load(task: str, n: int, seed: int = 0) -> list[dict]:
    """Up to n test items, as balanced across (majority) gold labels as the data allow."""
    if task in TWEET_TASKS:
        items = _tweet_items(task, "test")
    elif task == "scifact":
        items = _scifact_items("validation")
    elif task == "pubhealth":
        items = _pubhealth_items("test")
    elif task in HH_TASKS:
        items = _hh_items(task)
    elif task in POP_TASKS:  # random sample at natural prevalence, ids prefixed so caches stay separate
        base = POP_TASKS[task]
        if base in EXTRA_TASKS:
            pool = [dict(it, base=base) for it in _extra_items(base)]
        elif base == "stance":
            pool = [dict(it, base=t) for t in STANCE_TASKS for it in _tweet_items(t, "test")]
        elif base in TWEET_TASKS:
            pool = [dict(it, base=base) for it in _tweet_items(base, "test")]
        else:
            pool = [dict(it, base=base) for it in _hh_items(base)]
        rng = random.Random(seed + 1)
        rng.shuffle(pool)
        return [dict(it, id=f"{task}-{it['id']}") for it in pool[:n]]
    else:
        raise KeyError(task)
    return _balanced(items, n, seed)


_FEWSHOT: dict[str, list[dict]] = {}


def fewshot_examples(task: str, seed: int = 0) -> list[dict]:
    """One example per label from the training split (never from the evaluation items)."""
    if task not in _FEWSHOT:
        if task in TWEET_TASKS:
            pool = _tweet_items(task, "train")
        elif task == "scifact":
            pool = _scifact_items("train")
            for it in pool:  # keep examples short
                it["text"] = it["text"][:900] + " ..."
        elif task == "pubhealth":
            pool = _pubhealth_items("validation", words=120)
        else:
            raise KeyError(f"no few-shot examples for {task}")
        rng = random.Random(seed)
        ex = []
        for lab in labels(task):
            cand = [p for p in pool if p["gold"] == lab and len(p["text"].split()) > 3]
            ex.append(rng.choice(cand))
        rng.shuffle(ex)
        _FEWSHOT[task] = ex
    return _FEWSHOT[task]


def prompt(task: str, text: str, variant: str = "definition") -> tuple[str, str]:
    task = POP_TASKS.get(task, task)
    labs = labels(task)
    if variant == "paraphrase":
        labs = labs[::-1]
    opts = ", ".join(f'"{l}"' for l in labs)
    kind = "TWEET" if task in TWEET_TASKS or task == "complaint" else (
        "COMMENT" if task in ("hh_hate", "hh_emotion") else ("POST" if task == "covid_misinfo" else None))
    if task in EXTRA_TASKS:
        definition = paraphrase = EXTRA_TASKS[task][1]
    elif task in TWEET_TASKS:
        definition, paraphrase = TWEET_TASKS[task][1], TWEET_TASKS[task][2]
    elif task in DOC_DEFS:
        definition, paraphrase = DOC_DEFS[task]
    else:
        definition = paraphrase = HH_TASKS[task][1]
    if variant == "minimal":
        instr = f"Label this {'text' if kind is None else kind.lower()}."
    elif variant == "paraphrase":
        instr = paraphrase
    elif variant == "boundary":
        instr = HATE_BOUNDARY
    else:
        instr = definition
    body = f"{kind}:\n{text}" if kind else text
    shots = ""
    if variant == "fewshot":
        lines = []
        for ex in fewshot_examples(task):
            exb = f"{kind}:\n{ex['text']}" if kind else ex["text"]
            lines.append(f"{exb}\nLABEL: {ex['gold']}")
        shots = "Examples:\n\n" + "\n\n".join(lines) + "\n\nNow label this one.\n\n"
    system = "You are a careful annotator. Answer with one label only."
    user = (f"{instr}\nAllowed labels: {opts}.\n\n{shots}{body}\n\n"
            "Reply with exactly one of the allowed labels and nothing else.")
    return system, user


def parse(task: str, reply: str) -> str | None:
    """Map a free-text reply to a label (longest match first, so 'non-hate' wins over 'hate')."""
    task = POP_TASKS.get(task, task)
    r = reply.strip().lower().strip(" .\"'*`")
    if r.startswith("label:"):
        r = r[6:].strip()
    labs = sorted(labels(task), key=len, reverse=True)
    for l in labs:
        if r == l:
            return l
    for l in labs:
        if l in r.replace("_", "-"):
            return l
    if task in ("irony", "hh_irony") and r.startswith("non"):
        return "non-irony"
    # misspellings and truncations ("mixure", "mix"): closest label, or a unique label the reply is a prefix of
    import difflib
    close = difflib.get_close_matches(r.split()[0] if r.split() else r, labs, n=1, cutoff=0.75)
    if close:
        return close[0]
    pref = [l for l in labs if len(r) >= 3 and l.startswith(r)]
    return pref[0] if len(pref) == 1 else None
