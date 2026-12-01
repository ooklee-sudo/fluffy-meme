"""Format a pandoc-generated .docx as a journal-style document. Usage: python3 -I format_docx.py <in.docx> <line_spacing> <body_pt>"""
import sys, docx
from docx.shared import Pt, RGBColor, Inches
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
path, spacing, body = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
d = docx.Document(path)
for sec in d.sections:
    sec.left_margin = sec.right_margin = Inches(0.8); sec.top_margin = sec.bottom_margin = Inches(0.9)
for st in d.styles:
    try:
        if st.type == 1:
            st.font.name = 'Times New Roman'
            if st.name.startswith(('Heading', 'Title', 'Subtitle')): st.font.color.rgb = RGBColor(0, 0, 0)
    except Exception: pass
for p in d.paragraphs:
    for r in p.runs:
        if r.font.name not in ('Courier New', 'Consolas'): r.font.name = 'Times New Roman'
    if p.style.name in ('Body Text', 'First Paragraph', 'Compact', 'Block Text'):
        p.paragraph_format.line_spacing = spacing
        for r in p.runs: r.font.size = Pt(body)
for t in d.tables:
    b = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        x = OxmlElement(f'w:{e}'); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), '4'); x.set(qn('w:color'), '808080'); b.append(x)
    t._tbl.tblPr.append(b); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    size = Pt(8 if len(t.columns) >= 7 else 9)
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.line_spacing = 1.0
                for r in p.runs: r.font.size = size; r.font.name = 'Times New Roman'
    for c in t.rows[0].cells:
        for p in c.paragraphs:
            for r in p.runs: r.font.bold = True
d.save(path)
