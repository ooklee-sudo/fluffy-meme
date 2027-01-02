"""Parallel multilingual multiple-choice items from Global-MMLU."""
import pandas as pd
from huggingface_hub import hf_hub_download

REPO = "CohereLabs/Global-MMLU"
REVISION = "0e619dbeb34206cd48705a1a0ea7fb21cae09993"
OPTIONS = ["A", "B", "C", "D"]
LABELS = {"en": ("Question", "Answer"), "ko": ("질문", "정답"), "ja": ("質問", "正解"),
          "ar": ("السؤال", "الإجابة"), "sw": ("Swali", "Jibu")}


def _load(lang, split):
    path = hf_hub_download(REPO, f"{lang}/{split}-00000-of-00001.parquet",
                           repo_type="dataset", revision=REVISION)
    return pd.read_parquet(path)


def sample_parallel(tables, n, seed, exclude=()):
    """Pick the same n questions in every language (n=None: all of them).

    Questions whose answer key differs between languages are excluded: the two
    versions are then not the same item.
    """
    tables = {lang: t.set_index("sample_id") for lang, t in tables.items()}
    langs = list(tables)
    ids = tables[langs[0]].index
    for lang in langs[1:]:
        ids = ids.intersection(tables[lang].index)
    keys = pd.DataFrame({lang: tables[lang].loc[ids, "answer"] for lang in langs})
    ids = sorted(set(keys.index[keys.nunique(axis=1) == 1]) - set(exclude))
    n = len(ids) if n is None else n
    if n > len(ids):
        raise ValueError(f"asked for {n} questions, only {len(ids)} usable")
    chosen = pd.Series(ids).sample(n=n, random_state=seed).tolist()
    return {lang: tables[lang].loc[chosen].reset_index() for lang in langs}


def format_item(row, lang, with_answer):
    q, a = LABELS[lang]
    lines = [f"{q}: {row['question'].strip()}"]
    lines += [f"{o}. {str(row['option_' + o.lower()]).strip()}" for o in OPTIONS]
    lines.append(f"{a}: {row['answer']}" if with_answer else f"{a}:")
    return "\n".join(lines)


PILOT = dict(n=1000, seed=0)  # the questions already looked at in the pilot


def load_items(n, seed, shots, langs=("en", "ko"), exclude_pilot=False):
    """Return {lang: DataFrame[sample_id, subject, answer, prompt]}."""
    tables = {lang: _load(lang, "test") for lang in langs}
    seen = ()
    if exclude_pilot:  # the pilot was drawn from the questions usable in en and ko
        seen = sample_parallel({lang: _load(lang, "test") for lang in ("en", "ko")}, **PILOT)["en"]["sample_id"]
    tests = sample_parallel(tables, n, seed, seen)
    out = {}
    for lang, test in tests.items():
        dev = {s: g.sort_values("sample_id").head(shots)
               for s, g in _load(lang, "dev").groupby("subject")}
        prompts = []
        for _, row in test.iterrows():
            parts = [format_item(r, lang, True) for _, r in dev[row["subject"]].iterrows()]
            prompts.append("\n\n".join(parts + [format_item(row, lang, False)]))
        out[lang] = test[["sample_id", "subject", "answer"]].assign(prompt=prompts)
    return out
