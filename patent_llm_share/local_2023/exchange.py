"""Run the 2023 models on a separate Windows PC with Ollama.

  python local_2023/exchange.py prompts                   writes local_2023/prompts.jsonl
  (copy prompts.jsonl, run.cmd and run.ps1 to the PC, start run.cmd, bring results.jsonl back)
  python local_2023/exchange.py merge results.jsonl out.jsonl   manifest plus the new drafts

Only drafts are merged: Mistral 7B often shortens a passage when asked to polish it.
"""
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import config as C      # noqa: E402
import generate as G    # noqa: E402
import text as T        # noqa: E402

DATA = HERE.parent / "data"
SOURCES = [json.loads(x) for x in open(DATA / "sources.jsonl")]


def prompts(per_cell=150):
    helper = {(r["source"], r["mode"][5:]): r["output"] for r in G.read(DATA / "manifest.jsonl") if r["mode"].startswith("prep_")}
    for part in (C.DRAFT_MODES, C.POLISH_MODES):
        for m in (m for m, v in C.GENERATORS.items() if v["era"] == "2023"):
            cells = [sorted(SOURCES, key=lambda s: T.rng_int(m, k, s["source"]))[:per_cell] for k in part]
            for row in zip(*cells):
                for k, s in zip(part, row):
                    p = G.PROMPTS[k].format(passage=s["passage"], summary=helper[s["source"], "summary"],
                                            disclosure=helper[s["source"], "disclosure"])
                    yield dict(source=s["source"], model=m, mode=k, prompt=p)


def merge(results):
    text = {(q["source"], q["model"], q["mode"]): q["prompt"] for q in map(json.loads, open(HERE / "prompts.jsonl"))}
    passage = {s["source"]: s["passage"] for s in SOURCES}
    for r in G.read(results):
        if r["mode"] not in C.DRAFT_MODES:
            continue
        yield dict(source=r["source"], model=r["model"], mode=r["mode"], era="2023", output=r["output"], finish=r["finish"],
                   served=r["served"], provider="local ollama " + r["ollama"], rounds=r["rounds"],
                   usage=dict(prompt_tokens=r["tokens_in"], completion_tokens=r["tokens_out"]),
                   prompt=text[r["source"], r["model"], r["mode"]],
                   prompt_sha=hashlib.sha256(G.PROMPTS[r["mode"]].encode()).hexdigest()[:12],
                   settings=dict(temperature=0.7, num_ctx=4096, max_tokens=1800, quantization="Q4_K_M"), usd=0,
                   overlap8=G.overlap(passage[r["source"]], r["output"]), time=r["time"])


if __name__ == "__main__":
    if sys.argv[1] == "prompts":
        with open(HERE / "prompts.jsonl", "w", encoding="ascii", newline="\n") as f:
            f.writelines(json.dumps(x) + "\n" for x in prompts())
    else:
        old = open(DATA / "manifest.jsonl").read()
        with open(sys.argv[3], "w") as f:
            f.write(old)
            f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in merge(sys.argv[2]))
