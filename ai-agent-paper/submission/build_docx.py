import docx,copy,re
from docx.shared import Pt,Cm,RGBColor
from docx.enum.text import WD_COLOR_INDEX as HL, WD_ALIGN_PARAGRAPH as AL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement as OE
OUT="./"
def font(st,size,bold=None,italic=None):
    st.font.name="Times New Roman"; st.font.size=Pt(size); st.font.bold=bold; st.font.italic=italic; st.font.color.rgb=RGBColor(0,0,0)
    f=st.element.get_or_add_rPr().find(qn("w:rFonts"))
    for a in list(f.attrib): del f.attrib[a]
    for a in("ascii","hAnsi","eastAsia","cs"): f.set(qn("w:"+a),"Times New Roman")
def setup(d,lines=True):
    for n,z,b,i,sb,sa in(("Normal",12,None,None,0,0),("Heading 1",16,True,False,0,12),("Heading 2",13,True,False,18,6),("Heading 3",12,True,True,12,6)):
        s=d.styles[n]; font(s,z,b,i); s.paragraph_format.space_before=Pt(sb); s.paragraph_format.space_after=Pt(sa); s.paragraph_format.line_spacing=2 if n=="Normal" else 1.15
    x=d.sections[0]; x.page_width,x.page_height=Cm(21),Cm(29.7)
    x.left_margin=x.right_margin=x.top_margin=x.bottom_margin=Cm(2.54)
    if lines:
        l=OE("w:lnNumType"); l.set(qn("w:countBy"),"1"); l.set(qn("w:restart"),"continuous"); x._sectPr.find(qn("w:pgMar")).addnext(l)
    c=d.core_properties; c.author=c.last_modified_by=c.comments=""; c.title=""; c.revision=1
def page(p,field="PAGE"):
    for ch in list(p._p):
        if ch.tag!=qn("w:pPr"): p._p.remove(ch)
    f=OE("w:fldSimple"); f.set(qn("w:instr"),field); r=OE("w:r"); t=OE("w:t"); t.text="1"; r.append(t); f.append(r); p._p.append(f); p.alignment=AL.CENTER
def nolines(p): 
    e=OE("w:suppressLineNumbers"); pr=p._p.get_or_add_pPr(); pr.insert_element_before(e,*["w:"+k for k in("pBdr","shd","tabs","suppressAutoHyphens","spacing","ind","contextualSpacing","jc","rPr")])
def mark(p,pat):
    """Highlight the words matching pat, whatever runs they span."""
    n=0
    for r in list(p.runs):
        parts=re.split(f"({pat})",r.text)
        if len(parts)<2: continue
        prev=r._r
        for k,x in enumerate(parts):
            if k==0: r.text=x; continue
            if not x: continue
            e=copy.deepcopy(r._r); prev.addnext(e); prev=e; q=docx.text.run.Run(e,p); q.text=x
            if k%2: q.font.highlight_color=HL.YELLOW; n+=1
    return n
d=docx.Document("base.docx")  # Word export of the living document
setup(d); body=d.element.body
full=lambda: [docx.text.paragraph.Paragraph(p,d) for p in body.iter(qn("w:p"))]
# anonymised data statement
for p in d.paragraphs:
    if p.text.startswith("The retrieval and analysis code"):
        for r in p.runs[1:]: r._r.getparent().remove(r._r)
        p.runs[0].text="The retrieval and analysis code, the plans committed before each run and the numerical output are available to reviewers at [anonymized link to be added]."
CAP=["Levels of AI use in research","AI policies relevant to IS journals (* read in extracts only)","Acting on the result of a planted-error test","Fields of the delegation record","Hypotheses and results of the main experiment","Share of planted errors missed, by error type and model","Three rules for accepting a check (exploratory)","Planted errors and natural irregularities in the published coding table","Planted and natural errors in references from four IS journals","Effect of an explicit rule on seven natural irregularities","Hypotheses and results of the confirmatory study","Mechanisms of delegation applied to verification"]
ACAP=["First pilot round: results by arm","Second pilot round: results by arm","Detectable errors that the pilot checks flagged and missed","Delegation record for the manuscript","Marker words with and without the Elsevier supplement","Confirmatory study: share of planted errors missed, by error type, model and rule"]
W=9026
def tables(d,caps,pre,widths):
    assert len(d.tables)==len(caps)
    for k,(t,c) in enumerate(zip(d.tables,caps),1):
        p=OE("w:p"); t._tbl.addprevious(p); p=docx.text.paragraph.Paragraph(p,d); p.add_run(f"Table {pre}{k}. ").bold=True; p.add_run(c); p.paragraph_format.keep_with_next=True; p.paragraph_format.line_spacing=1; p.paragraph_format.space_before=Pt(12); p.paragraph_format.space_after=Pt(4)
        g=t._tbl.tblGrid.findall(qn("w:gridCol")); w=[int(x.get(qn("w:w"))) for x in g]; w=[round(x*W/sum(w)) for x in w]
        w=widths.get(k,w)
        for x,v in zip(g,w): x.set(qn("w:w"),str(v))
        z=t._tbl.tblPr.find(qn("w:tblW")); z.set(qn("w:w"),str(sum(w))); z.set(qn("w:type"),"dxa")
        b=OE("w:tblBorders")
        for e in("top","bottom","insideH"): x=OE("w:"+e); [x.set(qn("w:"+a),v) for a,v in(("val","single"),("sz","8" if e!="insideH" else "2"),("space","0"),("color","000000" if e!="insideH" else "BFBFBF"))]; b.append(x)
        for e in("left","right","insideV"): x=OE("w:"+e); x.set(qn("w:val"),"nil"); b.append(x)
        b[:]=sorted(b,key=lambda x:["top","left","bottom","right","insideH","insideV"].index(x.tag.split("}")[1])); z.addnext(b)
        for i,row in enumerate(t.rows):
            cs=OE("w:cantSplit"); row._tr.get_or_add_trPr().insert(0,cs)
            for cell,v in zip(row.cells,w):
                cell._tc.tcPr.find(qn("w:tcW")).set(qn("w:w"),str(v))
                for q in cell.paragraphs:
                    q.paragraph_format.line_spacing=1; q.paragraph_format.space_after=Pt(3); q.paragraph_format.keep_with_next=(i<len(t.rows)-1 and len(t.rows)<8) or None; nolines(q)
                    for r in q.runs:
                        r.font.size=Pt(10); r.style=None if i==0 else r.style; r.bold=True if i==0 else r.bold
                        if i==0: r.font.color.rgb=RGBColor(0,0,0)
        n=t._tbl.getnext()
        if n is not None and n.tag==qn("w:p"): docx.text.paragraph.Paragraph(n,d).paragraph_format.space_before=Pt(12)
tables(d,CAP,"",{2:[1500,1500,2626,1650,1750],6:[2626,1250,1300,1250,1300,1300],11:[3900,3626,1500]})
FIG=["Share of abstracts in 11 IS journals with at least one marker word, 2012 to 2026 (OpenAlex, 5,198 abstracts; word list from Kobak et al., 2025)","The Accountable Delegation method"]
pics=[p for p in d.paragraphs if p._p.findall(".//"+qn("w:drawing"))]; assert len(pics)==2
for k,(p,c) in enumerate(zip(pics,FIG),1):
    p.alignment=AL.CENTER; p.paragraph_format.line_spacing=1; p.paragraph_format.keep_with_next=True; nolines(p)
    for e in p._p.iter(qn("wp:extent"),qn("a:ext")):
        if e.get("cx"): s=5731000/int(e.get("cx")); e.set("cy",str(int(int(e.get("cy"))*s))); e.set("cx","5731000")
    q=OE("w:p"); p._p.addnext(q); q=docx.text.paragraph.Paragraph(q,d); q.add_run(f"Figure {k}. ").bold=True; q.add_run(c); q.paragraph_format.line_spacing=1; q.paragraph_format.space_after=Pt(14); q.paragraph_format.space_before=Pt(4)
for r in body.iter("{http://schemas.openxmlformats.org/officeDocument/2006/math}r"):
    pr=OE("w:rPr"); f=OE("w:rFonts"); f.set(qn("w:ascii"),"Cambria Math"); f.set(qn("w:hAnsi"),"Cambria Math"); pr.append(f); r.find("{http://schemas.openxmlformats.org/officeDocument/2006/math}t").addprevious(pr)
ref=False
for p in d.paragraphs:
    if p.style.name.startswith("Heading"): ref=p.text=="References"; 
    elif ref: p.paragraph_format.left_indent=Cm(1.27); p.paragraph_format.first_line_indent=Cm(-1.27); p.paragraph_format.line_spacing=1.5
    elif p.style.name=="Normal" and p.text and not p.paragraph_format.space_after and p.paragraph_format.line_spacing!=1: p.paragraph_format.space_after=Pt(6)
    if p.text in("1. Introduction","References"): p.paragraph_format.page_break_before=True
for p in d.paragraphs:
    if p.text.strip() in("Results.","Hypotheses."): p.paragraph_format.keep_with_next=True
PAT=r"^Pending$|results pending|acceptance pending"
n=0
for p in full(): n+=mark(p,PAT+r"|model version to be added|^To be completed and confirmed.*|\[anonymized link to be added\]|^\[Rows with an asterisk.*")
print("highlighted",n)
page(d.sections[0].footer.paragraphs[0]); d.save(OUT+"manuscript_anonymized.docx")
# online appendix
a=docx.Document("base_appendix.docx"); setup(a); tables(a,ACAP,"A",{4:[1750,2150,3076,2050],6:[2326,950,950,950,950,950,1000,950]})
for p in a.paragraphs:
    if p.style.name=="Normal" and p.text and p.paragraph_format.line_spacing!=1: p.paragraph_format.space_after=Pt(6); p.paragraph_format.line_spacing=1.5
    if p.text.strip()=="Results.": p.paragraph_format.keep_with_next=True
print("highlighted in appendix",sum(mark(docx.text.paragraph.Paragraph(p,a),PAT) for p in a.element.body.iter(qn("w:p"))))
page(a.sections[0].footer.paragraphs[0]); a.save(OUT+"online_appendix_anonymized.docx")
# title page
t=docx.Document(); setup(t,False)
t.add_heading("Can an AI agent vouch for its own work? Verification logs and accountable delegation in IS research",1)
t.add_paragraph("Submission to Information & Management, special issue “Emerging Methods in Information Systems”")
def row(a,b):
    p=t.add_paragraph(); p.paragraph_format.line_spacing=1.5; p.add_run(a+": ").bold=True; r=p.add_run(b); r.font.highlight_color=HL.YELLOW if b[0]=="[" else None
for a in("Author name","Affiliation and address","Email of corresponding author","ORCID"): row(a,"[to be added]")
t.add_heading("Statements",2)
for a in("Funding","Declaration of competing interest","Author contributions","Acknowledgements"): row(a,"[to be completed by the author]")
row("Declaration of generative AI use","See the section with this title in the manuscript.")
page(t.sections[0].footer.paragraphs[0]); t.settings.element.find(qn("w:zoom")).set(qn("w:percent"),"100"); t.save(OUT+"title_page.docx")
