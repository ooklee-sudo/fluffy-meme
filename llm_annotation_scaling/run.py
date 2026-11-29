"""Run every model on every annotation task; replies are cached per (model, task, item) so runs resume.

    python run.py --n 200                       # all tasks, all models (OpenRouter)
    python run.py --variants minimal paraphrase fewshot      # prompt-robustness conditions
    python run.py --tasks hh_hate hh_emotion hh_irony        # human-baseline tasks
    python run.py --models gemma3-4b --tasks irony hate --n 50
    LLM_BASE_URL=http://localhost:11434/v1 python run.py --models local=gemma3:4b   # Ollama on an 8 GB GPU

Results: results/replies.jsonl (one line per call: model, task, variant, id, gold, reply, label).
Records without a variant come from the first run and are the "definition" condition.
"""
from __future__ import annotations

import argparse
import json
import os
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from openai import OpenAI

import tasks as T

# name -> (OpenRouter model id, family, parameters in billions; None = undisclosed)
MODELS = {
    "gemma3-4b": ("google/gemma-3-4b-it", "Gemma 3", 4),
    "gemma3-12b": ("google/gemma-3-12b-it", "Gemma 3", 12),
    "gemma3-27b": ("google/gemma-3-27b-it", "Gemma 3", 27),
    "llama-3b": ("meta-llama/llama-3.2-3b-instruct", "Llama 3", 3),
    "llama-8b": ("meta-llama/llama-3.1-8b-instruct", "Llama 3", 8),
    "llama-70b": ("meta-llama/llama-3.1-70b-instruct", "Llama 3", 70),
    "qwen3-14b": ("qwen/qwen3-14b", "Qwen3", 14),
    "qwen3-32b": ("qwen/qwen3-32b", "Qwen3", 32),
    "large-ref": ("qwen/qwen3.6-plus", "reference", None),
    # Added after review: widely used proprietary coders (downstream and main-prompt analyses).
    "gpt": ("openai/gpt-6.2-sol", "reference", None),
    "claude": ("anthropic/claude-sonnet-5.5", "reference", None),
}
# endpoints that refuse to switch reasoning off: lowest effort instead, with room for the reasoning tokens
MINIMAL_REASONING = {"openai/gpt-6.2-sol", "anthropic/claude-sonnet-5.5"}
OUT = Path(__file__).parent / "results" / "replies.jsonl"
_lock = threading.Lock()


def client():
    return OpenAI(base_url=os.environ.get("LLM_BASE_URL", "https://openrouter.ai/api/v1"),
                  api_key=os.environ.get("LLM_API_KEY", "sk-or-dummy"), timeout=120)


def ask(cl, model_id: str, system: str, user: str, local: bool) -> str:
    extra = {} if local else {"reasoning": {"enabled": False}}
    max_tokens = 24
    if model_id in MINIMAL_REASONING:
        extra, max_tokens = {"reasoning": {"effort": "minimal"}}, 600
    for attempt in range(4):
        try:
            r = cl.chat.completions.create(model=model_id, temperature=0, max_tokens=max_tokens, seed=0,
                                           messages=[{"role": "system", "content": system},
                                                     {"role": "user", "content": user}],
                                           **({"extra_body": extra} if extra else {}))
            return (r.choices[0].message.content or "").strip()
        except Exception as e:  # noqa: BLE001 - retry transport/provider errors
            err = e
            time.sleep(2 * (attempt + 1))
    return f"ERROR: {err}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--models", nargs="+", default=list(MODELS),
                    help="names from MODELS, or name=model_id for a local/other model")
    ap.add_argument("--tasks", nargs="+", default=T.TASKS, choices=T.TASKS + list(T.HH_TASKS) + list(T.POP_TASKS))
    ap.add_argument("--variants", nargs="+", default=["definition"], choices=T.VARIANTS)
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()

    OUT.parent.mkdir(exist_ok=True)
    done = set()
    if OUT.exists():
        for l in OUT.read_text(encoding="utf-8").splitlines():
            r = json.loads(l)
            if not r["reply"].startswith("ERROR"):
                done.add((r["model"], r["task"], r.get("variant", "definition"), r["id"]))
    cl = client()
    jobs = []
    for spec in a.models:
        name, mid, local = (spec.split("=", 1) + [True]) if "=" in spec else (spec, MODELS[spec][0], False)
        for task in a.tasks:
            items = T.load(task, a.n)
            for variant in a.variants:
                if variant == "boundary" and task != "mhs_pop":
                    continue  # the boundary prompt exists for the hate population sample only
                if (task in T.HH_TASKS or task in T.POP_TASKS) and variant not in ("definition", "boundary"):
                    continue  # human-baseline and population tasks use the main prompt only
                for it in items:
                    if (name, task, variant, it["id"]) not in done:
                        jobs.append((name, mid, bool(local), task, variant, it))
    for task, variant in {(j[3], j[4]) for j in jobs}:  # prepare few-shot examples before the threads start
        if variant == "fewshot":
            T.fewshot_examples(task)
    print(f"{len(jobs)} calls to make ({len(done)} cached)")

    def run(job):
        name, mid, local, task, variant, it = job
        base = it.get("base", task) if task in T.POP_TASKS else task
        system, user = T.prompt(base, it["text"], variant)
        reply = ask(cl, mid, system, user, local)
        rec = {"model": name, "task": task, "variant": variant, "id": it["id"], "gold": it["gold"],
               "reply": reply, "label": T.parse(base, reply)}
        with _lock, OUT.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    t0 = time.time()
    with ThreadPoolExecutor(a.workers) as ex:
        for k, _ in enumerate(ex.map(run, jobs), 1):
            if k % 500 == 0:
                print(f"  {k}/{len(jobs)} ({time.time() - t0:.0f}s)")
    print(f"done in {time.time() - t0:.0f}s -> {OUT}")


if __name__ == "__main__":
    main()
