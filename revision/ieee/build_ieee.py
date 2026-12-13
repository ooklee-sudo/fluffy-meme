"""Build the manuscript in the IEEE Transactions Word template.

Reads revision/manuscript/manuscript.md (light markup, see build_manuscript.js) and
revision/manuscript/references.js, and writes revision/ieee/manuscript_ieee.docx using the
template's own package: styles (Title, Authors, Abstract, IndexTerms, Heading1/2, Text,
Equation, FigureCaption, TableTitle, ReferenceHead), header, first-page footnote, numbering
([n] reference list), and the one-column title block followed by two-column body.

Display equations are written as native Word equations (OMML). Wide tables and the
two-panel figure span both columns through continuous section breaks.

Usage: python revision/ieee/build_ieee.py
"""
import html
import os
import re
import shutil
import struct
import subprocess
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
MS = os.path.join(HERE, "..", "manuscript")
FIG = os.path.join(HERE, "..", "figures")
TEMPLATE = os.path.join(HERE, "ieee_transactions_template.docx")
OUT = os.path.join(HERE, "manuscript_ieee.docx")

COL_W = 5040            # one column, dxa (3.5 in)
FULL_W = 10368          # page text width, dxa (7.2 in)
EMU_PER_DXA = 635

# ------------------------------------------------------------------ inputs
lines = open(os.path.join(MS, "manuscript.md"), encoding="utf8").read().split("\n")
refs_js = open(os.path.join(MS, "references.js"), encoding="utf8").read()
REFS = {}
for m in re.finditer(r"^\s*([a-z0-9]+):\s*'((?:[^'\\]|\\.)*)',\s*$", refs_js, flags=re.M):
    REFS[m.group(1)] = m.group(2).replace("\\'", "'")

order = []
for l in lines:
    for k in re.findall(r"\[@([a-z0-9]+)\]", l):
        if k not in order:
            order.append(k)
missing = [k for k in order if k not in REFS]
assert not missing, missing


def cite(s):
    return re.sub(r"\[@([a-z0-9]+)\]", lambda m: f"[{order.index(m.group(1)) + 1}]", s)


# ------------------------------------------------------------------ runs
def esc(t):
    return html.escape(t, quote=False)


def run(text, b=False, i=False, sc=False, va=None, sz=None, color=None):
    if not text:
        return ""
    rpr = ""
    if b: rpr += "<w:b/>"
    if i: rpr += "<w:i/>"
    if sc == "off": rpr += '<w:smallCaps w:val="0"/>'
    elif sc: rpr += "<w:smallCaps/>"
    if color: rpr += f'<w:color w:val="{color}"/>'
    if sz: rpr += f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>'
    if va: rpr += f'<w:vertAlign w:val="{va}"/>'
    rpr = f"<w:rPr>{rpr}</w:rPr>" if rpr else ""
    return f'<w:r>{rpr}<w:t xml:space="preserve">{esc(text)}</w:t></w:r>'


ITALIC = re.compile(r"[A-Za-z\u03b1-\u03c9\u0302\u0304]")


def is_italic(c):
    return bool(ITALIC.match(c))


def inline_math(src, base):
    base = {**base, "sc": "off"}
    s = src
    s = re.sub(r"\\hat\{([^{}])\}", "\\1\u0302", s)
    s = re.sub(r"\\bar\{([^{}])\}", "\\1\u0304", s)
    s = s.replace(r"\mathcal{W}", "\U0001d4b2").replace(r"\frac{1}{2}", "\u00bd")
    s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)", s)
    s = s.replace(r"\left", "").replace(r"\right", "").replace(r"\{", "{").replace(r"\}", "}")
    s = s.replace(r"\quad", "  ").replace(r"\,", "\u2009").replace(r"\int", "\u222b")
    for f in ("min", "max", "sup"):
        s = s.replace("\\" + f, "\x01" + f + "\x02")
    out, i = [], 0
    while i < len(s):
        ch = s[i]
        if ch == "\x01":
            j = s.index("\x02", i)
            out.append(run(s[i + 1:j], **base)); i = j + 1; continue
        if ch in "_^":
            if i + 1 < len(s) and s[i + 1] == "{":
                depth, j = 0, i + 1
                while j < len(s):
                    if s[j] == "{": depth += 1
                    elif s[j] == "}":
                        depth -= 1
                        if depth == 0: break
                    j += 1
                arg, i = s[i + 2:j], j + 1
            else:
                arg, i = s[i + 1], i + 2
            arg = arg.replace("{", "").replace("}", "")
            upright = bool(re.fullmatch(r"[A-Za-z]{2,}", arg))
            va = "subscript" if ch == "_" else "superscript"
            k = 0
            while k < len(arg):
                it = is_italic(arg[k]); m = k
                while m < len(arg) and is_italic(arg[m]) == it: m += 1
                out.append(run(arg[k:m], **{**base, "i": it and not upright, "va": va})); k = m
            continue
        j, it = i, is_italic(ch)
        while j < len(s) and s[j] not in "_^\x01" and is_italic(s[j]) == it:
            j += 1
        out.append(run(s[i:j], **{**base, "i": it or base.get("i", False)})); i = j
    return "".join(out)


def runs(text, **base):
    text = cite(text)
    out, last = [], 0
    for m in re.finditer(r"\$[^$]+\$|\*\*[^*]+\*\*|\*[^*\s][^*]*\*", text):
        out.append(run(text[last:m.start()], **base))
        t = m.group(0)
        if t.startswith("$"):
            out.append(inline_math(t[1:-1], base))
        elif t.startswith("**"):
            out.append(runs(t[2:-2], **{**base, "b": True}))
        else:
            out.append(runs(t[1:-1], **{**base, "i": True}))
        last = m.end()
    out.append(run(text[last:], **base))
    return "".join(out)


def para(content, style=None, ppr="", ):
    st = f'<w:pStyle w:val="{style}"/>' if style else ""
    return f"<w:p><w:pPr>{st}{ppr}</w:pPr>{content}</w:p>"


# ------------------------------------------------------------------ OMML
def m_run(t, plain=False):
    t = t.replace(" ", "").replace("*", "\u2217")
    if not t:
        return ""
    sty = '<m:rPr><m:sty m:val="p"/></m:rPr>' if plain else ""
    return (f'<m:r>{sty}<w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr>'
            f'<m:t xml:space="preserve">{esc(t)}</m:t></m:r>')


class Omml:
    def __init__(self, s):
        self.s, self.i = s, 0

    def peek(self, k=1):
        return self.s[self.i:self.i + k]

    def group(self):
        """Parse {..} or a single token and return OMML."""
        if self.peek() == "{":
            self.i += 1
            x = self.seq(end="}")
            self.i += 1
            return x
        return self.atom_list(1)

    def atom_list(self, n):
        return "".join(self.atom() for _ in range(n))

    def cmd(self):
        m = re.match(r"\\([A-Za-z]+|.)", self.s[self.i:])
        self.i += len(m.group(0))
        return m.group(1)

    def atom(self):
        c = self.peek()
        if c == "\\":
            name = self.cmd()
            if name == "frac":
                a = self.group(); b = self.group()
                return f"<m:f><m:num>{a}</m:num><m:den>{b}</m:den></m:f>"
            if name in ("hat", "bar"):
                chr_ = "\u0302" if name == "hat" else "\u0305"
                return f'<m:acc><m:accPr><m:chr m:val="{chr_}"/></m:accPr><m:e>{self.group()}</m:e></m:acc>'
            if name == "left":
                beg = self.peek(); self.i += 1
                if beg == "\\": beg = self.s[self.i]; self.i += 1
                inner = self.seq(end="\\right")
                self.i += len("\\right")
                end = self.peek(); self.i += 1
                if end == "\\": end = self.s[self.i]; self.i += 1
                return (f'<m:d><m:dPr><m:begChr m:val="{esc(beg)}"/><m:endChr m:val="{esc(end)}"/></m:dPr>'
                        f"<m:e>{inner}</m:e></m:d>")
            if name == "int":
                sub = sup = ""
                for _ in range(2):
                    if self.peek() == "_": self.i += 1; sub = self.group()
                    elif self.peek() == "^": self.i += 1; sup = self.group()
                self.skip()
                body = self.atom()
                return (f'<m:nary><m:naryPr><m:chr m:val="\u222b"/><m:limLoc m:val="subSup"/></m:naryPr>'
                        f"<m:sub>{sub}</m:sub><m:sup>{sup}</m:sup><m:e>{body}</m:e></m:nary>")
            if name == "sup":
                lim = ""
                if self.peek() == "_": self.i += 1; lim = self.group()
                self.skip()
                body = self.atom()
                return (f"<m:func><m:fName><m:limLow><m:e>{m_run('sup', True)}</m:e><m:lim>{lim}</m:lim></m:limLow></m:fName>"
                        f"<m:e>{body}</m:e></m:func>")
            if name in ("min", "max"):
                return m_run(name, True)
            if name == "quad":
                return '<m:r><m:t xml:space="preserve">\u2003\u2003</m:t></m:r>'
            if name == ",":
                return '<m:r><m:t xml:space="preserve">\u2009</m:t></m:r>'
            if name in ("{", "}"):
                return m_run(name)
            raise ValueError("unsupported command " + name)
        if c == "{":
            return self.group()
        self.i += 1
        return m_run(c)

    def skip(self):
        while self.peek() == " ":
            self.i += 1

    def seq(self, end=None):
        atoms = []
        while self.i < len(self.s):
            if end and self.s.startswith(end, self.i):
                break
            c = self.peek()
            if c == " ":
                self.i += 1; continue
            if c in "_^":
                base = atoms.pop() if atoms else ""
                sub = sup = None
                while self.peek() in ("_", "^") and self.peek():
                    k = self.peek(); self.i += 1
                    if k == "_": sub = self.group()
                    else: sup = self.group()
                if sub is not None and sup is not None:
                    atoms.append(f"<m:sSubSup><m:e>{base}</m:e><m:sub>{sub}</m:sub><m:sup>{sup}</m:sup></m:sSubSup>")
                elif sub is not None:
                    atoms.append(f"<m:sSub><m:e>{base}</m:e><m:sub>{sub}</m:sub></m:sSub>")
                else:
                    atoms.append(f"<m:sSup><m:e>{base}</m:e><m:sup>{sup}</m:sup></m:sSup>")
                continue
            atoms.append(self.atom())
        return "".join(atoms)


def omml(tex):
    return f"<m:oMath>{Omml(tex.strip()).seq()}</m:oMath>"


def equation(tex, num):
    parts = [p.strip() for p in tex.split(r"\\")]
    out = []
    tabs = '<w:tabs><w:tab w:val="center" w:pos="2520"/><w:tab w:val="right" w:pos="5040"/></w:tabs>'
    for k, p in enumerate(parts):
        last = k == len(parts) - 1
        tail = f'<w:r><w:tab/></w:r><w:r><w:t>({num})</w:t></w:r>' if last else ""
        sp = '<w:spacing w:before="60" w:after="60"/>' if len(parts) == 1 else (
            '<w:spacing w:before="60"/>' if k == 0 else '<w:spacing w:after="60"/>' if last else "")
        keep = "" if last else "<w:keepNext/>"
        out.append(para(f"<w:r><w:tab/></w:r>{omml(p)}{tail}", "Equation", keep + tabs + sp))
    return "".join(out)


# ------------------------------------------------------------------ figures
media = []  # (rid, filename, path)


def png_size(path):
    with open(path, "rb") as f:
        f.read(16)
        return struct.unpack(">II", f.read(8))


def figure(file, caption, num, width_dxa):
    path = os.path.join(FIG, file)
    rid = f"rIdImg{len(media) + 1}"
    name = f"image{len(media) + 1}.png"
    media.append((rid, name, path))
    w, h = png_size(path)
    cx = width_dxa * EMU_PER_DXA
    cy = int(cx * h / w)
    pid = 100 + len(media)
    drawing = (
        f'<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
        f'<wp:docPr id="{pid}" name="Figure {num}"/><wp:cNvGraphicFramePr>'
        f'<a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/>'
        f'</wp:cNvGraphicFramePr><a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        f'<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        f'<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr>'
        f'<pic:cNvPr id="{pid}" name="{name}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rid}"/>'
        f'<a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/>'
        f'<a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
        f'</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>')
    return (para(drawing, None, '<w:keepNext/><w:spacing w:before="120" w:after="60"/><w:jc w:val="center"/>')
            + para(run(f"Fig. {num}. ", sz=16) + runs(caption, sz=16), "FigureCaption", '<w:spacing w:after="160"/>'))


# ------------------------------------------------------------------ tables
def plain_len(s):
    return len(re.sub(r"\$|\\[a-z]+|[{}_^]", "", cite(s)))


def table(label, caption, rows_src, note, width):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in rows_src if not re.match(r"^\|\s*-", l)]
    n = len(rows[0])
    lens = [max(min(plain_len(r[j]), 14 if i == 0 else 30) for i, r in enumerate(rows)) + 3 for j in range(n)]
    tot = sum(lens)
    widths = [max(500, round(width * x / tot)) for x in lens]
    widths = [int(w * width / sum(widths)) for w in widths]
    widths[-1] += width - sum(widths)
    sz = 14 if n >= 8 else 16
    rule = '<w:{0} w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
    out = [para(run(label, sz=16), "TableTitle", '<w:keepNext/><w:spacing w:before="160"/>'),
           para(runs(caption, sz=16, sc=True), "TableTitle", '<w:keepNext/><w:spacing w:after="80"/>')]
    grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in widths)
    trs = []
    for i, r in enumerate(rows):
        tcs = []
        for j, cell in enumerate(r):
            b = ""
            if i == 0: b += rule.format("top") + rule.format("bottom")
            if i == len(rows) - 1: b += rule.format("bottom")
            jc = "left" if j == 0 else "center"
            tcs.append(f'<w:tc><w:tcPr><w:tcW w:w="{widths[j]}" w:type="dxa"/><w:tcBorders>{b}</w:tcBorders></w:tcPr>'
                       + para(runs(cell, sz=sz, b=(i == 0)), None, f'<w:keepNext/><w:jc w:val="{jc}"/>') + "</w:tc>")
        hdr = "<w:tblHeader/>" if i == 0 else ""
        trs.append(f"<w:tr><w:trPr><w:cantSplit/>{hdr}</w:trPr>{''.join(tcs)}</w:tr>")
    out.append(f'<w:tbl><w:tblPr><w:tblW w:w="{width}" w:type="dxa"/><w:jc w:val="center"/><w:tblLayout w:type="fixed"/>'
               f'<w:tblCellMar><w:left w:w="50" w:type="dxa"/><w:right w:w="50" w:type="dxa"/></w:tblCellMar></w:tblPr>'
               f"<w:tblGrid>{grid}</w:tblGrid>{''.join(trs)}</w:tbl>")
    out.append(para(runs("*Note:* " + note, sz=14) if note else "", None, '<w:spacing w:before="40" w:after="160"/><w:jc w:val="both"/>'))
    return "".join(out)


# ------------------------------------------------------------------ sections
PGSZ = ('<w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1008" w:right="936" w:bottom="1008" w:left="936" '
        'w:header="432" w:footer="432" w:gutter="0"/>')
COLS2 = '<w:cols w:num="2" w:space="288"/>'
COLS1 = '<w:cols w:space="288"/>'


def sect(cols, first=False):
    hdr = '<w:headerReference w:type="default" r:id="rId9"/>' if first else ""
    pg = '<w:pgNumType w:start="1"/>' if first else ""
    return f'<w:sectPr>{hdr}<w:type w:val="continuous"/>{PGSZ}{pg}{cols}</w:sectPr>'


def section_break(cols):
    return f'<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="120" w:lineRule="exact"/>{sect(cols)}</w:pPr></w:p>'


def span(block):
    """Put a block in a one-column section between two-column sections."""
    return section_break(COLS2) + block + section_break(COLS1)


# ------------------------------------------------------------------ body
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
front, body = {}, []
sec = sub = fig = 0
first_intro_para = False
i = 0
while i < len(lines):
    l = lines[i]
    if not l.strip():
        i += 1; continue
    m = re.match(r"^@(title|authors|abstract|relevance|keywords)\s+(.*)$", l)
    if m:
        front[m.group(1)] = m.group(2); i += 1; continue
    if l.startswith("@references"):
        body.append(para(run("References"), "ReferenceHead", ""))
        for k in order:
            body.append(para(runs(REFS[k], sz=16), "References",
                             '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr><w:ind w:left="360" w:hanging="360"/><w:jc w:val="both"/>'))
        i += 1; continue
    m = re.match(r"^@appendix\s+(.*)$", l)
    if m:
        a, t = re.split(r":\s*", m.group(1), maxsplit=1)
        body.append(para(run(a), "Heading1", '<w:spacing w:before="240" w:after="0"/>'))
        body.append(para(run(t), "Heading1", '<w:spacing w:before="0" w:after="80"/>'))
        i += 1; continue
    m = re.match(r"^(#{1,2})\s+(.*)$", l)
    if m:
        if m.group(1) == "#":
            sub = 0
            body.append(para(run(f"{ROMAN[sec]}. ") + runs(m.group(2)), "Heading1", ""))
            first_intro_para = sec == 0
            sec += 1
        else:
            body.append(para(run(f"{chr(65 + sub)}. ") + runs(m.group(2)), "Heading2",
                             '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="0"/></w:numPr>'))
            sub += 1
        i += 1; continue
    m = re.match(r"^@table\s+(.*?)\s*\|\s*(.*)$", l)
    if m:
        i += 1; blk = []
        while i < len(lines) and lines[i].startswith("|"):
            blk.append(lines[i]); i += 1
        note = None
        if i < len(lines) and lines[i].startswith("@note"):
            note = re.sub(r"^@note\s+", "", lines[i]); i += 1
        ncol = len(blk[0].strip().strip("|").split("|"))
        if ncol >= 6:
            body.append(span(table(m.group(1), m.group(2), blk, note, FULL_W)))
        else:
            body.append(table(m.group(1), m.group(2), blk, note, COL_W))
        continue
    m = re.match(r"^@figure\s+(\S+)\s*\|\s*(.*)$", l)
    if m:
        fig += 1
        if "robustness" in m.group(1):
            body.append(span(figure(m.group(1), m.group(2), fig, 9000)))
        else:
            body.append(figure(m.group(1), m.group(2), fig, COL_W))
        i += 1; continue
    if l.startswith("$$"):
        tex, num = l[2:].rsplit("|", 1)
        body.append(equation(tex, num.strip())); i += 1; continue
    if re.match(r"^\d+\.\s", l):
        while i < len(lines) and re.match(r"^\d+\.\s", lines[i]):
            n_, txt = re.match(r"^(\d+)\.\s+(.*)$", lines[i]).groups()
            body.append(para(run(f"{n_}) ") + runs(txt), "Text", '<w:ind w:left="0" w:firstLine="202"/>'))
            i += 1
        continue
    if first_intro_para:
        # IEEE drop cap: first letter dropped, rest of the first word in small caps
        first_intro_para = False
        word, rest = re.match(r"^(\S+)(.*)$", l).groups()
        body.append(
            '<w:p><w:pPr><w:keepNext/><w:framePr w:dropCap="drop" w:lines="2" w:wrap="around" w:vAnchor="text" w:hAnchor="text"/>'
            '<w:spacing w:line="481" w:lineRule="exact"/><w:jc w:val="both"/><w:textAlignment w:val="baseline"/></w:pPr>'
            f'<w:r><w:rPr><w:position w:val="-6"/><w:sz w:val="62"/></w:rPr><w:t>{esc(word[0])}</w:t></w:r></w:p>')
        body.append(para(run(word[1:].upper(), sc=False) + runs(rest), "Text", '<w:ind w:firstLine="0"/>'))
        i += 1; continue
    body.append(para(runs(l), "Text"))
    i += 1

# ------------------------------------------------------------------ front matter
head = []
head.append(para(runs(front["title"]), "Title",
                 '<w:framePr w:w="0" w:hSpace="0" w:vSpace="0" w:wrap="auto" w:vAnchor="margin" w:hAnchor="text" w:xAlign="left" w:yAlign="inline"/>'))
head.append(para(run(front["authors"], sz=22, i=True), None, '<w:spacing w:before="120" w:after="200"/><w:jc w:val="center"/>'))
head.append(para('<w:r><w:rPr><w:rFonts w:ascii="Times" w:hAnsi="Times"/><w:sz w:val="18"/></w:rPr>'
                 '<w:footnoteReference w:customMarkFollows="1" w:id="1"/><w:sym w:font="Symbol" w:char="F020"/></w:r>',
                 "Text", '<w:ind w:firstLine="0"/>'))
head.append(para(run("Abstract", b=True, i=True, sz=18) + run("—", b=True, sz=18) + runs(front["abstract"], b=True, sz=18), "Abstract", ""))
head.append(para(run("Managerial Relevance Statement", b=True, i=True, sz=18) + run("—", b=True, sz=18) + runs(front["relevance"], sz=18), "Abstract",
                 '<w:spacing w:before="80"/>'))
head.append(para(run("Index Terms", b=True, i=True, sz=18) + run("—", b=True, sz=18) + runs(front["keywords"], b=True, sz=18), "IndexTerms",
                 '<w:spacing w:before="80"/>'))
head.append(f'<w:p><w:pPr><w:spacing w:after="160"/>{sect(COLS1, first=True)}</w:pPr></w:p>')

final_sect = f'<w:sectPr><w:type w:val="continuous"/>{PGSZ}{COLS2}</w:sectPr>'

# ------------------------------------------------------------------ package
tmp = os.path.join(HERE, "_build")
shutil.rmtree(tmp, ignore_errors=True)
with zipfile.ZipFile(TEMPLATE) as z:
    z.extractall(tmp)
doc_path = os.path.join(tmp, "word", "document.xml")
d = open(doc_path, encoding="utf8").read()
root = d[d.index("<w:document"):d.index(">", d.index("<w:document")) + 1]
xml_head = d[:d.index("<w:document")]
new_doc = (xml_head + root + "<w:body>" + "".join(head) + "".join(body) + final_sect + "</w:body></w:document>")
open(doc_path, "w", encoding="utf8").write(new_doc)

# media: drop the template's, add ours
for sub_ in ("media", "embeddings"):
    shutil.rmtree(os.path.join(tmp, "word", sub_), ignore_errors=True)
os.makedirs(os.path.join(tmp, "word", "media"))
for rid, name, path in media:
    shutil.copy(path, os.path.join(tmp, "word", "media", name))

rels_path = os.path.join(tmp, "word", "_rels", "document.xml.rels")
rels = open(rels_path, encoding="utf8").read()
rels = re.sub(r'<Relationship [^>]*(?:/image"|/hyperlink"|/oleObject")[^>]*/>', "", rels)
rels = re.sub(r'<Relationship [^>]*Target="(?:media|embeddings)/[^"]*"[^>]*/>', "", rels)
add = "".join(f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
              f'Target="media/{name}"/>' for rid, name, _ in media)
rels = rels.replace("</Relationships>", add + "</Relationships>")
open(rels_path, "w", encoding="utf8").write(rels)

# first-page footnote: anonymized; drop the template's second footnote
fn_path = os.path.join(tmp, "word", "footnotes.xml")
fn = open(fn_path, encoding="utf8").read()
note = ("Manuscript submitted for review. Author names, affiliations, funding, and the corresponding author "
        "are withheld for double-blind review and will be added to this footnote after review. A replication "
        "package with all code and data is available to reviewers through the editorial office.")
fn1 = ('<w:footnote w:id="1"><w:p><w:pPr><w:keepLines/><w:ind w:firstLine="202"/><w:jc w:val="both"/></w:pPr>'
       + run(note, sz=16) + "</w:p></w:footnote>")
fn = re.sub(r'<w:footnote w:id="1">.*?</w:footnote>', fn1, fn, flags=re.S)
fn = re.sub(r'<w:footnote w:id="2">.*?</w:footnote>', "", fn, flags=re.S)
open(fn_path, "w", encoding="utf8").write(fn)

# no "Normal.dotm"-style attached template or document variables to carry over
if os.path.exists(OUT):
    os.remove(OUT)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    ct = os.path.join(tmp, "[Content_Types].xml")
    z.write(ct, "[Content_Types].xml")
    for base, _, files in os.walk(tmp):
        for f in files:
            full = os.path.join(base, f)
            arc = os.path.relpath(full, tmp).replace(os.sep, "/")
            if arc != "[Content_Types].xml":
                z.write(full, arc)
shutil.rmtree(tmp)
print("wrote", OUT, "| references:", len(order), "| figures:", len(media))
