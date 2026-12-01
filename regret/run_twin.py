"""Collect no-persona twin click-probability predictions for Upworthy tests via OpenRouter.

Usage: python3 -I run_twin.py <tests.json> <out.jsonl> <n_tests> <draws> <seed> <decisive_only 0/1> <model> [<model> ...]
Resumable: existing (model, test_id, draw) rows in out.jsonl are skipped.
"""
import sys, json, random, re, time, threading, zlib, urllib.request
from concurrent.futures import ThreadPoolExecutor

URL = "https://openrouter.ai/api/v1/chat/completions"
SYSTEM = "You are a typical adult in the United States who uses social media."
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lock = threading.Lock()
import os
PERSONAS = json.load(open(os.environ["PERSONA_FILE"])) if os.environ.get("PERSONA_FILE") else None


def build_prompt(arms, rng):
    order = list(range(len(arms)))
    rng.shuffle(order)
    lines = []
    for L, i in zip(LETTERS, order):
        a = arms[i]
        ex = f" ({a['excerpt']})" if a["excerpt"] else ""
        lines.append(f"{L}. {a['headline']}{ex}")
    msg = ("You are scrolling through your social media news feed and see the following versions of the same "
           "article promoted by a media site. Each version would be shown to different readers. For each version, "
           "estimate the probability (0 to 100) that YOU would click on it if it appeared in your feed. Reply with "
           "only a JSON object mapping each letter to a number, for example {\"A\": 12, \"B\": 30}.\n" + "\n".join(lines))
    return msg, order


def call(model, msg, max_tokens=4000, temperature=0.7, retries=4, system=SYSTEM):
    body = json.dumps(dict(model=model, temperature=temperature, max_tokens=max_tokens,
                           reasoning={"effort": "low"},
                           messages=[{"role": "system", "content": system}, {"role": "user", "content": msg}])).encode()
    for k in range(retries):
        try:
            req = urllib.request.Request(URL, body, {"Authorization": "Bearer dummy", "Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(req, timeout=90))
            ch = r["choices"][0]["message"]["content"] or ""
            return ch, r.get("usage", {}).get("cost", 0.0)
        except Exception as e:
            time.sleep(2 ** k)
            err = str(e)
    return None, 0.0


def parse(txt, n):
    if not txt:
        return None
    m = re.search(r"\{.*\}", txt, re.S)
    if not m:
        return None
    try:
        d = json.loads(m.group(0))
        v = [float(d[LETTERS[i]]) for i in range(n)]
        return v
    except Exception:
        return None


def main():
    tests_path, out, n_tests, draws, seed, dec_only = sys.argv[1:7]
    models = sys.argv[7:]
    n_tests, draws, seed = int(n_tests), int(draws), int(seed)
    tests = json.load(open(tests_path))
    if int(dec_only):
        tests = [t for t in tests if t["decisive"]]
    rng = random.Random(seed)
    rng.shuffle(tests)
    tests = tests[:n_tests]
    done = set()
    try:
        for line in open(out):
            r = json.loads(line)
            if r["pred"] is not None:  # failed rows are retried on resume
                done.add((r["model"], r["test_id"], r["draw"]))
    except FileNotFoundError:
        pass
    jobs = [(m, t, d) for m in models for t in tests for d in range(draws) if (m, t["test_id"], d) not in done]
    print(f"{len(jobs)} calls to run ({len(done)} cached)", flush=True)
    total = [0.0, 0, 0]  # cost, ok, fail

    def work(job):
        m, t, d = job
        r = random.Random(zlib.crc32(f"{t['test_id']}|{d}".encode()))
        msg, order = build_prompt(t["arms"], r)
        system, pid = SYSTEM, None
        if PERSONAS:
            pid = zlib.crc32(f"persona|{t['test_id']}|{d}".encode()) % len(PERSONAS)
            system = ("Role-play the real person described below and stay in character. Respond the way this "
                      "individual realistically would, without commenting as an AI.\n\nPerson:\n" + PERSONAS[pid])
        v, cost = None, 0.0
        for _ in range(3):  # re-ask on truncated / malformed JSON
            txt, c = call(m, msg, system=system)
            cost += c
            v = parse(txt, len(t["arms"]))
            if v is not None:
                break
        row = dict(model=m, test_id=t["test_id"], draw=d, order=order, pred=v, cost=cost, persona=pid)
        # map letters back to arm index: arm order[j] got letter j
        if v is not None:
            pred_by_arm = [None] * len(order)
            for j, i in enumerate(order):
                pred_by_arm[i] = v[j]
            row["pred"] = pred_by_arm
        with lock:
            total[0] += cost
            total[1 if v else 2] += 1
            open(out, "a").write(json.dumps(row) + "\n")
            if (total[1] + total[2]) % 200 == 0:
                print(f"  {total[1]+total[2]} done, fail {total[2]}, cost ${total[0]:.3f}", flush=True)

    with ThreadPoolExecutor(int(__import__("os").environ.get("THREADS", "48"))) as ex:
        list(ex.map(work, jobs))
    print(f"finished: ok {total[1]}, fail {total[2]}, cost ${total[0]:.3f}")


if __name__ == "__main__":
    main()
