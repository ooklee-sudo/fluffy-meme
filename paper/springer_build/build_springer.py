"""Build the manuscript in the Springer (LNCS/SIST proceedings) Word template.

Usage: python3 -I build_springer.py <Springer-Template.docx> <manuscript.md> <out.docx>

* body text, headings, table captions and references use the template's own paragraph styles;
* author-year citations are converted to numeric [n] citations in order of first appearance;
* the reference list is written in Springer (LNCS) style.
"""
import re, sys, copy
import docx
from docx.shared import Pt, Inches, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

TPL, MD, OUT = sys.argv[1:4]

# ------------------------------------------------------------------ references (LNCS style)
REFS = {
 "aher2023": "Aher, G.V., Arriaga, R.I., Kalai, A.T.: Using large language models to simulate multiple humans and replicate human subject studies. In: Proceedings of the 40th International Conference on Machine Learning, PMLR, vol. 202, pp. 337–371 (2023)",
 "argyle2023": "Argyle, L.P., Busby, E.C., Fulda, N., Gubler, J.R., Rytting, C., Wingate, D.: Out of one, many: using language models to simulate human samples. Polit. Anal. 31(3), 337–351 (2023)",
 "benjamini1995": "Benjamini, Y., Hochberg, Y.: Controlling the false discovery rate: a practical and powerful approach to multiple testing. J. R. Stat. Soc. Ser. B 57(1), 289–300 (1995)",
 "binz2025": "Binz, M., Akata, E., Bethge, M., Brändle, F., Callaway, F., Coda-Forno, J., Dayan, P., Demircan, C., Eckstein, M.K., Éltető, N., Griffiths, T.L., Haridi, S., Jagadish, A.K., Ji-An, L., Kipnis, A., Kumar, S., Ludwig, T., Mathony, M., Mattar, M., Modirshanechi, A., Nath, S.S., Peterson, J.C., Rmus, M., Russek, E.M., Saanum, T., Schubert, J.A., Schulze Buschoff, L.M., Singhi, N., Sui, X., Thalmann, M., Theis, F.J., Truong, V., Udandarao, V., Voudouris, K., Wilson, R., Witte, K., Wu, S., Wulff, D.U., Xiong, H., Schulz, E.: A foundation model to predict and capture human cognition. Nature 644, 1002–1009 (2025)",
 "carlini2021": "Carlini, N., Tramèr, F., Wallace, E., Jagielski, M., Herbert-Voss, A., Lee, K., Roberts, A., Brown, T., Song, D., Erlingsson, Ú., Oprea, A., Raffel, C.: Extracting training data from large language models. In: 30th USENIX Security Symposium, pp. 2633–2650. USENIX Association, Berkeley (2021)",
 "carlini2023": "Carlini, N., Ippolito, D., Jagielski, M., Lee, K., Tramèr, F., Zhang, C.: Quantifying memorization across neural language models. In: International Conference on Learning Representations (2023)",
 "cronbach1955": "Cronbach, L.J., Meehl, P.E.: Construct validity in psychological tests. Psychol. Bull. 52(4), 281–302 (1955). https://doi.org/10.1037/h0040957",
 "gregor2006": "Gregor, S.: The nature of theory in information systems. MIS Q. 30(3), 611–642 (2006)",
 "gregorhevner2013": "Gregor, S., Hevner, A.R.: Positioning and presenting design science research for maximum impact. MIS Q. 37(2), 337–355 (2013)",
 "guth1982": "Güth, W., Schmittberger, R., Schwarze, B.: An experimental analysis of ultimatum bargaining. J. Econ. Behav. Organ. 3(4), 367–388 (1982)",
 "hevner2004": "Hevner, A.R., March, S.T., Park, J., Ram, S.: Design science in information systems research. MIS Q. 28(1), 75–105 (2004)",
 "horton2023": "Horton, J.J., Filippas, A., Manning, B.S.: Large language models as simulated economic agents: what can we learn from homo silicus? NBER Working Paper 31122, National Bureau of Economic Research, Cambridge (2023)",
 "howard1966": "Howard, R.A.: Information value theory. IEEE Trans. Syst. Sci. Cybern. 2(1), 22–26 (1966)",
 "huber1982": "Huber, J., Payne, J.W., Puto, C.: Adding asymmetrically dominated alternatives: violations of regularity and the similarity hypothesis. J. Consum. Res. 9(1), 90–98 (1982)",
 "hullman2026": "Hullman, J., Broska, D., Sun, H., Shaw, A.: This human study did not involve human subjects: validating LLM simulations as behavioral evidence. arXiv:2602.15785 (2026)",
 "jachimowicz2019": "Jachimowicz, J.M., Duncan, S., Weber, E.U., Johnson, E.J.: When and why defaults influence decisions: a meta-analysis of default effects. Behav. Public Policy 3(2), 159–186 (2019)",
 "kahneman1979": "Kahneman, D., Tversky, A.: Prospect theory: an analysis of decision under risk. Econometrica 47(2), 263–291 (1979)",
 "kohavi2020": "Kohavi, R., Tang, D., Xu, Y.: Trustworthy Online Controlled Experiments: A Practical Guide to A/B Testing. Cambridge University Press, Cambridge (2020). https://doi.org/10.1017/9781108653985",
 "lieder2020": "Lieder, F., Griffiths, T.L.: Resource-rational analysis: understanding human cognition as the optimal use of limited computational resources. Behav. Brain Sci. 43, e1 (2020)",
 "maiorano2026": "Maiorano, A.C.: Do synthetic personas predict real audience response? A headline-ranking study with a generic-reader baseline. arXiv:2609.25010 (2026)",
 "matias2021": "Matias, J.N., Munger, K., Aubin Le Quere, M., Ebersole, C.: The Upworthy Research Archive, a time series of 32,487 experiments in U.S. media. Sci. Data 8, 195 (2021)",
 "peng2026": "Peng, T., Gui, G., Brucks, M., Merlau, D.J., Fan, G.J., Ben Sliman, M., Johnson, E.J., Althenayyan, A., Bellezza, S., Donati, D., Fong, H., Friedman, E., Guevara, A., Hussein, M., Jerath, K., Kogut, B., Kumar, A., Lane, K., Li, H., Morwitz, V., Netzer, O., Perkowski, P., Toubia, O.: Digital twins as funhouse mirrors: five key distortions. arXiv:2509.19088 (2026)",
 "persson2026": "Persson, J., Schultzberg, M., Ankargren, S.: Statistical foundations of LLM-based A/B testing: a surrogacy framework for human causal inference. arXiv:2606.17165 (2026)",
 "prentice1989": "Prentice, R.L.: Surrogate endpoints in clinical trials: definition and operational criteria. Stat. Med. 8(4), 431–440 (1989). https://doi.org/10.1002/sim.4780080407",
 "raiffa1961": "Raiffa, H., Schlaifer, R.: Applied Statistical Decision Theory. Division of Research, Graduate School of Business Administration, Harvard University, Boston (1961)",
 "sechrest1963": "Sechrest, L.: Incremental validity: a recommendation. Educ. Psychol. Meas. 23(1), 153–158 (1963). https://doi.org/10.1177/001316446302300113",
 "toubia2025": "Toubia, O., Gui, G.Z., Peng, T., Merlau, D.J., Li, A., Chen, H.: Database report: Twin-2K-500: a data set for building digital twins of over 2,000 people based on their answers to over 500 questions. Mark. Sci. 44(6), 1446–1455 (2025). https://doi.org/10.1287/mksc.2025.0262",
 "tversky1974": "Tversky, A., Kahneman, D.: Judgment under uncertainty: heuristics and biases. Science 185(4157), 1124–1131 (1974)",
 "wang2026": "Wang, S., Hunt, K., Tang, S., Joseph, K.: When can LLM digital twins reduce human measurement? From behavioral fidelity to statistical substitutability. arXiv:2609.07987 (2026)",
}
# lookup: normalised "author-form year" -> key(s)
FORMS = {
 "aher et al 2023": ["aher2023"], "argyle et al 2023": ["argyle2023"], "benjamini & hochberg 1995": ["benjamini1995"],
 "binz et al 2025": ["binz2025"], "carlini et al 2021": ["carlini2021"], "carlini et al 2023": ["carlini2023"],
 "cronbach & meehl 1955": ["cronbach1955"], "gregor 2006": ["gregor2006"], "gregor & hevner 2013": ["gregorhevner2013"],
 "güth et al 1982": ["guth1982"], "hevner et al 2004": ["hevner2004"], "horton et al 2023": ["horton2023"],
 "howard 1966": ["howard1966"], "huber et al 1982": ["huber1982"], "hullman et al 2026": ["hullman2026"],
 "jachimowicz et al 2019": ["jachimowicz2019"], "kahneman & tversky 1979": ["kahneman1979"], "kohavi et al 2020": ["kohavi2020"],
 "lieder & griffiths 2020": ["lieder2020"], "maiorano 2026": ["maiorano2026"], "matias et al 2021": ["matias2021"],
 "peng et al 2026": ["peng2026"], "persson et al 2026": ["persson2026"], "prentice 1989": ["prentice1989"],
 "raiffa & schlaifer 1961": ["raiffa1961"], "sechrest 1963": ["sechrest1963"], "toubia et al 2025": ["toubia2025"],
 "tversky & kahneman 1974": ["tversky1974"], "wang et al 2026": ["wang2026"],
}
ORDER = []   # keys in order of first citation


def num(key):
    if key not in ORDER:
        ORDER.append(key)
    return ORDER.index(key) + 1


def norm(name, year):
    return (name.replace(" and ", " & ").replace(".", "").replace(",", "").strip() + " " + year).lower()


CIT = re.compile(
    r"\((?P<par>[^()]*\d{4}[^()]*)\)"
    r"|(?P<nar>[A-ZÜ][A-Za-zü\-]+(?: and [A-ZÜ][A-Za-zü\-]+| et al\.)) \((?P<yr>\d{4})\)")


def convert_citations(text):
    def one(m):
        if m.group("nar"):
            ks = FORMS.get(norm(m.group("nar"), m.group("yr")))
            if not ks: return m.group(0)
            return f"{m.group('nar')} [{', '.join(str(num(k)) for k in ks)}]"
        keys = []
        for part in m.group("par").split("; "):
            mm = re.match(r"^(.+?), (\d{4}(?:, \d{4})*)$", part.strip())
            if not mm: return m.group(0)
            for y in mm.group(2).split(", "):
                ks = FORMS.get(norm(mm.group(1), y))
                if not ks: return m.group(0)
                keys += ks
        ns = sorted({num(k) for k in keys})
        return "[" + ", ".join(map(str, ns)) + "]"
    return CIT.sub(one, text)


# ------------------------------------------------------------------ helpers
SMALL = {"a", "an", "the", "and", "or", "but", "nor", "of", "in", "on", "at", "to", "for", "with", "by", "from", "as", "versus", "vs", "than", "against", "over", "into", "per"}


def title_case(s):
    words = s.split(" ")
    out = []
    for i, w in enumerate(words):
        prev = words[i - 1] if i else ""
        first = i == 0 or prev.endswith(":")
        parts = w.split("-")
        np_ = []
        for p in parts:
            if p.lower() in SMALL and not first: np_.append(p.lower())
            elif p.isupper() or any(c.isupper() for c in p[1:]): np_.append(p)      # acronyms and mixed case
            else: np_.append(p[:1].upper() + p[1:])
        out.append("-".join(np_))
    return " ".join(out)


def add_runs(par, text, size=None):
    text = text.replace("\\&", "&")
    pos = 0
    for m in re.finditer(r"\*\*(.+?)\*\*|\*(.+?)\*", text):
        if m.start() > pos: _r(par, text[pos:m.start()], size=size)
        if m.group(1) is not None: _r(par, m.group(1), bold=True, size=size)
        else: _r(par, m.group(2), italic=True, size=size)
        pos = m.end()
    if pos < len(text): _r(par, text[pos:], size=size)


def _r(par, t, bold=None, italic=None, size=None):
    r = par.add_run(t)
    if bold: r.bold = True
    if italic: r.italic = True
    if size: r.font.size = Pt(size)
    return r


def set_borders(cell, top=None, bottom=None):
    tcPr = cell._tc.get_or_add_tcPr()
    b = OxmlElement("w:tcBorders")
    for edge, sz in (("top", top), ("bottom", bottom)):
        if sz:
            e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(sz)); e.set(qn("w:space"), "0"); e.set(qn("w:color"), "000000"); b.append(e)
    tcPr.append(b)


def add_table(doc, rows):
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    t = doc.add_table(rows=len(rows), cols=ncol)
    t.alignment = 1
    t.autofit = False
    width = 4.8  # inches, text width of the template (122 mm)
    lens = [max(min(len(r[c]), 60) for r in rows) + 6 for c in range(ncol)]
    tot = sum(lens)
    ws = [max(width * l / tot, 0.45) for l in lens]
    k = width / sum(ws); ws = [w * k for w in ws]
    for i, r in enumerate(rows):
        for c in range(ncol):
            cell = t.cell(i, c); cell.width = Inches(ws[c])
            p = cell.paragraphs[0]; p.style = doc.styles["Normal"]
            p.paragraph_format.first_line_indent = Pt(0); p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_after = Pt(0)
            txt = r[c].replace("**", "")
            add_runs(p, txt, size=8.5)
            if i == 0:
                for run in p.runs: run.bold = True
            set_borders(cell, top=12 if i == 0 else None, bottom=6 if i == 0 else (12 if i == len(rows) - 1 else None))
    return t


# ------------------------------------------------------------------ read source
src = open(MD, encoding="utf-8").read()
src = re.sub(r"^---\n.*?\n---\n", "", src, flags=re.S)
body = src[src.index("## 1. Introduction"):src.index("## References")]
body = body.replace("\n\n## Disclosure", "\n\n## Disclosure")
body = convert_citations(body)

ABSTRACT = ("Digital platforms are starting to use LLM-based synthetic agents (“digital twins”) to pre-screen experimental designs, "
            "yet agreement with human averages cannot show whether a twin adds anything that a cheaper instrument would not. "
            "We treat the twin as an evidence instrument and ask whether it ranks alternatives correctly, sizes effects correctly, "
            "and improves decisions over inexpensive baselines once the cost of human testing is counted. "
            "In three pre-registered studies and a decision study of 698 held-out headline A/B tests with twelve model versions, "
            "twins ranked cue-based effects better than chance but compressed magnitudes, default effects reversed with paradigm familiarity, "
            "demographic personas pushed accuracy toward chance, and twins did not detectably outperform a bag-of-words baseline. "
            "We derive six design principles for synthetic evidence.")
nw = len(ABSTRACT.split())
assert 70 <= nw <= 150, nw
KEYWORDS = "synthetic agents; digital twins; large language models; online experimentation; incremental validity"

# ------------------------------------------------------------------ build document from the template
doc = docx.Document(TPL)
bodyel = doc.element.body
for child in list(bodyel):
    if child.tag != qn("w:sectPr"):
        bodyel.remove(child)


def P(style, text="", **kw):
    p = doc.add_paragraph(style=style)
    if text: add_runs(p, text, **kw)
    return p


P("title", "When Are LLM Digital Twins Worth Trusting? Incremental Validity and Decision Rules for Synthetic Evidence in Online Experimentation")
pau = P("author")
for txt, sup in (("[First Author]", False), ("1", True), ("*, [Second Author]", False), ("2", True)):
    r = pau.add_run(txt)
    if sup: r.font.superscript = True
P("authorinfo", "1 [Institute or University], [City, State if applicable], [Country]\n2 [Institute or University], [City, State if applicable], [Country]")
P("email", "[corresponding.author@email]*, [second.author@email]\n* Corresponding author")
pa = P("abstract"); _r(pa, "Abstract. ", bold=True); add_runs(pa, ABSTRACT)
pk = P("abstract"); _r(pk, "Keywords: ", bold=True); add_runs(pk, KEYWORDS)
pa.paragraph_format.left_indent = pk.paragraph_format.left_indent = Pt(28); pa.paragraph_format.right_indent = pk.paragraph_format.right_indent = Pt(28)

lines = body.split("\n")
i = 0
first_after_heading = True
table_no_seen = 0
while i < len(lines):
    ln = lines[i]
    if not ln.strip():
        i += 1; continue
    m = re.match(r"^## (\d+)\. (.*)$", ln)
    if m:
        P("heading1", f"{m.group(1)}   {title_case(m.group(2))}"); first_after_heading = True; i += 1; continue
    m = re.match(r"^### (\d+\.\d+) (.*)$", ln)
    if m:
        P("heading2", f"{m.group(1)}   {title_case(m.group(2))}"); first_after_heading = True; i += 1; continue
    m = re.match(r"^## (Disclosure of Generative AI Assistance|Data and Code Availability)$", ln)
    if m:
        label = {"Disclosure of Generative AI Assistance": "Disclosure of Generative AI Assistance.", "Data and Code Availability": "Data and Code Availability."}[m.group(1)]
        j = i + 1
        while not lines[j].strip(): j += 1
        p = P("p1a"); _r(p, label + " ", bold=True); add_runs(p, lines[j]); i = j + 1; first_after_heading = False; continue
    m = re.match(r"^\*\*Table (\d+)\.\*\* (.*)$", ln)
    if m:
        p = P("table title"); _r(p, f"Table {m.group(1)}.  ", bold=True); add_runs(p, m.group(2))
        j = i + 1
        while not lines[j].startswith("|"): j += 1
        rows = []
        while j < len(lines) and lines[j].startswith("|"):
            cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in cells): rows.append(cells)
            j += 1
        add_table(doc, rows)
        i = j; first_after_heading = False; continue
    if ln.startswith("*Notes.*"):
        P("figure legend", ln); i += 1; first_after_heading = False; continue
    # ordinary paragraph
    P("p1a" if first_after_heading else "Normal", ln)
    first_after_heading = False
    i += 1

# acknowledgments-style unnumbered labels done above; references
P("heading1", "References")
for n, key in enumerate(ORDER, 1):
    p = P("reference"); add_runs(p, f"{n}.\t{REFS[key]}")
missing = [k for k in REFS if k not in ORDER]
doc.save(OUT)
print(f"saved {OUT}: abstract {nw} words; {len(ORDER)} references cited; uncited in text: {missing}")
