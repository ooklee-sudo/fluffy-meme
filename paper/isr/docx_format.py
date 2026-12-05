"""Double-space a pandoc DOCX, 12pt Times New Roman, 1-inch margins (ISR manuscript format)."""
import sys
from docx import Document
from docx.shared import Pt, Inches
for p in sys.argv[1:]:
    d = Document(p)
    for s in d.sections:
        s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Inches(1)
    for st in d.styles:
        try:
            pf = st.paragraph_format; pf.line_spacing = 2.0
            st.font.name = "Times New Roman"
            if st.name not in ("Title", "Heading 1", "Heading 2"):
                st.font.size = Pt(12)
        except AttributeError:
            pass
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                for para in c.paragraphs:
                    para.paragraph_format.line_spacing = 1.15
    d.save(p)
