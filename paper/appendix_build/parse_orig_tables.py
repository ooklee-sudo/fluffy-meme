"""Extract the large result tables (D1, D3, D5, D7, D8, D9) from the text layer of the original appendix and
write them as Markdown, validating row counts. Usage: python3 -I parse_orig_tables.py <appendix.txt> <out.md>"""
import re, sys
t = open(sys.argv[1], encoding="utf-8").read()
N = r"(-?\d+(?:\.\d+)?)"
out = []

def md(title, header, rows):
    s = [f"**{title}**", "", "| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    s += ["| " + " | ".join(map(str, r)) + " |" for r in rows]
    return "\n".join(s) + "\n"

# ---- D1
MODELS = {"claude-haiku-5.5": "Claude Haiku 5.5", "gemini-3.7-flash": "Gemini 3.7 Flash", "llama-4-": "Llama 4 Maverick",
          "gpt-5.6-luna": "GPT-5.6 luna", "grok-4.3": "Grok 4.3"}
ARCH = {"demo": "demographics only", "summary": "persona summary", "theory": "theory-explicit"}
d1 = re.findall(r"(demo|summary|theory)\s+(anch_africa|anch_redwood|attraction|default_green|default_organ|fair|frame)\s+"
                r"(claude-haiku-5\.5|gemini-3\.7-flash|llama-4-|gpt-5\.6-luna|grok-4\.3)\s+" + N + r"\s+" + N + r"\s+" + N +
                r"\s+" + N + r" to " + N, t)
assert len(d1) == 105, len(d1)
rows = [(ARCH[a], e, MODELS[m], tw, hu, d, f"{lo} to {hi}") for a, e, m, tw, hu, d, lo, hi in d1]
out.append(md("Table D1. C1 effects by persona architecture, effect, and model (default effects in percentage points; attraction in log odds; other effects in standardized units of Table 3 of the main text). D = twin minus human; intervals from 1,000 respondent bootstrap resamples.",
              ["Architecture", "Effect", "Model", "Twin", "Human", "D", "D 95% CI"], rows))

# ---- D3
D3M = {"claude-": "Claude Haiku 5.5", "gemini-": "Gemini 3.7 Flash", "gpt-5.6-": "GPT-5.6 luna", "grok-4.3": "Grok 4.3"}
d3 = re.findall(r"(claude-|gemini-|gpt-5.6-|grok-4.3)\s+(none|low|medium|high)\s+(0\.0|0\.7|1\.2)\s+100\s+" +
                r"\s+".join([N] * 8), t)
assert len(d3) == 36, len(d3)
out.append(md("Table D3. H6c cell estimates (100 respondents per cell).",
              ["Model", "Effort", "Temp.", "n", "Framing d", "Attraction", "Anch. Africa", "Anch. redwood", "Bias index", "Factual error", "Fabrication A", "Fabrication B"],
              [(D3M[m], e, tmp, 100, *v) for m, e, tmp, *v in d3]))

# ---- D5
D5M = {"claude-": "Claude Haiku 5.5", "gemini-3.7-": "Gemini 3.7 Flash", "llama-4-": "Llama 4 Maverick", "gpt-5.6-": "GPT-5.6 luna", "grok-4.3": "Grok 4.3"}
d5 = re.findall(r"(claude-|gemini-3\.7-|llama-4-|gpt-5\.6-|grok-4\.3)\s+(nopersona|persona)\s+(True|False)\s+(\d+)\s+(\d+)\s+" +
                r"\s+".join([N] * 5), t)
assert len(d5) == 20, len(d5)
out.append(md("Table D5. C2 per-model summaries by arm and test class.",
              ["Model", "Arm", "Cue-contrast", "Tests", "Significant tests", "Agreement", "Chance", "Mean rho", "Raw slope", "Disattenuated slope"],
              [(D5M[m], a, c, n, s, *v) for m, a, c, n, s, *v in d5]))

# ---- D7 / D8 (sequence-named)
S_MODELS = ["claude-haiku-4.5", "claude-haiku-5.5", "claude-sonnet-5", "claude-sonnet-5.5", "gemini-3.5-flash", "gemini-3.6-flash",
            "gemini-3.7-flash", "gpt-5.2", "gpt-5.4", "gpt-5.5", "grok-4.3", "grok-4.5", "grok-4.7"]
i7 = t.index("Table D7."); i8 = t.index("Table D8."); i9 = t.index("D5. Exploratory studies E1")
d7 = re.findall(r"\b(A|B)\s+([0-2])\s+([0-2])\s+([0-2])\s+([0-2])\s+([0-2])\s+([0-2])\s+([0-2])\b", t[i7:i8])
assert len(d7) == 26, len(d7)
d8 = re.findall(r"\b(A|B)\s+" + r"\s+".join([N] * 7), t[i8:i9])
assert len(d8) == 26, len(d8)
H = ["Model", "Template", "Anch. Africa", "Anch. redwood", "Attraction", "Default green", "Default organ", "Fairness", "Framing"]
out.append(md("Table D7. Validity level per model, template, and effect (2 = magnitude-valid, 1 = direction-valid, 0 = invalid).",
              H, [(S_MODELS[k // 2], *r) for k, r in enumerate(d7)]))
out.append(md("Table D8. Twin effect estimates in Study S (human benchmarks in Table 3 of the main text).",
              H, [(S_MODELS[k // 2], *r) for k, r in enumerate(d8)]))

# ---- D9 (E1)
body = t[i9:]
d9 = re.findall(N + r"\s+" + N + r"\s+" + N + r"\s+" + N + r"\s+(\d{4}\.0)\b", body)
d9 = [r for r in d9 if r[4] in {x for x in ("6120.0", "6108.0", "3060.0", "5559.0", "5534.0", "2782.0")}]
assert len(d9) == 15, len(d9)
E1M = ["Claude Haiku 5.5", "Gemini 3.7 Flash", "Llama 4 Maverick", "GPT-5.6 luna", "Grok 4.3"]
AR = ["demographics only", "persona summary", "theory-explicit"]
rows = [("Human", "", 24.67, 4.39, 0.37, -0.54, "")]
for k, r in enumerate(d9):
    rows.append((E1M[k // 3], AR[k % 3], r[0], r[1], r[2], r[3], int(float(r[4]))))
out.append(md("Table D9. E1 twin effects by model and persona architecture (template A; defaults in percentage points, attraction in log odds, fairness d).",
              ["Model", "Architecture", "Default green", "Default organ", "Attraction", "Fairness d", "Rows"], rows))
open(sys.argv[2], "w").write("\n\n".join(out))
print("parsed:", len(d1), len(d3), len(d5), len(d7), len(d8), len(d9))
