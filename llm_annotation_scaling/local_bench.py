"""Benchmark a model served locally (e.g. Ollama on an 8 GB GPU): latency, throughput and quality.

Runs the first --n items of each main task one at a time (no parallel requests, so the latency is that of
a single local user), with the main "definition" prompt. Reports per task: macro-F1 against the human
label, agreement with the same model run through the API (if present in results/replies.jsonl), and the
median and 90th-percentile latency; overall items per hour.

    ollama pull gemma3:12b
    python local_bench.py --model gemma3:12b --api-name gemma3-12b --n 50
    python local_bench.py --model llama3.1:8b --api-name llama-8b --n 50

Uses http://localhost:11434/v1 unless LLM_BASE_URL is set. Results: results/local_<model>.jsonl
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
from openai import OpenAI

import tasks as T
from analyze import macro_f1

RES = Path(__file__).parent / "results"


def main():
    sys.stdout.reconfigure(errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True, help="local model name, e.g. gemma3:12b")
    ap.add_argument("--api-name", default="", help="name of the same model in run.py's MODELS, for agreement")
    ap.add_argument("--n", type=int, default=50)
    ap.add_argument("--tasks", nargs="+", default=T.TASKS, choices=T.TASKS)
    a = ap.parse_args()
    cl = OpenAI(base_url=os.environ.get("LLM_BASE_URL", "http://localhost:11434/v1"),
                api_key=os.environ.get("LLM_API_KEY", "local"), timeout=600)
    out = RES / f"local_{a.model.replace(':', '_').replace('/', '_')}.jsonl"
    done = {}
    if out.exists():
        for l in out.read_text(encoding="utf-8").splitlines():
            r = json.loads(l)
            done[(r["task"], r["id"])] = r
    api = {}
    if a.api_name and (RES / "replies.jsonl").exists():
        for l in (RES / "replies.jsonl").read_text(encoding="utf-8").splitlines():
            r = json.loads(l)
            if r["model"] == a.api_name and r.get("variant", "definition") == "definition":
                api[(r["task"], r["id"])] = r["label"]

    # warm-up: the first request loads the model into memory and is not timed
    try:
        cl.chat.completions.create(model=a.model, messages=[{"role": "user", "content": "Say OK."}], max_tokens=3)
    except Exception as e:  # noqa: BLE001 - explain the usual causes instead of a traceback
        msg = str(e)
        if "not found" in msg.lower():
            sys.exit(f"Model '{a.model}' is not available on the local server. Download it first:\n"
                     f"    ollama pull {a.model}")
        sys.exit(f"Could not reach the local model server ({e}). Is Ollama running?")
    rows = []
    t_start = time.time()
    for task in a.tasks:
        for it in T.load(task, 200)[: a.n]:
            key = (task, it["id"])
            if key not in done:
                system, user = T.prompt(task, it["text"])
                t0 = time.time()
                try:
                    r = cl.chat.completions.create(model=a.model, temperature=0, max_tokens=24, seed=0,
                                                   messages=[{"role": "system", "content": system},
                                                             {"role": "user", "content": user}])
                    reply = (r.choices[0].message.content or "").strip()
                except Exception as e:  # noqa: BLE001
                    reply = f"ERROR: {e}"
                rec = {"task": task, "id": it["id"], "gold": it["gold"], "reply": reply,
                       "label": T.parse(task, reply), "seconds": round(time.time() - t0, 3)}
                with out.open("a", encoding="utf-8") as f:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                done[key] = rec
            rows.append(done[key])
        print(f"  {task}: {sum(1 for r in rows if r['task'] == task)} items", flush=True)

    print(f"\n{a.model}: {len(rows)} items, wall time this run {time.time() - t_start:.0f}s\n")
    print(f"{'task':<16}{'F1':>6}{'agree API':>11}{'median s':>10}{'p90 s':>8}{'invalid':>9}")
    secs_all = []
    for task in a.tasks:
        rs = [r for r in rows if r["task"] == task]
        if not rs:
            continue
        f1 = macro_f1([r["gold"] for r in rs], [r["label"] or "__invalid__" for r in rs], T.labels(task))
        secs = [r["seconds"] for r in rs if not r["reply"].startswith("ERROR")]
        secs_all += secs
        both = [(r["label"], api[(task, r["id"])]) for r in rs if (task, r["id"]) in api]
        agree = f"{np.mean([x == y for x, y in both]):>10.0%}" if both else f"{'-':>10}"
        inv = np.mean([r["label"] is None for r in rs])
        print(f"{task:<16}{f1:>6.2f} {agree}{np.median(secs):>10.2f}{np.percentile(secs, 90):>8.2f}{inv:>9.0%}")
    if secs_all:
        print(f"\noverall: median {np.median(secs_all):.2f}s per item, ~{3600 / np.mean(secs_all):,.0f} items per hour "
              f"(one request at a time)")


if __name__ == "__main__":
    main()
