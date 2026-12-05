"""Format a pandoc DOCX for submission: 12pt Times New Roman, double spacing, 1-inch margins,
centered page numbers, and three-rule tables (top, below header, bottom)."""
import sys
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Inches


def page_number(section):
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    for tag, text in (("begin", None), (None, "PAGE"), ("end", None)):
        if tag:
            el = OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"), tag)
        else:
            el = OxmlElement("w:instrText"); el.set(qn("xml:space"), "preserve"); el.text = text
        run._r.append(el)
    run.font.name = "Times New Roman"; run.font.size = Pt(12)


def border(cell, side, sz=8):
    tcPr = cell._tc.get_or_add_tcPr()
    b = tcPr.find(qn("w:tcBorders"))
    if b is None:
        b = OxmlElement("w:tcBorders"); tcPr.append(b)
    e = OxmlElement("w:" + side)
    e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(sz)); e.set(qn("w:color"), "000000")
    b.append(e)


for path in sys.argv[1:]:
    d = Document(path)
    for s in d.sections:
        s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Inches(1)
        page_number(s)
    for st in d.styles:
        try:
            st.paragraph_format.line_spacing = 2.0
            st.font.name = "Times New Roman"
            if st.name not in ("Title", "Heading 1", "Heading 2"):
                st.font.size = Pt(12)
        except AttributeError:
            pass
    for t in d.tables:
        rows = t.rows
        for c in rows[0].cells:
            border(c, "top", 12); border(c, "bottom", 6)
        for c in rows[-1].cells:
            border(c, "bottom", 12)
        for row in rows:
            for c in row.cells:
                for para in c.paragraphs:
                    para.paragraph_format.line_spacing = 1.15
                    for r in para.runs:
                        r.font.size = Pt(10)
    d.save(path)
