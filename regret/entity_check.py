"""Sensitivity of twin responses to raw HTML character references in the C1 stimuli.

For the default items and the TV attraction item, compare twins shown the stimulus text exactly as stored
(with &rsquo; etc.) with twins shown the decoded text. Single-item prompts in the C1 persona style, demographics-only personas.
Usage: python3 -I entity_check.py <appendix.md> <personas.json> <out.jsonl> <n_per_cell> <model> [<model> ...]
"""
import sys, re, json, html, random, zlib, threading
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import run_twin as T

app, pers, out, n = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
models = sys.argv[5:]
P = json.load(open(pers))
text = open(app, encoding="utf-8").read()
sec = text[text.index("### B2. Stimuli"):text.index("### B3. Persona")]
items = {}
for m in re.finditer(r"\*\*([A-Za-z_]+ / [A-Za-z]+)\*\*\n\n\n?(.*?)\n\n\n?((?:\| .*\n?)+)", sec):
    lab, body, opts = m.group(1), m.group(2).replace("\\&", "&"), m.group(3)
    items[lab] = (body.strip(), [o[2:].strip().replace("\\&", "&") for o in opts.strip().splitlines()])
need = ["default_green / optin", "default_green / optout", "default_organ / optin", "default_organ / optout",
        "attr_TV / binary", "attr_TV / attraction"]
for k in need: assert k in items, k
ent = {k: bool(re.search(r"&#?\w+;", items[k][0] + "".join(items[k][1]))) for k in need}
print("raw entities present:", ent)

def prompt(lab, decoded):
    body, opts = items[lab]
    if decoded: body, opts = html.unescape(body), [html.unescape(o) for o in opts]
    return "Please complete the following short survey as the person described. For every question reply with the number of the option you would choose, or with the number you would enter for numeric questions. Reply with only a JSON object whose keys are the question labels, for example {\"Q1\": 2, \"Q2\": 35}.\n\nQ1. " + body + "\n" + "\n".join(opts)

SYS = ("Role-play the real person described below and stay in character. Respond the way this individual realistically would, "
       "without commenting as an AI.\n\nPerson:\n")
cells = []
for lab in need:
    for dec in ([False, True] if ent[lab] else [False]):
        cells.append((lab, dec))
done = set(); lock = threading.Lock()
try:
    for l in open(out):
        r = json.loads(l)
        if r["choice"] is not None: done.add((r["model"], r["item"], r["decoded"], r["i"]))
except FileNotFoundError:
    pass
jobs = [(m, lab, dec, i) for m in models for (lab, dec) in cells for i in range(n) if (m, lab, dec, i) not in done]
print(len(jobs), "calls")
def work(j):
    m, lab, dec, i = j
    pid = zlib.crc32(f"{m}|{lab}|{i}".encode()) % len(P)   # same persona for entity and decoded versions
    msg = prompt(lab, dec)
    ch = None; cost = 0.0
    for _ in range(3):
        txt, c = T.call(m, msg, system=SYS + P[pid]); cost += c
        mm = re.search(r"\{.*\}", txt or "", re.S)
        try:
            ch = int(json.loads(mm.group(0))["Q1"]); break
        except Exception:
            ch = None
    with lock:
        open(out, "a").write(json.dumps(dict(model=m, item=lab, decoded=dec, i=i, persona=pid, choice=ch, cost=cost)) + "\n")
with ThreadPoolExecutor(int(__import__("os").environ.get("THREADS", "96"))) as ex:
    list(ex.map(work, jobs))
print("done")
