"""Build the machine reference corpus and its manifest.

  python generate.py select                 choose source passages from pre-ChatGPT originals
  python generate.py run --dry-run          print the number of calls and the estimated cost
  python generate.py run --max-usd 50       generate; safe to stop and restart

Each source gets a summary and an invention disclosure once, written by one fixed helper model.
All generators see the same inputs. Every call is stored in the manifest with prompt, model id
returned by the server, settings, time and cost.
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import hashlib
import json
import os
import pathlib
import threading
import time

import pandas as pd
import requests

import config as C
import text as T

# Human passages start at a random point of the description, so drafted ones must not all be openings.
# Otherwise the detector learns "The present invention relates to", not how LLMs write.
_MIDDLE = ("The part comes from the middle of the description: start directly with technical content, without a title, "
           "headings, introduction, field or background statement, and end without a concluding summary. "
           "Write continuous prose of at least 1500 words. Return only the text.")
PROMPTS = {
    "summary": "Summarize the following passage of a patent specification in about 120 words. "
               "Name the components and how they work together. Return only the summary.\n\n{passage}",
    "disclosure":
        "You are an engineer filling in your company's invention disclosure form. From the passage below, "
        "recover the technical facts an inventor would know and write them as terse notes under these headings: "
        "Title; Problem; Components (with reference numerals if given); How it works; Variants; Advantages. "
        "Write fragments, not full sentences, 250 to 350 words. Use plain engineering language, no patent phrasing, "
        "and do not copy any run of more than five words from the passage.\n\n{passage}",
    "expansion": "Write part of the detailed description of a U.S. patent application, based on this summary. "
                 + _MIDDLE + "\n\n{summary}",
    "drafting": "You are a patent attorney. From the invention disclosure below, draft part of the detailed "
                "description of a U.S. patent application. " + _MIDDLE + "\n\n{disclosure}",
    "polish_light": "Correct grammar, spelling and punctuation in this patent specification passage. Change nothing "
                    "else. Return only the corrected passage.\n\n{passage}",
    "polish_medium": "Edit this patent specification passage sentence by sentence for clarity and readability. Keep "
                     "every sentence's content, the order and the full length; do not summarize or omit anything. "
                     "Return only the edited passage.\n\n{passage}",
    "polish_heavy": "Rewrite every sentence of this patent specification passage in polished, professional patent "
                    "language. Keep all technical content and at least the original length; do not summarize or omit "
                    "anything. Return only the rewritten passage.\n\n{passage}",
}
MODES = C.DRAFT_MODES + C.POLISH_MODES
SETTINGS = {"temperature": 0.7, "max_tokens": 6000}     # room for models that reason before answering


def select(a):
    d = pd.read_pickle(a.apps)
    d = d[(d["pub"] < C.CHATGPT) & d.type.isin(C.ORIGINAL)]
    d = d.loc[d.id.map(lambda i: T.rng_int("source", i)).sort_values().index[:a.n]]
    d[["id", "pub", "loc", "cpc", "size", "a"]].rename(columns={"id": "source", "a": "passage"}).to_json(
        a.sources, orient="records", lines=True)
    print(len(d), "sources")


def read(path):
    p = pathlib.Path(path)
    if not p.exists():
        return []
    out = []
    for l in p.read_text().splitlines():
        try:
            out.append(json.loads(l))
        except json.JSONDecodeError:        # line cut short by an interrupted run
            pass
    return out


def overlap(src, out, n=8):
    """Share of the output's n-grams that also occur in the source."""
    a, b = T.words(src), T.words(out)
    g = {tuple(a[i:i + n]) for i in range(len(a) - n + 1)}
    h = [tuple(b[i:i + n]) for i in range(len(b) - n + 1)]
    return sum(x in g for x in h) / len(h) if h else 0.0


def call(model, prompt):
    base = C.GENERATORS.get(model, {}).get("base_url", C.OPENROUTER)
    # On a machine without a key-injecting proxy, set OPENROUTER_API_KEY.
    head = {"Authorization": "Bearer " + os.environ.get("OPENROUTER_API_KEY", "none")} if base == C.OPENROUTER else {}
    body = {"model": model, "messages": [{"role": "user", "content": prompt}], **SETTINGS,
            **C.GENERATORS.get(model, {}).get("extra", {})}
    for k in range(6):
        try:
            r = requests.post(base + "/chat/completions", json=body, headers=head, timeout=300)
        except (requests.ConnectionError, requests.Timeout, requests.exceptions.ChunkedEncodingError):
            time.sleep(2 ** k)
            continue
        if r.status_code == 429 or r.status_code >= 500:
            time.sleep(2 ** k)
            continue
        r.raise_for_status()
        j = r.json()
        if "choices" not in j:              # some upstream errors arrive with status 200
            time.sleep(2 ** k)
            continue
        c = j["choices"][0]
        if c.get("finish_reason") == "error":
            time.sleep(2 ** k)
            continue
        return dict(output=c["message"].get("content") or "", finish=c.get("finish_reason"),
                    served=j.get("model"), provider=j.get("provider"), usage=j.get("usage") or {})
    raise RuntimeError(f"{model}: no answer after 6 attempts")


def prices():
    r = requests.get(C.OPENROUTER + "/models", timeout=60)
    r.raise_for_status()
    return {m["id"]: (float(m["pricing"]["prompt"]), float(m["pricing"]["completion"])) for m in r.json()["data"]}


def run(a):
    src = [json.loads(l) for l in open(a.sources)]
    models = a.models or list(C.GENERATORS)
    unknown = [m for m in models if m not in C.GENERATORS]
    if unknown:
        raise SystemExit(f"not in config.GENERATORS: {unknown}")
    done = {(r["source"], r["model"], r["mode"]): r for r in read(a.manifest) if r["finish"] != "error"}
    price = prices()
    missing = [m for m in models + [C.HELPER] if m not in price and "base_url" not in C.GENERATORS.get(m, {})]
    if missing:
        raise SystemExit(f"no longer on OpenRouter: {missing}")

    # Every generator-mode cell gets its own random subset of the sources.
    main_jobs = [(s, m, mode) for m in models for mode in MODES
                 for s in sorted(src, key=lambda s: T.rng_int(m, mode, s["source"]))[:a.per_cell]]
    used = {s["source"]: s for s, _, _ in main_jobs}
    prep = [(s, C.HELPER, "prep_" + k) for s in used.values() for k in ("summary", "disclosure")]
    todo = [[j for j in jobs if (j[0]["source"], j[1], j[2]) not in done] for jobs in (prep, main_jobs)]

    def estimate(m, mode):
        i, o = price.get(m, (0, 0))
        return i * {"expansion": 250, "drafting": 550}.get(mode, 1650) + o * (450 if mode.startswith("prep") else 1600)
    cost = pd.Series([estimate(m, k) for js in todo for _, m, k in js], dtype=float)
    by = cost.groupby([m for js in todo for _, m, _ in js]).agg(["size", "sum"]) if len(cost) else ""
    print(by, f"\ncalls: {len(cost)}  estimated cost: ${cost.sum():.2f} (reasoning tokens would add to this)")
    if a.dry_run:
        return

    lock, spent = threading.Lock(), [0.0]
    out = open(a.manifest, "a")
    helper = {(k[0], k[2][5:]): r["output"] for k, r in done.items() if k[2].startswith("prep_")}

    def job(j):
        s, m, mode = j
        if spent[0] >= a.max_usd:
            return
        name = mode.removeprefix("prep_")
        fill = {"passage": s["passage"], **{k: helper.get((s["source"], k), "") for k in ("summary", "disclosure")}}
        need = {"expansion": "summary", "drafting": "disclosure"}.get(name)
        if need and not fill[need]:
            return
        prompt = PROMPTS[name].format(**fill)
        r = call(m, prompt)
        u, p = r["usage"], price.get(m, (0, 0))
        usd = u.get("cost") or u.get("prompt_tokens", 0) * p[0] + u.get("completion_tokens", 0) * p[1]
        row = dict(source=s["source"], model=m, mode=mode, era=C.GENERATORS.get(m, {}).get("era"), **r,
                   prompt=prompt, prompt_sha=hashlib.sha256(PROMPTS[name].encode()).hexdigest()[:12],
                   settings={**SETTINGS, **C.GENERATORS.get(m, {}).get("extra", {})}, usd=usd, overlap8=overlap(s["passage"], r["output"]),
                   time=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"))
        with lock:
            spent[0] += usd
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
            out.flush()
            if mode.startswith("prep_") and r["finish"] == "stop":
                helper[(s["source"], name)] = r["output"]

    failed = 0
    for jobs in todo:           # helper texts first, then the generators
        with cf.ThreadPoolExecutor(a.jobs) as ex:
            for f in cf.as_completed([ex.submit(job, j) for j in jobs]):
                if f.exception():
                    failed += 1
                    print("failed:", f.exception(), flush=True)
    out.close()
    print(f"spent ${spent[0]:.2f}, failed {failed}" + (", stopped at the cost limit" if spent[0] >= a.max_usd else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sources", default="data/sources.jsonl")
    sub = ap.add_subparsers(required=True)
    p = sub.add_parser("select")
    p.add_argument("--apps", default="data/apps.pkl")
    p.add_argument("-n", type=int, default=1000)
    p.set_defaults(f=select)
    p = sub.add_parser("run")
    p.add_argument("--manifest", default="data/manifest.jsonl")
    p.add_argument("--models", nargs="*")
    p.add_argument("--per-cell", type=int, default=150, help="sources per generator and prompt")
    p.add_argument("--max-usd", type=float, default=0, help="stop starting new calls at this cost")
    p.add_argument("--jobs", type=int, default=16)
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(f=run)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
