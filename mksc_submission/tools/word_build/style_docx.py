import sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_LINE_SPACING, WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

src, dst, spacing = sys.argv[1], sys.argv[2], float(sys.argv[3])
d = Document(src)
FONT = 'Times New Roman'

def setfont(style, size=None, bold=None, italic=None):
    f = style.font
    f.name = FONT; f.color.rgb = RGBColor(0, 0, 0)
    rpr = style.element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rf.set(qn(a), FONT)
    for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:cstheme', 'w:eastAsiaTheme'):
        if rf.get(qn(a)) is not None:
            del rf.attrib[qn(a)]
    if size: f.size = Pt(size)
    if bold is not None: f.bold = bold
    if italic is not None: f.italic = italic

for st in d.styles:
    try:
        if st.type in (1, 2):
            setfont(st)
    except Exception:
        pass

body_styles = ['Normal', 'Body Text', 'First Paragraph', 'Compact', 'Bibliography', 'Abstract']
for name in body_styles:
    if name in [s.name for s in d.styles]:
        s = d.styles[name]; setfont(s, 12)
        pf = s.paragraph_format
        pf.line_spacing = spacing; pf.space_before = Pt(0); pf.space_after = Pt(6)
for name, size in (('Title', 14), ('Heading 1', 12), ('Heading 2', 12), ('Heading 3', 12)):
    if name in [s.name for s in d.styles]:
        s = d.styles[name]; setfont(s, size, bold=True, italic=False)
        s.paragraph_format.space_before = Pt(12); s.paragraph_format.space_after = Pt(6)
        s.paragraph_format.keep_with_next = True
        s.paragraph_format.line_spacing = 1.15
d.styles['Title'].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
if 'Abstract' in [s.name for s in d.styles]:
    d.styles['Abstract'].paragraph_format.line_spacing = 1.5
if 'Bibliography' in [s.name for s in d.styles]:
    b = d.styles['Bibliography'].paragraph_format
    b.left_indent = Inches(0.3); b.first_line_indent = Inches(-0.3); b.line_spacing = 1.0; b.space_after = Pt(6)
for name in ('Table Caption', 'Caption'):
    if name in [s.name for s in d.styles]:
        s = d.styles[name]; setfont(s, 11, bold=True, italic=False)
        s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        s.paragraph_format.keep_with_next = True

# Letter page, 1-inch margins, centered page number in the footer
for sec in d.sections:
    sec.page_width = Inches(8.5); sec.page_height = Inches(11)
    for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
        setattr(sec, m, Inches(1))
    p = sec.footer.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    for tag, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
        if tag:
            e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), tag)
        else:
            e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt
        r._r.append(e)
    r.font.name = FONT; r.font.size = Pt(10)

# booktabs-like tables: rules above, below header, and at the bottom; compact text
def border(cell, side, sz):
    tcPr = cell._tc.get_or_add_tcPr()
    b = tcPr.find(qn('w:tcBorders'))
    if b is None:
        b = OxmlElement('w:tcBorders'); tcPr.append(b)
    e = OxmlElement(f'w:{side}'); e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), str(sz)); e.set(qn('w:color'), '000000')
    b.append(e)
for tb in d.tables:
    tb.alignment = 1
    rows = tb.rows
    for c in rows[0].cells: border(c, 'top', 12); border(c, 'bottom', 6)
    for c in rows[-1].cells: border(c, 'bottom', 12)
    for row in rows:
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.line_spacing = 1.0; p.paragraph_format.space_after = Pt(0)
                for r in p.runs: r.font.size = Pt(10); r.font.name = FONT
# notes right after tables: single spaced, 10 pt
for p in d.paragraphs:
    if p.text.startswith('Note.'):
        p.paragraph_format.line_spacing = 1.0
        for r in p.runs: r.font.size = Pt(10)

# numbered display equations: centered math, number flush right (center + right tab stops)
import re as _re
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
M = 'http://schemas.openxmlformats.org/officeDocument/2006/math'
body = d.element.body
for p in list(body.iter(f'{{{W}}}p')):
    ts = [x for x in p.iter(f'{{{W}}}t') if x.text and '@@TAG' in x.text]
    if not ts: continue
    tnode = ts[0]; num = _re.search(r'@@TAG(.*?)@@', tnode.text).group(1)
    tnode.text = _re.sub(r'@@TAG.*?@@', '', tnode.text)
    # the display equation sits in this paragraph or in the one just before it
    target = p if p.find(f'{{{M}}}oMathPara') is not None else p.getprevious()
    assert target is not None and target.find(f'{{{M}}}oMathPara') is not None, num
    if target is not p and not ''.join(x.text or '' for x in p.iter(f'{{{W}}}t')).strip():
        p.getparent().remove(p)
    for mp in list(target.findall(f'{{{M}}}oMathPara')):
        idx = list(target).index(mp)
        tr = OxmlElement('w:r'); tr.append(OxmlElement('w:tab'))
        target.insert(idx, tr)
        for k, om in enumerate(mp.findall(f'{{{M}}}oMath')):
            target.insert(idx + 1 + k, om)
        target.remove(mp)
    nr = OxmlElement('w:r'); nr.append(OxmlElement('w:tab'))
    tt = OxmlElement('w:t'); tt.text = f'({num})'; nr.append(tt); target.append(nr)
    pPr = target.find(f'{{{W}}}pPr')
    if pPr is None:
        pPr = OxmlElement('w:pPr'); target.insert(0, pPr)
    tabs = OxmlElement('w:tabs')
    for val, pos in (('center', '4680'), ('right', '9360')):
        e_ = OxmlElement('w:tab'); e_.set(qn('w:val'), val); e_.set(qn('w:pos'), pos); tabs.append(e_)
    pPr.append(tabs)
    jc = pPr.find(f'{{{W}}}jc')
    if jc is not None: pPr.remove(jc)
# keep tables on one page
for tb in d.tables:
    for row in tb.rows[:-1]:
        for c in row.cells:
            for pp in c.paragraphs: pp.paragraph_format.keep_with_next = True
d.core_properties.author = ''
d.save(dst)
