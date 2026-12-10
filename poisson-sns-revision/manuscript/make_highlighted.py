"""Make the 'Highlighted PDF' source required by the IEEE Access resubmission checklist.

Every sentence of the revised manuscript that does not occur verbatim (up to whitespace) in the
original submission is highlighted in yellow, including grammatical edits. Equation objects and
table cells inside a changed sentence or cell are highlighted as well. Unchanged text keeps its
normal appearance. Open the output in Word and save it as PDF.

Usage: python3 make_highlighted.py [original.docx] [revised.docx] [output.docx]
"""
import copy
import re
import sys

import docx
from docx import Document
from lxml import etree

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
M = '{http://schemas.openxmlformats.org/officeDocument/2006/math}'
AFTER_HL = {W + t for t in ('u', 'effect', 'bdr', 'shd', 'fitText', 'vertAlign', 'rtl', 'cs', 'em',
                             'lang', 'eastAsianLayout', 'specVanish', 'oMath')}

orig_path = sys.argv[1] if len(sys.argv) > 1 else 'template_original.docx'
rev_path = sys.argv[2] if len(sys.argv) > 2 else 'Poisson-SNS_manuscript_revised.docx'
out_path = sys.argv[3] if len(sys.argv) > 3 else 'Poisson-SNS_manuscript_revised_HIGHLIGHTED.docx'


def norm(s):
    s = s.replace('−', '-').replace(' ', ' ')
    return re.sub(r'\s+', ' ', s).strip()


ABBREV = re.compile(r'(\b(et al|e\.g|i\.e|Fig|Figs|Eq|Eqs|vs|No|Ref|cf|approx|Dr|Prof)|(^|[\s(\-])[A-Z])\.$')


def sentence_spans(raw):
    """(start, end) offsets of sentences in raw text; does not split after common abbreviations."""
    spans, start = [], 0
    for m in re.finditer(r'[.!?](?=\s+[A-Z(\[“"])', raw):
        if ABBREV.search(raw[:m.end()]):
            continue
        spans.append((start, m.end()))
        start = m.end()
    spans.append((start, len(raw)))
    out = []
    for a, b in spans:
        while a < b and raw[a].isspace():
            a += 1
        if a < b:
            out.append((a, b))
    return out


def sentences(text):
    return [norm(text[a:b]) for a, b in sentence_spans(text)]


def element_text(el):
    """Text of a paragraph in reading order: runs and equations."""
    out = []
    for node in el.iter(W + 't', M + 't'):
        out.append(node.text or '')
    return ''.join(out)


# sentences and table cells of the original submission
orig = Document(orig_path)
orig_sents, orig_cells = set(), set()
for p in orig.element.body.iter(W + 'p'):
    for s in sentences(element_text(p)):
        orig_sents.add(s)
for t in orig.tables:
    for row in t.rows:
        for c in row.cells:
            orig_cells.add(norm(c.text))


def set_highlight(rpr_parent, tag_holder):
    """Add <w:highlight w:val="yellow"/> to the run properties of a w:r or m:r."""
    rpr = tag_holder.find(W + 'rPr')
    if rpr is None:
        rpr = etree.Element(W + 'rPr')
        anchor = tag_holder.find(W + 't') if tag_holder.tag == W + 'r' else tag_holder.find(M + 't')
        if tag_holder.tag == W + 'r':
            tag_holder.insert(0, rpr)
        elif anchor is not None:
            anchor.addprevious(rpr)
        else:
            tag_holder.append(rpr)
    if rpr.find(W + 'highlight') is None:
        hl = etree.Element(W + 'highlight')
        hl.set(W + 'val', 'yellow')
        later = [c for c in rpr if c.tag in AFTER_HL]
        (later[0].addprevious(hl) if later else rpr.append(hl))


def highlight_paragraph(p_el, changed_spans):
    """Highlight the parts of a paragraph that fall inside changed character spans."""
    if not changed_spans:
        return 0
    pos = 0
    n = 0

    def inside(a, b):
        return any(a < e and b > s for s, e in changed_spans)

    for child in list(p_el):
        if child.tag == W + 'r':
            t = child.find(W + 't')
            if t is None or not t.text:
                continue
            txt = t.text
            a, b = pos, pos + len(txt)
            pos = b
            # split the run at span boundaries so that only changed text is highlighted
            cuts = sorted({a, b} | {x for s, e in changed_spans for x in (s, e) if a < x < b})
            if len(cuts) == 2:
                if inside(a, b):
                    set_highlight(None, child); n += 1
                continue
            parts = [(cuts[i], cuts[i + 1]) for i in range(len(cuts) - 1)]
            for s, e in parts:
                nr = copy.deepcopy(child)
                nt = nr.find(W + 't')
                nt.text = txt[s - a:e - a]
                nt.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
                if inside(s, e):
                    set_highlight(None, nr); n += 1
                child.addprevious(nr)
            p_el.remove(child)
        elif child.tag in (M + 'oMath', M + 'oMathPara'):
            txt = ''.join(x.text or '' for x in child.iter(M + 't'))
            a, b = pos, pos + len(txt)
            pos = b
            if inside(a, b):
                for mr in child.iter(M + 'r'):
                    set_highlight(None, mr)
                n += 1
        else:
            # hyperlinks, smart tags, etc.: count their text
            txt = ''.join(x.text or '' for x in child.iter(W + 't', M + 't'))
            a, b = pos, pos + len(txt)
            pos = b
            if txt and inside(a, b):
                for r in child.iter(W + 'r'):
                    set_highlight(None, r)
                n += 1
    return n


def changed_spans_of(raw):
    """Character spans of sentences in a paragraph that are not in the original."""
    return [(x, y) for x, y in sentence_spans(raw) if norm(raw[x:y]) not in orig_sents]


rev = Document(rev_path)
body = rev.element.body
in_table = set()
for t in rev.tables:
    for el in t._tbl.iter(W + 'p'):
        in_table.add(el)

changed = total = 0
stop = False
for p in body.iter(W + 'p'):
    raw = element_text(p)
    if not raw.strip():
        continue
    if norm(raw) == 'REFERENCES':
        stop = True  # references: only highlight entries that changed
    if p in in_table:
        continue
    total += 1
    spans = changed_spans_of(raw)
    if spans:
        changed += 1
        highlight_paragraph(p, spans)

# tables: highlight whole cells whose text is not in the original
cells_changed = cells_total = 0
for t in rev.tables:
    for row in t.rows:
        seen = set()
        for c in row.cells:
            if id(c._tc) in seen:
                continue
            seen.add(id(c._tc))
            txt = norm(c.text)
            if not txt:
                continue
            cells_total += 1
            if txt not in orig_cells:
                cells_changed += 1
                for p in c._tc.iter(W + 'p'):
                    for r in p.iter(W + 'r', M + 'r'):
                        set_highlight(None, r)

rev.save(out_path)
print(f'paragraphs with changes: {changed}/{total}; table cells changed: {cells_changed}/{cells_total}; saved {out_path}')
