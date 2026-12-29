import subprocess,docx,re
from docx.shared import Pt,Inches,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as A
from docx.enum.style import WD_STYLE_TYPE as T
from docx.oxml.ns import qn
from docx.oxml import OxmlElement as O
OUT="Free_AI_Agents_ISR_Manuscript.docx"
subprocess.run(["pandoc","paper.md","-f","markdown-auto_identifiers-implicit_figures","-o",OUT],check=True)
d=docx.Document(OUT); st=d.styles
def S(n,size=12,bold=False,ital=None,ls=2,before=0,after=0,first=0,left=0,al=None,keep=False):
    s=next((x for x in st if x.name.lower()==n.lower()),None) or st.add_style(n,T.PARAGRAPH)
    s.font.name="Times New Roman"; rf=s.element.get_or_add_rPr().get_or_add_rFonts()
    for a in list(rf.attrib):
        if "Theme" in a: del rf.attrib[a]
    for a in("ascii","hAnsi","eastAsia","cs"): rf.set(qn("w:"+a),"Times New Roman")
    s.font.size=Pt(size); s.font.bold=bold; s.font.color.rgb=RGBColor(0,0,0)
    if ital is not None: s.font.italic=ital
    p=s.paragraph_format; p.line_spacing=ls;p.space_before=Pt(before);p.space_after=Pt(after);p.first_line_indent=Inches(first);p.left_indent=Inches(left);p.keep_with_next=keep
    if al is not None:p.alignment=al
    return s
S("Normal");S("Body Text",first=.3);S("First Paragraph");S("Compact",size=10,ls=1,before=2,after=2)
S("Heading 1",14,True,False,2,12,0,keep=True);S("Heading 2",12,True,False,2,6,0,keep=True)
S("Title",16,True,ls=1.2,before=60,after=18,al=A.CENTER);S("Anon",ital=True,ls=1,after=24,al=A.CENTER)
S("AbstractHead",bold=True,ls=1.5,al=A.CENTER,keep=True);S("AbstractText",ls=1.5,after=8)
S("Proposition",ls=2,before=4,after=4,left=.3);S("Note",10,ls=1,before=4,after=14);S("Ref",ls=1.15,after=7,first=-.3,left=.3)
S("Caption2",11,ls=1,before=10,after=6,keep=True)
for s in d.sections:
    s.page_width=Inches(8.5);s.page_height=Inches(11)
    for m in("left_margin","right_margin","top_margin","bottom_margin"):setattr(s,m,Inches(1))
    p=s.footer.paragraphs[0];p.alignment=A.CENTER;r=p.add_run()
    for t,x in(("begin",None),(None," PAGE "),("end",None)):
        e=O("w:fldChar" if t else "w:instrText")
        if t:e.set(qn("w:fldCharType"),t)
        else:e.text=x
        r._r.append(e)
for p in d.paragraphs:
    if re.match(r"(Table|Figure) \d+\. ",p.text) and p.runs and p.runs[0].bold:
        p.style=st["Caption2"]
        if p.text.startswith("Figure"): p.paragraph_format.keep_with_next=True
    if p._p.findall(".//"+qn("w:drawing")): p.alignment=A.CENTER;p.paragraph_format.line_spacing=1;p.paragraph_format.first_line_indent=0;p.paragraph_format.keep_with_next=True
    if p.text=="1. Introduction" or p.text in("References","Appendix. Proofs"): p.paragraph_format.page_break_before=True
    # numbered research questions
    if p.style.name=="Compact": p.style=st["Normal"]
TB=list(d.tables)
import copy
for p in list(d.paragraphs):
    m=re.fullmatch(r"EQNUM(\d)",p.text)
    if not m: continue
    e=p._p.getprevious()
    t=d.add_table(1,3); t.autofit=False
    for g,x in zip(t._tbl.tblGrid.findall(qn("w:gridCol")),(.5,5.5,.5)): g.set(qn("w:w"),str(int(x*1440)))
    for c,x in zip(t.rows[0].cells,(.5,5.5,.5)): c.width=Inches(x); c.vertical_alignment=1; c.paragraphs[0].style=st["Normal"]
    for o in e.findall(".//"+qn("m:oMathPara")): t.cell(0,1).paragraphs[0]._p.append(copy.deepcopy(o))
    t.cell(0,2).paragraphs[0].add_run("(%s)"%m[1]); t.cell(0,2).paragraphs[0].alignment=A.RIGHT
    nx=docx.text.paragraph.Paragraph(p._p.getnext(),d)
    if nx.style.name=='Body Text': nx.paragraph_format.first_line_indent=0
    e.addprevious(t._tbl); e.getparent().remove(e); p._p.getparent().remove(p._p)
def bd(pr,sides):
    b=O("w:tcBorders")
    for s in("top","bottom"):
        if s in sides:
            e=O("w:"+s);[e.set(qn("w:"+k),v) for k,v in(("val","single"),("sz","8"),("space","0"),("color","000000"))];b.append(e)
    pr.append(b)
W=[(1.0,1.3,1.5,1.3,1.4),(1.3,.85,.85,.85,.9,.85,.9),(2.1,.9,.95,.9,.85,.8),(2.5,1.0,1.0,1.0,1.0),(3.1,1.7,1.7),(2.6,1.5,1.2,1.2),(2.5,1.0,1.0,1.0,1.0),(2.5,2.4,1.6)]
for t,w in zip(TB,W):
    n=len(t.rows); t.autofit=False
    tw=t._tbl.tblPr.find(qn("w:tblW")); tw.set(qn("w:type"),"dxa"); tw.set(qn("w:w"),str(int(sum(w)*1440)))
    for g,x in zip(t._tbl.tblGrid.findall(qn("w:gridCol")),w): g.set(qn("w:w"),str(int(x*1440)))
    for row in t.rows:
        for cell,x in zip(row.cells,w): cell.width=Inches(x)
    for i,r in enumerate(t.rows):
        tp=r._tr.get_or_add_trPr();e=O("w:cantSplit");tp.append(e)
        for c in r.cells:
            for p in c.paragraphs:
                p.style=st["Compact"]
                p.paragraph_format.keep_with_next=True
                if i==0:
                    for x in p.runs:x.bold=True
            s=(["top","bottom"] if i==0 else [])+(["bottom"] if i==n-1 else [])
            if s:bd(c._tc.get_or_add_tcPr(),s)
for t in TB:
    x=t._tbl.getnext()
    if x is not None:
        q=docx.text.paragraph.Paragraph(x,d)
        if q.style.name!="Note": q.paragraph_format.space_before=Pt(12)
for s in d.sections: s.gutter=0;s.header_distance=s.footer_distance=Inches(.5)
ORD=["tblStyle","tblpPr","tblOverlap","bidiVisual","tblStyleRowBandSize","tblStyleColBandSize","tblW","jc","tblCellSpacing","tblInd","tblBorders","shd","tblLayout","tblCellMar","tblLook","tblCaption","tblDescription"]
for t in d.tables:
    pr=t._tbl.tblPr; pr[:]=sorted(pr,key=lambda e:ORD.index(e.tag.split("}")[1]))
z=d.settings.element.find(qn("w:zoom"))
if z is not None: d.settings.element.remove(z)
cp=d.core_properties;cp.author="";cp.last_modified_by="";cp.title="When Free Agents Call the Government"
ALT=["Line chart: without a remedy, welfare rises then falls below direct calling as cost per attempt approaches zero; a per-attempt charge and a cap of four stay high.","Two line charts: self-help rises with the price per attempt; welfare peaks where the price equals the handling cost and then falls."]
for x,a in zip(d.inline_shapes,ALT): x._inline.docPr.set("descr",a)
d.save(OUT)
