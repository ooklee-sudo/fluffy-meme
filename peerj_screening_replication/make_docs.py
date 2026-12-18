"""Build data/docs.jsonl, the main corpus that later steps read (s8, s10, s14 and the GPU scripts).
One line per document: {id, source, label (0 human, 1 machine), generator, field (pmc|arxiv), text}.
text is the first 2,000 whitespace tokens after markdown and bare section titles are removed (excerpt() of s5_judges.py).
Documents with fewer than 2,000 tokens are dropped (474 of 500 human papers remain; 151 Claude, 245 GPT-4o, 202 Llama papers).
DeepSeek papers are not part of docs.jsonl; they enter only as a held-out generator through s13/s14.
python3 make_docs.py        (needs data/human.jsonl from s1 and data/machine_{gpt4o,claude,llama}.jsonl from s2)
"""
import json, os
from common import DATA
from s5_judges import excerpt

rows = []
for l in open(os.path.join(DATA, "human.jsonl")):
    h = json.loads(l); t = excerpt(h["text"])
    if len(t.split()) >= 2000:
        rows.append(dict(id=h["id"], source=h["id"], label=0, generator="human", field=h["source"], text=t))
for g in ("gpt4o", "claude", "llama"):
    for l in open(os.path.join(DATA, f"machine_{g}.jsonl")):
        d = json.loads(l); t = excerpt(d["text"])
        if len(t.split()) >= 2000:
            rows.append(dict(id=d["id"], source=d["source"], label=1, generator=g, field="pmc" if str(d["source"]).startswith("PMC") else "arxiv", text=t))
with open(os.path.join(DATA, "docs.jsonl"), "w") as f:
    for r in rows: f.write(json.dumps(r) + "\n")
print(len(rows), "documents:", {g: sum(r["generator"] == g for r in rows) for g in ("human", "gpt4o", "claude", "llama")})
