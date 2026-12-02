"""Build the TMIS manuscript in the ACM Word submission template.

Usage: python3 -I build_acm.py <acm_template.docx> <tmis_manuscript.md> <refs.bib> <out.docx>

* every paragraph uses the template's own paragraph styles (Head1/Head2 are auto-numbered by the template);
* [@key; @key] citations become numeric [n] citations; the reference list is sorted alphabetically so that the
  automatic numbering of the template's Bib_entry style matches the citations;
* figures get alt text; tables use the template's booktabs-like cell borders.
"""
import re, sys, os
import docx
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

TPL, MD, BIB, OUT = sys.argv[1:5]
BASE = os.path.dirname(os.path.abspath(MD))

# ------------------------------------------------------------------ bibliography
def parse_bib(path):
    txt = open(path, encoding="utf-8").read()
    entries = {}
    for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}?(?=\n@|\Z)", txt, re.S):
        typ, key, body = m.group(1).lower(), m.group(2).strip(), m.group(3)
        f = {}
        for fm in re.finditer(r"(\w+)\s*=\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\"[^\"]*\"|\w+)\s*,?", body):
            v = fm.group(2).strip()
            if v[0] in "{\"": v = v[1:-1]
            f[fm.group(1).lower()] = v
        entries[key] = (typ, f)
    return entries

MONTH = {"jan": "January", "feb": "February", "mar": "March", "apr": "April", "may": "May", "jun": "June", "jul": "July",
         "aug": "August", "sep": "September", "oct": "October", "nov": "November", "dec": "December"}

def clean(s):
    s = re.sub(r"[{}]", "", s)
    return s.replace("``", "“").replace("''", "”").replace("--", "–").replace("\\&", "&").strip()

def authors_acm(a):
    parts = [p.strip() for p in a.split(" and ")]
    et = False
    if parts and parts[-1] == "others":
        parts = parts[:-1]; et = True
    names = []
    for p in parts:
        if "," in p:
            last, first = [x.strip() for x in p.split(",", 1)]
            names.append(f"{first} {last}")
        else:
            names.append(p)
    names = [clean(n) for n in names]
    if et: return ", ".join(names) + ", et al."
    if len(names) == 1: return names[0]
    if len(names) == 2: return f"{names[0]} and {names[1]}"
    return ", ".join(names[:-1]) + f", and {names[-1]}"

def surname_key(a):
    first = a.split(" and ")[0]
    return clean(first.split(",")[0]).lower(), a

def ref_runs(typ, f):
    """Return a list of (text, italic) runs in ACM reference format."""
    au = authors_acm(f["author"]); yr = f.get("year", "")
    title = clean(f.get("title", ""))
    au_dot = au if au.endswith(".") else au + "."
    runs = [(f"{au_dot} {yr}. {title}. ", False)]
    doi = f.get("doi")
    if typ == "article" and "eprint" in f:
        runs.append((f"arXiv:{f['eprint']}. Retrieved from https://arxiv.org/abs/{f['eprint']}", False))
        return runs
    if typ == "article":
        runs.append((clean(f["journal"]), True))
        vol = f.get("volume"); num = f.get("number")
        tail = ""
        if vol: tail += f" {vol}"
        if num: tail += f", {num}"
        mon = MONTH.get(f.get("month", "").lower()[:3], "")
        tail += f" ({mon + ' ' if mon else ''}{yr})"
        if f.get("pages"): tail += f", {clean(f['pages'])}"
        if f.get("note"): tail += f", {clean(f['note'])}"
        tail += "."
        runs.append((tail, False))
    elif typ == "inproceedings":
        runs.append(("In ", False)); runs.append((clean(f["booktitle"]), True))
        tail = ""
        if f.get("address"): tail += f", {clean(f['address'])}"
        if f.get("pages"): tail += f", {clean(f['pages'])}"
        runs.append((tail + ".", False))
        if f.get("eprint"): runs.append((f" arXiv:{f['eprint']}.", False))
    elif typ == "book":
        runs = [(f"{au_dot} {yr}. ", False), (title, True), (f". {clean(f.get('publisher',''))}, {clean(f.get('address',''))}.", False)]
    if doi: runs.append((f" https://doi.org/{doi}", False))
    return runs

bib = parse_bib(BIB)

# ------------------------------------------------------------------ source text and citations
src = open(MD, encoding="utf-8").read()
cited = []
for m in re.finditer(r"\[@([^\]]+)\]", src):
    for k in re.split(r";\s*@?", m.group(1).replace("@", "", 0)):
        k = k.strip().lstrip("@")
        if k and k not in cited: cited.append(k)
missing = [k for k in cited if k not in bib]
assert not missing, missing
order = sorted(cited, key=lambda k: surname_key(bib[k][1]["author"]) + (bib[k][1].get("year", ""),))
NUM = {k: i + 1 for i, k in enumerate(order)}

def cite_sub(text):
    def one(m):
        keys = [k.strip().lstrip("@") for k in re.split(r";\s*", m.group(1))]
        return "[" + ", ".join(str(n) for n in sorted(NUM[k] for k in keys)) + "]"
    return re.sub(r"\[@([^\]]+)\]", one, text)

# ------------------------------------------------------------------ helpers
doc = docx.Document(TPL)
body = doc.element.body
for child in list(body):
    if child.tag != qn("w:sectPr"):
        body.remove(child)

def add_runs(par, text, size=None, bold_all=False):
    text = text.replace("\\&", "&")
    pos = 0
    for m in re.finditer(r"\*\*(.+?)\*\*|\*(.+?)\*", text):
        if m.start() > pos: _r(par, text[pos:m.start()], size=size, bold=bold_all or None)
        if m.group(1) is not None: _r(par, m.group(1), bold=True, size=size)
        else: _r(par, m.group(2), italic=True, size=size, bold=bold_all or None)
        pos = m.end()
    if pos < len(text): _r(par, text[pos:], size=size, bold=bold_all or None)

def _r(par, t, bold=None, italic=None, size=None):
    r = par.add_run(t)
    if bold: r.bold = True
    if italic: r.italic = True
    if size: r.font.size = Pt(size)
    return r

def P(style, text="", **kw):
    p = doc.add_paragraph(style=style)
    if text: add_runs(p, cite_sub(text), **kw)
    return p

def set_borders(cell, top=None, bottom=None):
    tcPr = cell._tc.get_or_add_tcPr()
    b = OxmlElement("w:tcBorders")
    for edge, sz in (("top", top), ("bottom", bottom)):
        if sz:
            e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(sz)); e.set(qn("w:space"), "0"); e.set(qn("w:color"), "auto"); b.append(e)
    tcPr.append(b)

def add_table(rows):
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    t = doc.add_table(rows=len(rows), cols=ncol)
    t.style = doc.styles["Table Grid"]
    t.alignment = 1
    t.autofit = False
    width = 6.0
    lens = [max(min(len(r[c]), 34) for r in rows) + 4 for c in range(ncol)]
    tot = sum(lens); ws = [width * l / tot for l in lens]
    for i, r in enumerate(rows):
        for c in range(ncol):
            cell = t.cell(i, c); cell.width = Inches(ws[c])
            p = cell.paragraphs[0]; p.style = doc.styles["TableCell"]
            p.paragraph_format.first_line_indent = Pt(0)
            add_runs(p, r[c], bold_all=(i == 0))
            set_borders(cell, top=4 if i == 0 else None, bottom=4 if i in (0, len(rows) - 1) else None)
    # repeat header row on each page (accessibility, as the template asks)
    trPr = t.rows[0]._tr.get_or_add_trPr(); h = OxmlElement("w:tblHeader"); h.set(qn("w:val"), "true"); trPr.append(h)
    return t

def add_figure(path, caption, alt):
    p = doc.add_paragraph(style="Image")
    run = p.add_run()
    run.add_picture(os.path.join(BASE, path), width=Inches(5.9))
    for el in p._p.iter():
        if el.tag.endswith("}docPr"):
            el.set("descr", alt); el.set("title", caption.split(":")[0])
    P("FigureCaption", caption)

# ------------------------------------------------------------------ front matter
TITLE = "Asking Changes the Answer: Non-Classical Judgment in Large Language Model Code Review"
SHORT = "Elicitation Sensitivity in LLM Code Review"
ABSTRACT = ("Software organizations increasingly rely on large language models (LLMs) to review code, and the pipelines that consume their verdicts "
            "usually treat those verdicts as coherent judgments. We test this assumption in three studies that use up to five model configurations, "
            "120 benchmark programs with known correctness, and 60 pull requests reviewed in free text. We introduce elicitation sensitivity, the share "
            "of variance in verdicts that stems from how a judgment is elicited rather than from the object being judged or the model doing the judging. "
            "For short programs, logically equivalent ways of asking for approval, together with their interaction with the model, explained roughly nine "
            "times as much variance as the choice of model. Asked whether code was correct, three models rejected 36% to 54% of correct programs, and in "
            "free-text review, approval of clean pull requests ranged from 0% to 27%. Asking a reviewer to list bugs before reaching a decision lowered "
            "approval by as much as 36 percentage points for short programs and 27 points for clean pull requests. This interference effect, which also "
            "appeared for a reasoning model, is ruled out by classical probability but is consistent with quantum-probability models of judgment. A "
            "violation of the law of total probability that we observed with short programs did not replicate in free-text review, and every effect varied "
            "in size from one model to another. We argue that the reliability of a model-based decision aid is a joint property of the model and of the "
            "pipeline that queries it, and we offer design guidelines for evaluating and deploying LLM reviewers.")
CCS = ["Information systems → Decision support systems", "Computing methodologies → Natural language processing",
       "Software and its engineering → Software creation and management"]
KEYS = "large language models, code review, decision support, elicitation sensitivity, measurement, quantum cognition"

P("Title_document", TITLE)
P("Short Title", SHORT)
P("Authors", "Ook Lee*")
P("Affiliation", "Department of Information System, Hanyang University, Seoul, Korea, ooklee@hanyang.ac.kr")
P("Authors", "Fengkun Jin")
P("Affiliation", "Department of Information System, Hanyang University, Seoul, Korea, kimbonggeoun@gmail.com")
P("Abstract", ABSTRACT)
pc = doc.add_paragraph(style="CCSDescription")
pc.add_run("CCS CONCEPTS ")
for c in CCS: pc.add_run("• " + c + " ")
pk = doc.add_paragraph(style="KeyWords"); r = pk.add_run("Additional Keywords and Phrases: "); r.bold = True; pk.add_run(KEYS)
P("ACMRefHead", "ACM Reference Format:")
P("ACMRef", f"Ook Lee and Fengkun Jin. 2026. {TITLE}. ACM Trans. Manag. Inf. Syst. (2026). Manuscript submitted for review.")

# ------------------------------------------------------------------ body
lines = src.split("\n")
i = 0
after_heading = False
ackshown = False
while i < len(lines):
    ln = lines[i].rstrip()
    if not ln.strip():
        i += 1; continue
    if ln.startswith("# Appendix "):
        m = re.match(r"# Appendix ([A-Z]): (.*)", ln)
        P("AppendixH1", f"{m.group(1)}  {m.group(2)}"); after_heading = True; i += 1; continue
    if ln.startswith("### "):
        P("Head3", ln[4:]); after_heading = True; i += 1; continue
    if ln.startswith("## "):
        P("Head2", ln[3:]); after_heading = True; i += 1; continue
    if ln.startswith("# "):
        P("Head1", ln[2:]); after_heading = True; i += 1; continue
    if ln.startswith("FIGURE|"):
        _, path, cap, alt = ln.split("|", 3)
        add_figure(path, cap, alt); after_heading = False; i += 1; continue
    if ln.startswith("TABLE|"):
        P("TableCaption", ln[6:])
        rows = []; i += 1
        while i < len(lines) and " | " in lines[i] and not lines[i].startswith("NOTE|"):
            rows.append([c.strip() for c in lines[i].split(" | ")]); i += 1
        add_table(rows)
        if i < len(lines) and lines[i].startswith("NOTE|"):
            P("TableFootnote", lines[i][5:]); i += 1
        after_heading = False; continue
    if ln.startswith("ACK|"):
        # acknowledgments are placed before the references
        P("AckHead", "ACKNOWLEDGMENTS"); P("AckPara", ln[4:]); i += 1; ackshown = True; continue
    P("PostHeadPara" if after_heading else "Para", ln)
    after_heading = False
    i += 1

# ------------------------------------------------------------------ references
P("ReferenceHead", "REFERENCES")
# the template inserts the list after the appendices only in the sample; here references precede them, so move them
ref_pars = []
for key in order:
    typ, f = bib[key]
    p = doc.add_paragraph(style="Bib_entry")
    for text, ital in ref_runs(typ, f):
        r = p.add_run(text)
        if ital: r.italic = True
    ref_pars.append(p)
# move the REFERENCES block (heading + entries) before the first appendix heading
heads = [p for p in doc.paragraphs if p.style.name == "AppendixH1"]
if heads:
    anchor = heads[0]._p
    block = [p for p in doc.paragraphs if p.style.name == "ReferenceHead"][-1]._p
    seq = [block] + [p._p for p in ref_pars]
    for el in seq:
        anchor.addprevious(el)

cp = doc.core_properties
cp.title = TITLE; cp.author = "Ook Lee; Fengkun Jin"; cp.language = "en-US"
doc.save(OUT)
print(f"saved {OUT}: {len(order)} references; keys cited: {len(cited)}")
