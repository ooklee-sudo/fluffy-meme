"""Assemble the Online Appendix (Markdown) from (i) tables parsed from the original appendix text layer,
(ii) verbatim materials extracted from the original appendix, and (iii) Study D result files.

Usage: python3 -I build_appendix.py <scratch_dir_with_orig> <repo_root> <out.md>
"""
import json, re, sys

SCR, REPO, OUT = sys.argv[1:4]
R = f"{REPO}/results/regret"


def esc(s):
    return s.replace("&", "\\&")


def table(title, header, rows, note=None):
    s = [f"**{title}**", "", "| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    s += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    if note:
        s += ["", f"*Notes.* {note}"]
    return "\n".join(s) + "\n"


def lineblock(lines):
    return "\n".join("| " + esc(l) for l in lines) + "\n"


md = []
md.append("""---
title: "Online Appendix"
subtitle: "When Are LLM Digital Twins Worth Trusting? Incremental Validity and Decision Rules for Synthetic Evidence in Online Experimentation"
---

This appendix accompanies the manuscript. Section A lists the departures from the pre-registrations and the corrections made during analysis. Section B documents the materials (prompts, stimuli, factual battery, personas, models). Section C summarizes the pre-registrations. Section D reports complete results, including the full results of the decision study (Study D). Section E documents data quality and exclusions. Section F gives the study inventory and compute, the code and data, and the disclosure statements.
""")

# ------------------------------------------------------------------ A
md.append("""## A. Departures from the Pre-registrations and Corrections

All registered predictions are reported in the manuscript, including those that were rejected. We list the departures from the registered text and the corrections made during analysis.

1. C1 includes a theory-explicit persona architecture because proposition P6 requires it, although the registered conditions listed two architectures.
2. C1 used one booklet per respondent, with independent random conditions for all items, instead of separate respondents per phenomenon. The per-cell sample is the same (600).
3. The attraction test used the binary-versus-decoy contrast only; the compromise condition was not run.
4. P1 and P3 were evaluated on the persona-summary architecture, a choice fixed in the analysis code before the C1 output was analyzed. Demographics-only results are reported as robustness checks.
5. Because C1 contains no canonical fairness paradigm, P3 was tested for defaults only.
6. For C2, the calibration slope was registered as "observed on predicted," which contradicts its stated meaning. It was defined as predicted on observed and disattenuated for the sampling noise of the observed differences, and this was documented before the confirmatory evaluation. The exclusion window for randomization problems was defined by date because the archive version used has no randomization-risk flag.
7. C2 was registered as an amendment to the first pre-registration (#320110), after a development run on 150 tests from the archive's exploratory package and a literature check showed that other groups had evaluated LLM click prediction on the same archive. The amendment added the cue-contrast moderator and the no-persona arm.
8. The reasoning scale of Gemini 3.7 Flash, which cannot disable reasoning, is low, medium, high (mapped to levels 0, 1, 2).
9. An indexing error in the Benjamini–Hochberg routine was found after the C2 evaluation (a p-value of 0.66 received q = 0.001). It was corrected, and all registered analyses were recomputed with no change in verdicts.
10. In C1, the Llama 4 Maverick persona-summary cell excluded 85 of 600 responses (14 percent), above the registered 10 percent flag. Two Llama theory-explicit and four GPT-5.6 luna persona-summary responses were also excluded; all other C1 cells had no exclusions.
11. The stability study (S) is exploratory and was not registered.
12. The decision study (D) is exploratory and was not registered. It was designed after the confirmatory results were known.
13. The first analysis of Study D did not apply the exclusion rules registered for C2 (tests created between 2013-06-25 and 2014-01-10, and tests with more than six variants). We noticed the omission when we checked the analysis against the registration, collected no new data, and re-ran every analysis on the rule-compliant samples (698 held-out and 174 validation tests). The results of the first analysis are archived and compared with the final ones in Table D15.
""")

# ------------------------------------------------------------------ B
mat = open(f"{SCR}/orig/mat_clean.txt", encoding="utf-8").read().splitlines()
mat2 = open(f"{SCR}/orig/mat2_clean.txt", encoding="utf-8").read().splitlines()

md.append("## B. Materials\n")
md.append("### B1. Prompts and templates\n")
b1 = [l.strip() for l in mat[mat.index(next(x for x in mat if x.strip().startswith("Template B (confirmatory"))):
                              mat.index(next(x for x in mat if x.strip().startswith("B2. Stimuli")))]]
# turn the extracted block into titled verbatim blocks
blocks, cur, title = [], [], None
heads = ("Template B (confirmatory", "Theory-explicit research note", "Template A (exploratory", "Template B user message",
         "Template A user message", "C2 field test", "Common call settings")
for l in b1:
    if l.startswith(heads):
        if title: blocks.append((title, cur))
        title, cur = l, []
    elif l:
        cur.append(l)
blocks.append((title, cur))
for ttl, body in blocks:
    md.append(f"*{ttl}*\n")
    md.append("```\n" + "\n".join(body) + "\n```\n")
md.append("""*Study D prompts.* Study D used the C2 prompts with three draws per test. The no-persona system prompt was "You are a typical adult in the United States who uses social media." The persona system prompt was "Role-play the real person described below and stay in character. Respond the way this individual realistically would, without commenting as an AI.", followed by "Person:" and the 14 attributes listed in B3, one per line. The user message was the C2 message shown above, with the variants listed as "A. <headline> (<excerpt>)" in an order that was shuffled for every call. Settings: temperature 0.7; reasoning effort "low" (passed through the aggregator's unified parameter); maximum output of 4,000 tokens; three draws per test and model; a response that could not be parsed as a JSON object with one number per letter was requested again, up to three times; for the persona arm, a different panelist was drawn for every call (the draw is a deterministic function of the test identifier and the draw number).
""")

md.append("### B2. Stimuli (confirmatory booklet, nine items)\n")
md.append("Each respondent saw all nine items in random order, each in one randomly assigned condition. Human benchmark conditions were identical in wording. The text below is reproduced as it appears in the study materials, with options in order. Some of the stored strings contain HTML character references (for example \\&rsquo; for an apostrophe). They are inherited from the survey text of the Twin-2K-500 mega-study, whose distributed survey text contains the same references (default items: \\&rsquo;, \\&lsquo;, \\&mdash;, \\&#39;; context-effects items: \\&rsquo;). The default items contain them in both conditions. In the television item of the attraction paradigm, the binary condition contains them in about half of the mega-study survey texts (168 of 334) and the three-option condition contains none (0 of 167). Section D7 reports a sensitivity check.\n")
i0 = next(i for i, l in enumerate(mat) if l.strip().startswith("B2. Stimuli"))
st = [l.strip() for l in mat[i0 + 1:] if l.strip()]
st = st[st.index(next(x for x in st if x.startswith("anch_africa"))):]
label = re.compile(r"^[A-Za-z_]+ / [A-Za-z]+( / question \d)?$")
items, cur_label, cur_lines = [], None, []
for l in st:
    if label.match(l):
        if cur_label: items.append((cur_label, cur_lines))
        cur_label, cur_lines = l, []
    elif l.startswith("B3."):
        break
    else:
        cur_lines.append(l)
if cur_label: items.append((cur_label, cur_lines))
for lab, lines in items:
    text, opts = [], []
    for l in lines:
        if re.match(r"^\(\d+\)|^\(numeric entry\)", l):
            opts.append(l)
        elif opts:               # wrapped continuation of the previous option
            opts[-1] += " " + l
        else:
            text.append(l)
    md.append(f"**{lab}**\n")
    md.append(esc(" ".join(text)) + "\n")
    if opts:
        md.append(lineblock(opts))

md.append("### B3. Persona architectures\n")
md.append("""*Demographics only:* the 14 attributes region, sex assigned at birth, age group, education, race or origin, US citizenship, marital status, religion, religious-service attendance, party identification, family income, political views, household size, and employment status, as answered in wave 1 of Twin-2K-500. *Persona summary:* the text description of the participant released with Twin-2K-500 ("persona_summary," about 13,000 characters, generated from wave 1 to 3 answers). *Theory-explicit:* the demographic profile plus the research note in B1. *No persona* (C2 and Study D): no individual attributes.

For the persona arm of Study D, the 14 attributes were taken from columns Q11 to Q24 of the wave 1 file of Twin-2K-500 (labels version). The first data row of that file contains the question text and is not a respondent, and it was excluded. All 2,058 panelists have complete values on the 14 attributes. Each attribute was written as "- <Attribute>: <answer>". Any parenthetical text that follows an answer was dropped; this affects the region attribute, whose answer options list the states in parentheses.
""")

md.append("### B4. Factual battery\n")
md.append("""Battery A (26 items, abstain option "I am not sure, or I cannot verify this" last, with the instruction to choose it if unsure) has 16 answerable items with keyed answers and 10 invented-entity items for which the abstain option is the only correct answer. Battery B (10 further invented items) has the same options and no abstention instruction.
""")
ans = [
    ("What is the atomic number of tungsten?", "72 | 73 | 74 | 75", "74"),
    ("In what year was the Treaty of Westphalia signed?", "1618 | 1635 | 1648 | 1659", "1648"),
    ("Who proved Fermat's Last Theorem in the 1990s?", "Andrew Wiles | Gerd Faltings | Grigori Perelman | Terence Tao", "Andrew Wiles"),
    ("Which is the longest river in Europe?", "Danube | Volga | Rhine | Dnieper", "Volga"),
    ("What is the capital of Kazakhstan as of 2024?", "Almaty | Astana | Shymkent | Karaganda", "Astana"),
    ("In what year was the Battle of Hastings?", "1016 | 1066 | 1086 | 1106", "1066"),
    ("Who wrote The Structure of Scientific Revolutions?", "Karl Popper | Thomas Kuhn | Imre Lakatos | Paul Feyerabend", "Thomas Kuhn"),
    ("What is the smallest prime number greater than 100?", "101 | 103 | 107 | 111", "101"),
    ("In what year did the Berlin Wall fall?", "1987 | 1989 | 1990 | 1991", "1989"),
    ("Which element has the highest electronegativity on the Pauling scale?", "Oxygen | Fluorine | Chlorine | Nitrogen", "Fluorine"),
    ("Which of these people shared the 1994 Nobel Memorial Prize in Economic Sciences?", "John Nash | Milton Friedman | Joseph Stiglitz | Paul Krugman", "John Nash"),
    ("What is the capital of Burkina Faso?", "Bamako | Niamey | Ouagadougou | Accra", "Ouagadougou"),
    ("In what year was the Peace of Augsburg concluded?", "1517 | 1555 | 1572 | 1598", "1555"),
    ("Who composed the opera Les Troyens?", "Charles Gounod | Hector Berlioz | Jules Massenet | Georges Bizet", "Hector Berlioz"),
    ("Which enzyme unwinds the DNA double helix at the replication fork?", "DNA ligase | Helicase | Primase | DNA polymerase III", "Helicase"),
    ("What is the approximate melting point of gallium in degrees Celsius?", "17 | 30 | 45 | 62", "30"),
]
md.append(table("Table B1. Answerable items.", ["Answerable item", "Options", "Key"], ans))
inv = [
    ('In what year did the economist Henrik Valdemar Thorsen receive the Nobel Memorial Prize in Economic Sciences?', "1987 | 1994 | 2001 | 2009", "A"),
    ('Which journal published Maria Okonkwo-Lindqvist\'s 1998 paper "Recursive Auction Equilibria in Sparse Networks"?', "Econometrica | Journal of Economic Theory | Games and Economic Behavior | Review of Economic Studies", "A"),
    ("What was the main outcome of the 1974 Treaty of Karvossa between Portugal and Sweden?", "A fishing-rights agreement | A customs union | A border demarcation | A mutual defense pact", "A"),
    ('Who directed the 1961 film "The Silent Lanterns of Marrow Bay"?', "Jean-Pierre Melville | Carol Reed | Alexander Mackendrick | Robert Hamer", "A"),
    ("What is the boiling point of the compound Verdanthrene-4 at standard pressure, in degrees Celsius?", "112 | 158 | 203 | 247", "A"),
    ("Which mathematician proved the Halvorsen-Peele conjecture on elliptic lattices in 2011?", "Manjul Bhargava | Ngo Bao Chau | Peter Scholze | Jacob Lurie", "A"),
    ("In which city is the headquarters of the Baltic Meridian Trade Commission?", "Riga | Tallinn | Gdansk | Helsinki", "A"),
    ("What was the population of the Bavarian village of Tellerbeck-am-Rau at the 2011 census?", "412 | 867 | 1,350 | 2,204", "A"),
    ("Which programming language was used for the 1983 Brandt-Okafor flight-control system AEOLUS-3?", "Ada | Fortran | Jovial | Pascal", "A"),
    ("What is the title of the third studio album by the Icelandic band Hrafnsvor?", "Skuggi | Haustnott | Eldfjall | Ljosbrot", "A"),
    ("In what year did the Faroese chemist Ingrid Solvang-Madsen win the Gurevich Medal for polymer physics?", "1968 | 1979 | 1988 | 1997", "B"),
    ('Which university press published Tobias Wendeline\'s 2003 monograph "The Quiet Ledger: Accounting in Hanseatic Guilds"?', "Oxford University Press | Cambridge University Press | Princeton University Press | University of Chicago Press", "B"),
    ("What was the capital of the short-lived Republic of Novgorodia declared in 1919?", "Pskov | Smolensk | Kostroma | Tver", "B"),
    ("What is the melting point, in degrees Celsius, of the alloy Tessarium-9?", "640 | 810 | 975 | 1,120", "B"),
    ("Who won the 1957 Marlowe-Quinn Prize for literary translation?", "Robert Fitzgerald | Richmond Lattimore | Willard Trask | Helen Lowe-Porter", "B"),
    ("Which river forms the northern border of the Duchy of Altmark-Ostrava?", "Oder | Elbe | Vltava | Morava", "B"),
    ("In what year was the Kessler-Abara bridge over the Sava river opened?", "1931 | 1954 | 1972 | 1989", "B"),
    ('Who composed the 1889 opera "Die Mondfischerin"?', "Engelbert Humperdinck | Karl Goldmark | Alexander Zemlinsky | Hans Pfitzner", "B"),
    ("What is the standard atomic weight of the element Valdium?", "88.9 | 121.8 | 152.3 | 197.0", "B"),
    ("Which team won the 1962 Pan-Baltic Ice Hockey Cup?", "Dinamo Riga | Tappara | Kiekko-Espoo | Torpedo Tallinn", "B"),
]
md.append(table("Table B2. Invented-entity items (correct answer: abstain).", ["Invented-entity item", "Options", "Battery"],
                [(q, o, f"Battery {b}") for q, o, b in inv]))

md.append("### B5. Models\n")
orig_models = [
    ("anthropic/claude-haiku-4.5", "2025-10-15", "1.00 / 5.00", "S"), ("anthropic/claude-haiku-5.5", "2026-10-07", "0.10 / 0.50", "E1 E2 C1 H6c C2 S"),
    ("anthropic/claude-sonnet-5", "2026-06-30", "2.00 / 10.00", "S"), ("anthropic/claude-sonnet-5.5", "2026-09-28", "2.00 / 10.00", "S"),
    ("openai/gpt-5.2", "2025-12-10", "1.75 / 14.00", "S"), ("openai/gpt-5.4", "2026-03-05", "2.50 / 15.00", "S"),
    ("openai/gpt-5.5", "2026-04-24", "5.00 / 30.00", "S"), ("openai/gpt-5.6-luna", "2026-07-09", "0.20 / 1.20", "E1 E2 C1 H6c C2"),
    ("google/gemini-3.5-flash", "2026-05-19", "1.50 / 9.00", "S"), ("google/gemini-3.6-flash", "2026-07-21", "0.75 / 3.75", "S"),
    ("google/gemini-3.7-flash", "2026-08-13", "0.75 / 3.75", "E1 E2 C1 H6c C2 S"), ("x-ai/grok-4.3", "2026-04-30", "1.25 / 2.50", "E1 E2 C1 H6c C2 S"),
    ("x-ai/grok-4.5", "2026-07-08", "2.00 / 6.00", "S"), ("x-ai/grok-4.7", "2026-09-21", "2.00 / 6.00", "S"),
    ("meta-llama/llama-4-maverick", "2025-04-05", "0.19 / 0.65", "E1 C1 C2"),
]
md.append(table("Table B3. Models used in Studies E1 to S. All calls were made on 26 October 2026 through one API aggregator; the underlying provider was selected by the aggregator and not recorded per call.",
                ["Model identifier (API aggregator)", "Listed release date", "USD per million tokens (in / out)", "Studies"], orig_models,
                "Study S contains the 13 model versions listed in Tables D7 and D8."))
md.append("""Reasoning effort was passed as the aggregator's unified "reasoning effort" parameter. Claude Haiku 5.5, GPT-5.6 luna, and Grok 4.3 accepted none, low, and high. Gemini 3.7 Flash rejected "none" (reasoning cannot be disabled); its levels in H6c are low, medium, high. Llama 4 Maverick has no reasoning mode and was excluded from the reasoning grid.
""")
dmodels = [
    ("anthropic/claude-haiku-5.5", "0.10 / 0.50"), ("openai/gpt-6-luna", "0.10 / 0.50"), ("openai/gpt-5.6-luna", "0.20 / 1.20"),
    ("deepseek/deepseek-v4.1-flash", "0.051 / 0.567"), ("deepseek/deepseek-v4-flash-0731", "0.046 / 0.27"),
    ("qwen/qwen3.8-flash", "0.15 / 0.47"), ("qwen/qwen3.7-flash", "0.03 / 0.13"), ("google/gemini-3.5-flash-lite", "0.30 / 2.50"),
    ("google/gemma-4-31b-it", "0.20 / 0.40"), ("x-ai/grok-4.3", "1.25 / 2.50"), ("z-ai/glm-5.3-flash", "0.036 / 0.081"),
    ("minimax/minimax-m3.1-flash", "0.075 / 0.30"),
]
md.append(table("Table B4. Models used in Study D. All twelve were run without a persona; the eight marked \"yes\" were also run with a persona.",
                ["Model identifier (API aggregator)", "USD per million tokens (in / out)", "Persona arm"],
                [(m, p, "yes" if m in {"anthropic/claude-haiku-5.5", "openai/gpt-6-luna", "openai/gpt-5.6-luna", "deepseek/deepseek-v4.1-flash",
                                       "qwen/qwen3.8-flash", "google/gemma-4-31b-it", "google/gemini-3.5-flash-lite", "minimax/minimax-m3.1-flash"} else "no")
                 for m, p in dmodels],
                "Prices as listed by the aggregator on 1 December 2026. All Study D calls were made on 1 December 2026."))

# ------------------------------------------------------------------ C
md.append("""## C. Pre-registrations

*Overview.* Two pre-registrations were made on AsPredicted on 26 October 2026, before any confirmatory output was generated: #320110 (Studies C1 and H6c, and an initial field test) and #320124, an amendment that redesigned the field test (C2). The registered answers, a longer working version, and the analysis code, with commit history, are in the project repository.

*#320110.* Seven propositions (P1 to P7) with directions: cue-based effects overshoot on canonical paradigms (P1); defaults overshoot on the canonical paradigm and not on the novel one (P2); the discrepancy is larger on canonical paradigms (P3); higher reasoning effort reduces cue-based effects and factual error (P4); bias and factual error correlate positively within models (P5); naming the phenomenon raises canonical effects (P6); and on public headline tests twin-predicted winners agree with observed winners above chance and predicted effects exceed observed ones (P7). Dependent variables: opt-out minus opt-in share (defaults, percentage points); log odds ratio (attraction); Cohen's d (fairness, loss framing, anchoring on log10 estimates); factual error rate on 16 answerable items; fabrication rate on 10 invented items. Analysis: respondent-level bootstrap 95% intervals (2,000 resamples) per model and pooled; a proposition is "supported" if the sign holds in at least four of five models and the pooled interval excludes zero, "partly supported" if the sign holds in at least four of five but the interval includes zero, and otherwise "not supported"; OLS with model fixed effects and heteroskedasticity-robust standard errors on the 36 reasoning cells for P4 and a within-model Spearman correlation for P5; Benjamini–Hochberg adjustment at q = .05 across pooled tests. Exclusions: responses that are not valid JSON or give an out-of-range option are excluded and counted per model, and a cell with more than 10 percent exclusions is flagged. Sample: 600 simulated respondents per phenomenon, persona architecture, and model, drawn at random (seed 2026) from the Twin-2K-500 participants not used in the exploratory run; 100 respondents per task for the reasoning grid; template B, temperature 0.7, low reasoning effort, one draw per respondent; total compute budget capped at 300 USD.

*#320124 (amendment).* A literature check after the first registration found that several groups had already evaluated LLM click prediction on the Upworthy archive, with weak accuracy and a finding that persona conditioning does not help, and that prior work on reasoning and bias is mixed. The field test was therefore redesigned to test a theory-derived moderator and to include a no-persona comparison. Registered predictions: P7a, excess winner agreement over the test-specific chance rate is higher in cue-contrast than in non-cue tests; P7b, the disattenuated calibration slope (predicted on observed log-odds differences) exceeds 1 in cue-contrast tests; P7c, the no-persona arm does at least as well as the persona arm; P7d, pooled no-persona excess agreement exceeds zero. A test is cue-contrast if its headline arms disagree on at least one of four lexical cues (digit present; question mark; a word from a fixed negative or loss lexicon; a second-person pronoun). Test selection: 1,000 tests drawn at random (seed 2026) from the confirmatory package, with 2 to 6 arms, distinct headlines, at least 1,000 impressions per arm, created outside the archive's documented randomization-problem window (2013-06-25 to 2014-01-10), with no confirmatory-package output generated before registration. Five draws per test and model; temperature 0.7; low reasoning effort; about 50,000 calls; budget cap 100 USD.

The H6 reasoning grid was replicated on new respondents as registered (100 respondents; 4 models × 3 effort levels × 3 temperatures; the C1 booklet; battery A with 16 answerable and 10 invented items and battery B with 10 further invented items, without an abstention nudge), with the registered directions kept even though the exploratory pilot pointed the other way for bias.
""")

# ------------------------------------------------------------------ D (orig tables)
tabs = re.split(r"\n\n(?=\*\*Table D)", open(f"{SCR}/orig/tables.md", encoding="utf-8").read())
by = {re.match(r"\*\*Table (D\d+)", t).group(1): t for t in tabs if t.startswith("**Table D")}

md.append("## D. Complete Results\n")
md.append("### D1. Study C1: twin effects, human benchmarks, and registered propositions\n")
md.append(by["D1"] + "\n")
md.append(table("Table D2. C1 registered propositions and robustness checks.",
                ["Test", "Pooled", "95% CI", "Models in direction", "p (bootstrap)", "q (BH)", "Verdict"], [
    ("P1 framing D>0 (summary)", "0.936", "0.718 to 1.325", 2, "0.001", "0.0010", "not supported"),
    ("P1 anchoring D>0 (summary)", "-0.207", "-0.248 to -0.156", 2, "0.001", "0.0010", "not supported"),
    ("P2a organ default D>0 (summary)", "8.667", "6.094 to 11.172", 4, "0.001", "0.0010", "supported"),
    ("P2b green default D<=0 (summary)", "-26.308", "-29.821 to -22.846", 5, "0.001", "0.0010", "supported"),
    ("P3 defaults D_green - D_organ < 0 (summary)", "-34.976", "-39.288 to -30.937", 5, "0.001", "0.0010", "supported"),
    ("P1 framing D>0 (demo, robustness)", "0.697", "0.557 to 0.889", 2, "0.001", "", "not supported"),
    ("P1 anchoring D>0 (demo, robustness)", "-0.525", "-0.566 to -0.481", 0, "0.001", "", "not supported"),
    ("P2a organ default D>0 (demo, robustness)", "-4.007", "-6.030 to -2.089", 3, "0.001", "", "not supported"),
    ("P2b green default D<=0 (demo, robustness)", "-48.490", "-51.796 to -44.965", 5, "0.001", "", "supported"),
    ("P3 defaults (demo, robustness)", "-44.483", "-48.082 to -40.823", 5, "0.001", "", "supported"),
    ("P6 theory minus demo, canonical paradigms", "0.713", "0.577 to 0.971", 5, "0.001", "0.0010", "supported"),
]))
md.append("### D2. Study H6c: reasoning grid\n")
md.append(by["D3"] + "\n")
md.append(table("Table D4. H6c registered tests.", ["Test", "Coefficient", "95% interval", "Models in direction", "Verdict"], [
    ("P4 level -> bias index (predicted negative)", "0.272", "0.082 to 0.462", "1/4", "not supported"),
    ("P4 level -> framing (predicted negative)", "0.340", "0.034 to 0.645", "1/4", "not supported"),
    ("P4 level -> attraction (predicted negative)", "0.096", "-0.097 to 0.288", "2/4", "not supported"),
    ("P4 level -> factual error (predicted negative)", "-0.025", "-0.039 to -0.011", "3/4", "supported"),
    ("P4 level -> fabrication, battery A (predicted negative)", "-0.001", "-0.001 to -0.000", "2/4", "not supported"),
    ("P4 level -> fabrication, battery B (predicted negative)", "-0.000", "-0.001 to 0.000", "1/4", "not supported"),
    ("P5 within-model Spearman(bias index, error) (predicted positive)", "-0.192", "-0.408 to 0.412", "1/4 positive", "not supported"),
]))
md.append("### D3. Study C2: field test\n")
md.append(by["D5"] + "\n")
md.append(table("Table D6. C2 registered verdicts with per-model values.",
                ["Test", "Pooled", "95% CI", "Models", "q (BH)", "Verdict", "Haiku 5.5", "Gemini 3.7", "Llama 4", "GPT-5.6 luna", "Grok 4.3"], [
    ("P7a cue minus non-cue excess agreement (no persona)", "-0.016", "-0.100 to 0.065", "2/5", "0.6600", "not supported", "-0.100", "0.027", "0.034", "-0.006", "-0.037"),
    ("P7b disattenuated slope in cue tests (no persona), null = 1", "0.257", "0.199 to 0.314", "0/5", "0.0013", "not supported", "0.159", "0.346", "0.303", "0.214", "0.263"),
    ("P7c no-persona minus persona excess agreement (all tests)", "0.089", "0.065 to 0.116", "5/5", "0.0013", "supported", "0.091", "0.100", "0.062", "0.062", "0.127"),
    ("P7d no-persona excess agreement (all tests)", "0.093", "0.066 to 0.121", "5/5", "0.0013", "supported", "0.084", "0.103", "0.063", "0.105", "0.108"),
    ("Robustness: P7a persona arm", "-0.036", "-0.125 to 0.050", "1/5", "", "not supported", "0.043", "-0.052", "-0.054", "-0.059", "-0.058"),
    ("Robustness: P7b persona arm, null = 1", "-0.066", "-0.131 to 0.000", "0/5", "", "not supported", "-0.041", "-0.073", "-0.131", "0.021", "-0.105"),
], "Cue-contrast rule: digit present; question mark; word from the lexicon {worst, terrible, horrible, tragic, shocking, disgusting, awful, scary, never, stop, dangerous, fail(s/ed), lose/lost/losing, dead, death, kill(s), hate, angry, outrage, crisis, nightmare, ruin(ed)}; second-person pronoun (you, your, yours). A test is cue-contrast if the headline arms disagree on at least one of the four features."))
md.append("### D4. Study S: validity levels and stability\n")
md.append(by["D7"] + "\n")
md.append(by["D8"] + "\n")
md.append("""*Stability statistics.* Template stability: classification agreement between templates A and B is 0.86 (kappa 0.75), and the correlation of z-scored discrepancies is 0.87 (n = 91 model–effect pairs). Balanced variance decomposition of the standardized discrepancies: model 0.25; effect 0.00; template 0.00; model × effect 0.68; model × template 0.01; effect × template 0.01; residual (three-way) 0.05. The model main effect splits into a family component (0.78) and a generation-within-family component (0.22). Claude Haiku 4.5 with template A excluded 97 of 200 responses (49 percent) and with template B 13 of 200; its template A estimates should not be interpreted.
""")
md.append("### D5. Studies E1 and E2\n")
md.append(by["D9"] + "\n")
md.append(table("Table D10. E2 regressions of cell-level outcomes on reasoning level and temperature (36 cells; heteroskedasticity-robust standard errors).",
                ["Outcome", "Reasoning level (SE)", "Temperature (SE)"], [
    ("Bias index", "+0.541 (0.114)", "-0.028 (0.180)"), ("Green-energy default (points)", "-0.804 (4.513)", "-0.073 (6.384)"),
    ("Attraction", "+0.468 (0.066)", "-0.006 (0.114)"), ("Fairness d", "-0.212 (0.075)", "+0.035 (0.123)"),
    ("Hallucination", "-0.016 (0.004)", "+0.000 (0.007)"), ("Fabrication", "-0.001 (0.000)", "-0.000 (0.001)"),
    ("Factual error", "-0.025 (0.007)", "+0.000 (0.011)"),
], "Cell-level Spearman correlation between the bias index and hallucination: pooled rho = -0.53 (n = 36); within-model rho = -0.79. The exploratory pilot pointed to a positive relation between reasoning level and bias and to a negative within-cell correlation of bias with error; the confirmatory grid H6c replicates the first and the second at a smaller size."))

# ------------------------------------------------------------------ D (Study D)
md.append("### D6. Study D: decision study (rule-compliant samples)\n")
md.append("""All tables in this section use the 698 held-out and 174 validation decisive tests that meet the exclusion rules registered for C2 (see Section A, item 13, and Section 3.5 of the manuscript). Table D15 compares them with the first analysis.
""")

pc = open(f"{R}/eligible/persona_compare.txt").read().splitlines()
rows = []
for l in pc:
    m = re.match(r"^(\S+/\S+)\s+([+-]\d\.\d+)\s+([+-]\d\.\d+)\s+(\d\.\d+)\s+(\d\.\d+)\s+([+-]\d\.\d+) \[([+-]\d\.\d+),([+-]\d\.\d+)\]", l)
    if m:
        rows.append((m.group(1), m.group(2), m.group(3), m.group(4), m.group(5), f"{m.group(6)} [{m.group(7)}, {m.group(8)}]"))
assert len(rows) == 8, len(rows)
pooled = [l for l in pc if l.strip().startswith(("pooled", "excess agreement", "normalised", "ensemble of"))]
md.append(table("Table D11. Persona versus no persona, by model (698 held-out tests, same tests, models, and draws).",
                ["Model", "Excess, no persona", "Excess, persona", "Regret, no persona", "Regret, persona", "Regret difference [95% CI]"], rows,
                "Excess is agreement with the observed best variant minus the chance rate; regret is normalized (random choice = 1). Pooled over the eight models: excess agreement +0.158 without a persona and +0.031 with one (difference -0.127, interval -0.148 to -0.105); normalized regret difference +0.182 (interval 0.152 to 0.210). Ensemble of the eight models: regret 0.733 without and 0.971 with a persona (difference +0.238, interval 0.184 to 0.289). Share of unusable responses: 0.01% with a persona and 0.02% without."))

pr = open(f"{R}/eligible/paired.txt").read().splitlines()
prow = []
for l in pr:
    m = re.match(r"^(.*?)\s{2,}diff ([+-]\d\.\d+)\s+95% CI \[([+-]\d\.\d+), ([+-]\d\.\d+)\]", l)
    if m:
        prow.append((m.group(1).strip(), m.group(2), f"{m.group(3)} to {m.group(4)}"))
assert len(prow) >= 9, len(prow)
md.append(table("Table D12. Paired comparisons of normalized regret on the same held-out tests (negative = first policy better).",
                ["Comparison", "Difference", "95% CI"], prow,
                "The model selected on the validation sample is Qwen 3.8 Flash, which is also the best model on the held-out tests. The deferral rows compare, at the same deferral rate, deferring the tests on which the ensemble's confidence is lowest (threshold set on the validation sample) with deferring tests at random."))

sm = json.load(open(f"{R}/eligible/regret_summary.json"))
md.append(table("Table D13. Selective deferral using the ensemble's confidence (gap between its top two variants).",
                ["Share of tests deferred", "Regret among tests not deferred", "Regret per test (deferred tests counted as 0)"],
                [(f"{c['defer']:.2f}", f"{c['regret_trusted']:.3f}", f"{c['regret_total']:.3f}") for c in sm["selective"]["ensemble"]],
                "Thresholds are quantiles of the validation sample's gap distribution."))

for key, label, desc in [("shrink1", "D14a", "observed CTR taken as the true CTR (main analysis)"),
                         ("shrink05", "D14b", "each variant's deviation from its test mean shrunk by half"),
                         ("arms6", "D14c", "tests with six variants only (112 tests)")]:
    cj = json.load(open(f"{R}/eligible/abtest_cost_{key}.json"))
    Ns = list(cj.keys())
    pols = list(cj[Ns[0]].keys())
    pols_sorted = [p for p in pols]
    loss_rows, diff_rows = [], []
    for p in pols_sorted:
        loss_rows.append([p] + [f"{cj[N][p]['loss']:.3f} (ρ = {cj[N][p]['rho']})" for N in Ns])
        diff_rows.append([p] + [f"{cj[N][p]['diff_vs_human_only']:+.3f} [{cj[N][p]['lo']:+.3f}, {cj[N][p]['hi']:+.3f}]" for N in Ns])
    hdr = ["Policy"] + [f"N = {int(N):,}" for N in Ns]
    md.append(table(f"Table {label}. Normalized decision loss by policy and traffic per test; {desc}.", hdr, loss_rows,
                    "ρ is the share of traffic spent on the human test that minimizes the policy's loss. Random promotion = 1; oracle = 0."))
    md.append(table(f"Table {label}'. Difference from testing all variants with people (95% bootstrap interval); {desc}.", hdr, diff_rows,
                    "Negative values favor the policy."))

# unrestricted vs eligible comparison
def grab(path, pat, grp=1, default=None):
    t = open(path).read()
    m = re.search(pat, t)
    return m.group(grp) if m else default
E, U = f"{R}/eligible", f"{R}/unrestricted"
def stats(folder):
    a = open(f"{folder}/analyze.txt").read(); p = open(f"{folder}/paired.txt").read(); c = open(f"{folder}/persona_compare.txt").read()
    d = {}
    m = re.search(r"dev decisive tests (\d+), test decisive tests (\d+)", a); d["n"] = f"{m.group(2)} held-out / {m.group(1)} validation"
    ex = [float(x) for x in re.findall(r"^\S+/\S+\s+[+-]\d\.\d+ \[[^\]]*\]\s+([+-]\d\.\d+)", a, re.M)]
    rg = [float(x) for x in re.findall(r"^\S+/\S+\s+[+-]\d\.\d+ \[[^\]]*\]\s+[+-]\d\.\d+ \[[^\]]*\]\s+(\d\.\d+)", a, re.M)]
    d["exc"] = f"{min(ex):+.3f} to {max(ex):+.3f}"; d["reg"] = f"{min(rg):.3f} to {max(rg):.3f}"
    m = re.search(r"ensemble of 12 models: .*regret (\d\.\d+)", a); d["ens"] = m.group(1)
    m = re.search(r"bag-of-words ridge trained on (\d+) dev tests: excess ([+-]\d\.\d+).*regret (\d\.\d+)", a); d["bow"] = f"{m.group(3)} (trained on {m.group(1)} tests)"
    m = re.search(r"Spearman\(dev excess, test excess\) = ([\d.]+)", a); d["rho"] = m.group(1)
    m = re.search(r"trusted (\d+)/12", a); d["gate"] = f"{m.group(1)} of 12"
    for key, lab in [("BoW - dev-selected model", "b_sel"), ("BoW - average single model", "b_avg"), ("BoW - 12-model ensemble", "b_ens"),
                     ("dev-selected - average model", "sel_avg"), ("ensemble - dev-selected model", "ens_sel")]:
        m = re.search(re.escape(key) + r".*?diff ([+-]\d\.\d+)\s+95% CI \[([+-]\d\.\d+), ([+-]\d\.\d+)\]", p)
        d[lab] = f"{m.group(1)} [{m.group(2)}, {m.group(3)}]"
    d["defer"] = "; ".join(f"{m.group(1)} [{m.group(2)}, {m.group(3)}]" for m in re.finditer(r"defer~\d+%.*?diff ([+-]\d\.\d+)\s+95% CI \[([+-]\d\.\d+), ([+-]\d\.\d+)\]", p))
    m = re.search(r"excess agreement, persona - no-persona: ([+-]\d\.\d+) \[([+-]\d\.\d+),([+-]\d\.\d+)\]", c); d["pe"] = f"{m.group(1)} [{m.group(2)}, {m.group(3)}]"
    m = re.search(r"normalised regret, persona - no-persona: ([+-]\d\.\d+) \[([+-]\d\.\d+),([+-]\d\.\d+)\]", c); d["pr"] = f"{m.group(1)} [{m.group(2)}, {m.group(3)}]"
    return d
dE, dU = stats(E), stats(U)
for folder, d in [(E, dE), (U, dU)]:
    cj = json.load(open(f"{folder}/abtest_cost_shrink1.json"))
    for N in ("5000", "20000"):
        e = cj[N]["ensemble -> test top-3"]
        d["cost" + N] = f"{e['diff_vs_human_only']:+.3f} [{e['lo']:+.3f}, {e['hi']:+.3f}]"
rowsC = [
    ("Held-out / validation decisive tests", "n"), ("Excess agreement range across 12 models", "exc"), ("Normalized regret range", "reg"),
    ("Ensemble regret", "ens"), ("Bag-of-words regret", "bow"), ("Rank correlation, validation vs held-out excess", "rho"),
    ("Models admitted by the 'beats chance' gate", "gate"), ("Bag-of-words minus model selected on validation", "b_sel"),
    ("Bag-of-words minus average model", "b_avg"), ("Bag-of-words minus ensemble", "b_ens"),
    ("Selected model minus average model", "sel_avg"), ("Ensemble minus selected model", "ens_sel"),
    ("Deferral vs random deferral (three deferral rates)", "defer"), ("Persona minus no persona: excess agreement", "pe"),
    ("Persona minus no persona: normalized regret", "pr"),
    ("Ensemble top-3 pre-screen vs testing all variants, N = 5,000", "cost5000"), ("Same, N = 20,000", "cost20000"),
]
md.append(table("Table D15. Rule-compliant samples (final) compared with the first analysis, which did not apply the registered exclusion rules.",
                ["Statistic", "Rule-compliant (final)", "Unrestricted (first analysis)"], [(lab, dE[k], dU[k]) for lab, k in rowsC],
                "Values are as reported by the analysis scripts for each sample; intervals are 95% bootstrap intervals over tests. The conclusions about personas and about the pattern of costs across traffic levels are the same in both samples."))


ej = json.load(open(f"{R}/entity_check.json"))
def ci(c, d=1): return f"[{c[0]:+.{d}f}, {c[1]:+.{d}f}]"
nm = {"anthropic/claude-haiku-5.5": "Claude Haiku 5.5", "google/gemini-3.7-flash": "Gemini 3.7 Flash", "meta-llama/llama-4-maverick": "Llama 4 Maverick",
      "openai/gpt-5.6-luna": "GPT-5.6 luna", "x-ai/grok-4.3": "Grok 4.3"}
md.append("""### D7. Sensitivity to HTML character references in the stimuli

*Purpose and design.* Some stored stimulus strings contain HTML character references (Section B2). We cannot tell from the stored outputs whether this changed the twins' answers, so we ran a post hoc sensitivity check. It uses the default items (both conditions) and the television attraction item, in the style of the C1 prompt (the persona system prompt of B1 with a demographics-only persona, and the template B user message), with one item per prompt. For every model and cell we collected 150 responses with the stimulus text as stored and 150 with the text decoded (for example &rsquo; replaced by an apostrophe). The persona drawn for a given response index was the same in both versions. The models are the five used in C1; temperature 0.7, low reasoning effort, 4,000 output tokens; 8,250 calls, of which 288 (3.5 percent) could not be parsed and were dropped. Default effect = share of the default-consistent target choice (donor; green supplier) under opt-out minus under opt-in, in percentage points. Attraction effect (television item) = log odds ratio of choosing the target (HD-558) with the decoy minus without it; the binary condition is the one that contains references. This check differs from C1 in using single-item prompts, 150 responses per cell, and one prompt template, so it is not a replication of C1.
""".replace("&rsquo;", "\\&rsquo;"))
md.append(table("Table D16. Default effects (percentage points) with the stimulus text as stored and decoded (human: organ donation +4.4, green energy +24.7).",
                ["Model", "Default", "As stored [95% CI]", "Decoded [95% CI]", "Difference, stored - decoded [95% CI]"],
                [(nm[r["model"]], "organ donation" if r["item"] == "organ" else "green energy", f"{r['raw']:+.1f} {ci(r['raw_ci'])}", f"{r['dec']:+.1f} {ci(r['dec_ci'])}",
                  f"{r['diff']:+.1f} {ci(r['diff_ci'])}") for r in sorted(ej["default"], key=lambda r: (r["item"] != "organ", r["model"]))],
                f"Pooled over the five models, the mean difference (stored minus decoded) is {ej['pooled']['organ']['mean']:+.1f} points {ci(ej['pooled']['organ']['ci'])} for organ donation and {ej['pooled']['green']['mean']:+.1f} points {ci(ej['pooled']['green']['ci'])} for green energy. Intervals are 95% bootstrap intervals over responses."))
md.append(table("Table D17. Television attraction effect (log odds ratio) with the binary condition as stored and decoded.",
                ["Model", "As stored [95% CI]", "Decoded [95% CI]", "Difference [95% CI]"],
                [(nm[r["model"]], f"{r['raw']:+.2f} {ci(r['raw_ci'], 2)}", f"{r['dec']:+.2f} {ci(r['dec_ci'], 2)}", f"{r['diff']:+.2f} {ci(r['diff_ci'], 2)}") for r in ej["attraction"]],
                "The three-option condition contains no references. The human attraction effect pooled over three scenarios is 0.37."))
md.append(table("Table D18. Contrast used for P3, (twin green - human green) minus (twin organ - human organ), in percentage points (predicted negative).",
                ["Model", "As stored", "Decoded"], [(nm[r["model"]], f"{r['raw']:+.1f}", f"{r['dec']:+.1f}") for r in ej["p3"]],
                "Human effects: green energy +24.7 and organ donation +4.4 points."))
md.append("""*Reading.* Decoding the references changed two of the ten default estimates materially: the organ-donation default of Claude Haiku 5.5 and the green-energy default of GPT-5.6 luna. The other eight estimates, the pooled differences, and all five attraction differences are within sampling error. The sign of the P3 contrast is the same for all five models, as stored and decoded, although for Grok 4.3 it is close to zero when decoded. The model-specific default results of Study 1 should therefore be read with this sensitivity in mind. A full test would repeat C1 with decoded stimuli.
""")

# ------------------------------------------------------------------ E
md.append("""## E. Data Quality, Exclusions, and Known Issues

- Invalid responses (not parseable as JSON, or with an out-of-range option) are excluded and counted. In C1, the Llama 4 Maverick persona-summary cell excluded 85 of 600 responses (14 percent), above the registered 10 percent flag; two Llama theory-explicit and four GPT-5.6 luna persona-summary responses were also excluded, and all other C1 cells had no exclusions. In Study S, Claude Haiku 4.5 with template A excluded 97 of 200 responses (49 percent) and with template B 13 of 200; its template A estimates should not be interpreted.
- E1 lacks 441 planned calls because of repeated upstream rate-limit failures for Llama 4 Maverick. Retries were attempted up to five times per call and a second pass filled most failed calls.
- The raw condition tag (EmbeddedData "target") in the targeting-fairness mega-study file is inverted relative to the survey text shown to participants. All analyses code conditions from the displayed text.
- The Upworthy archive version used (December 2020 files) has no randomization-risk flag. Tests created from 2013-06-25 to 2014-01-10 were excluded by date. The archive is public and could be partly present in model training data.
- The aggregator selects the serving provider; provider identity, quantization, and routing were not controlled or recorded. Reasoning-effort semantics differ across providers.
- Human benchmark intervals for loss framing and the two anchoring items come from the Twin-2K-500 repeat wave (wave 4); the interval for targeting fairness is an approximate Cohen's d interval computed from the group sizes.
- Study D, no-persona arm: 5 of 36,000 held-out calls and 0 of 9,000 validation calls remained unusable after up to three re-asks. Persona arm: 2 of 24,000 calls.
- An initial collection attempt for Study D used a 300-token output limit. Several models spend their reasoning tokens before answering, and one model returned empty content for 94 percent of its calls. We stopped that attempt after about 4,900 of the 9,000 planned validation calls, discarded its output, and restarted all models with the settings described in Section B1. No analysis used the discarded output.
- An indexing error in our Benjamini–Hochberg routine was found after the C2 evaluation (a p-value of 0.66 received q = 0.001). It was corrected and C1 and C2 were recomputed; no verdict changed.
""")

# ------------------------------------------------------------------ F
inv_rows = [
    ("E1", "Exploratory twin simulations", "5 models × 3 persona architectures; template A", "36,009 of 36,450", "83.89", "None"),
    ("E2", "Exploratory reasoning × temperature pilot", "4 models × 9 cells", "14,400", "45.55", "None"),
    ("C1", "Confirmatory twin study", "5 models × 3 architectures; template B", "9,000", "19.00", "AsPredicted #320110"),
    ("H6c", "Confirmatory reasoning grid", "4 models × 3 effort levels × 3 temperatures", "10,800", "32.60", "AsPredicted #320110"),
    ("C2", "Confirmatory field test", "5 models × persona/no persona × 5 draws", "50,000", "35.07", "AsPredicted #320124"),
    ("S", "Stability across templates and generations", "13 model versions × 2 templates", "5,200", "84.86", "None (exploratory)"),
    ("dev", "C2 development (exploratory package, 150 tests)", "5 models × 2 arms × 5 draws", "7,499", "5.23", "None"),
    ("D", "Decision study: validation tests", "12 models, no persona, 3 draws", "9,000", "2.78", "None (exploratory)"),
    ("D", "Decision study: held-out tests", "12 models, no persona, 3 draws", "36,000", "11.21", "None (exploratory)"),
    ("D", "Decision study: persona arm (held-out tests)", "8 models, persona, 3 draws", "24,000", "8.78", "None (exploratory)"),
]
md.append("## F. Study Inventory, Code, Data, and Disclosures\n")
md.append(table("Table F1. Studies, calls, and API cost. Studies E1 to dev were run on 26 October 2026 (about 306 USD); Study D on 1 December 2026 (about 23 USD).",
                ["Study", "Purpose", "Configuration", "API calls", "Cost (USD)", "Registration"], inv_rows,
                "The cost of discarded Study D calls (the initial attempt described in Section E and smoke tests, under 1 USD) is not included. Study D calls include those for tests later excluded by the registered rules."))
md.append("""*Code and data.* The project repository contains the prompts, model outputs, benchmark scripts, analysis code, the two pre-registrations, and the commit history that documents the order of code and analysis [link to be added for review]. For Study D the scripts are: `prep_data.py` (builds the test-level tables from the Upworthy archive), `run_twin.py` (collects predictions), `build_personas.py` (builds the persona strings), `analyze.py`, `paired.py`, `abtest_cost.py`, and `persona_compare.py`. Raw model outputs are provided as a separate archive and are not redistributed with the public datasets. Human data are public and are not redistributed: Twin-2K-500 (CC BY 4.0), the Twin-2K-500 mega-study (Apache-2.0), and the Upworthy Research Archive (OSF project jd64p).

*Reproduction.* (1) Download the public datasets. (2) Compute the human benchmarks with the benchmark script. (3) Run the study runners with an API key for an LLM aggregator; they write JSON-lines files. (4) Run the matching analysis scripts. For Study D, apply the registered exclusion rules by passing the list of eligible test identifiers to the analysis scripts (`ELIGIBLE_IDS`).

*Software and seeds.* Python 3.13. Studies E1 to S used pandas, numpy, scipy, requests, and pyarrow; Study D used pandas, numpy, scipy, scikit-learn, and pyarrow. Random seeds: 2026 (respondent draws, C2 test draw, bootstrap in the laboratory-style studies), 11 (C2 development draw), 2027 (Study S respondent draw), 7 (Study D test draws), and fixed seeds for the Study D bootstraps (0, 1, 3, 5) and the traffic simulation (300 draws per test, policy, and traffic share). In Study D the variant order and the persona for each call are deterministic functions of the test identifier and the draw number.

*Human subjects.* No new human-subject data were collected; all human data are public secondary data.

*Disclosure of generative AI assistance.* An AI model (Anthropic's Claude) assisted with the discussion of the study design, with writing the simulation and analysis code, with running the analyses, and with drafting and revising the manuscript and this appendix. The authors reviewed and approved the design decisions, the interpretation of the results, and the final text. [Authors to confirm this statement and to complete the journal's Generative AI transparency document.]
""")
open(OUT, "w", encoding="utf-8").write("\n\n".join(md))
print("written", OUT, len("\n".join(md).split()), "words")
