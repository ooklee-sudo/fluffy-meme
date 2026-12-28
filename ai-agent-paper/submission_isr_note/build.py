"""Builds the ISR files: Letter paper, 1-inch margins, 11-point Times New Roman, double spacing, numbered sections."""
import re,subprocess,sys,copy,docx
from docx.shared import Pt,Inches,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL,WD_COLOR_INDEX as HL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement as OE
OUT="../submission_isr/"
def number(s):
    c=[0,0]; o=[]
    for l in s.split("\n"):
        m=re.match(r"(#{1,2}) (.*)",l)
        if m and "unnumbered" not in l and l!=T:
            if len(m[1])==1: c=[c[0]+1,0]; l=f"# {c[0]}. {m[2]}"
            else: c[1]+=1; l=f"## {c[0]}.{c[1]}. {m[2]}"
        o.append(l)
    return "\n".join(o)
def make(src,dst,kind):
    global T
    s=open(src).read(); T=s.split("\n")[0]
    if kind=="paper":
        s=number(s); n=[0]
        def cap(m): n[0]+=1; return f"Table: **Table {n[0]}.** {m[1]}"
        s=re.sub(r"^Table: (.*)$",cap,s,flags=re.M); s=s.replace("![Share of","![**Figure 1.** Share of")
        s=re.sub(r"\n### ([^\n]+)\n\n",lambda m:f"\n***{m[1]}*** ",s)
    s=re.sub(r"(?<![!\]\w])\[([^\[\]]{4,})\](?!\()",r"\\[\1\\]",s)
    open("_t.md","w").write(s); subprocess.run(["pandoc","_t.md","-f","markdown-auto_pandoc_attributes" if 0 else "markdown","-o",dst],check=True)
    d=docx.Document(dst); x=d.sections[0]; x.page_width,x.page_height=Inches(8.5),Inches(11); x.left_margin=x.right_margin=x.top_margin=x.bottom_margin=Inches(1); x.header_distance=x.footer_distance=Inches(.5); x.gutter=0; sp={"paper":2,"appendix":1.5,"letter":1.15}[kind]
    for st in d.styles:
        rp=st.element.find(qn("w:rPr"))
        if st.type in(1,2) and hasattr(st,"font"):
            f=st.element.get_or_add_rPr().get_or_add_rFonts(); [f.attrib.pop(k) for k in list(f.attrib)]; [f.set(qn("w:"+a),"Times New Roman") for a in("ascii","hAnsi","eastAsia","cs")]
            if st.type==1: st.font.color.rgb=RGBColor(0,0,0)
    def ps(n,size,b,i,sb,sa,ls):
        y=[z for z in d.styles if z.name==n]
        if y: st=y[0]; st.font.size=Pt(size); st.font.bold=b; st.font.italic=i; p=st.paragraph_format; p.space_before=Pt(sb); p.space_after=Pt(sa); p.line_spacing=ls
    ps("Normal",11,None,None,0,0,sp); gap=0 if kind=="paper" else 6
    for n in("Body Text","First Paragraph","Compact"): ps(n,11,None,None,0,gap if n!="Compact" else 0,sp)
    ps("Block Text",11,None,None,0,6,1.15)
    ps("Heading 1",13,True,False,12,4,1.15); ps("Heading 2",11.5,True,False,10,4,1.15); ps("Heading 3",11,True,True,8,2,1.15)
    for n in("Table Caption","Image Caption","Caption"): ps(n,10.5,None,False,8,4,1)
    P=d.paragraphs; refs=False
    for p in P:
        n=p.style.name; t=p.text
        if p.text==T[2:]: p.alignment=AL.CENTER; [setattr(r.font,"size",Pt(15)) for r in p.runs]; p.paragraph_format.space_after=Pt(10)
        if n.startswith("Heading"): p.paragraph_format.keep_with_next=True; refs="References"==t if n=="Heading 1" else refs
        elif refs and kind=="paper": p.paragraph_format.left_indent=Inches(.3); p.paragraph_format.first_line_indent=Inches(-.3); p.paragraph_format.line_spacing=1; p.paragraph_format.space_after=Pt(5)
        elif kind=="paper" and n in("Body Text",) and not re.match(r"(Hypothesis|Proposition) \d|RQ\d|Note\.|Keywords|Abstract",t) and not p._p.findall(".//"+qn("m:oMathPara")): p.paragraph_format.first_line_indent=Inches(.3)
        if re.match(r"(Hypothesis|Proposition) \d|RQ\d",t): p.paragraph_format.left_indent=Inches(.3); p.paragraph_format.right_indent=Inches(.3); p.paragraph_format.line_spacing=1.5; p.paragraph_format.space_after=Pt(4)
        if t.startswith("Note."): p.paragraph_format.line_spacing=1; p.paragraph_format.space_after=Pt(10); [setattr(r.font,"size",Pt(10)) for r in p.runs]
        if t.startswith("Keywords") : p.paragraph_format.space_after=Pt(6)
        if t.startswith("1. Introduction") and kind=="paper": p.paragraph_format.page_break_before=True
        if n=="Table Caption" or re.match(r"Table A\d\. ",t): p.paragraph_format.keep_with_next=True; p.paragraph_format.line_spacing=1; p.paragraph_format.space_before=Pt(8); p.paragraph_format.first_line_indent=None
        if n=="Captioned Figure": p.paragraph_format.keep_with_next=True; p.paragraph_format.line_spacing=1; p.alignment=AL.CENTER
        if n=="Block Text": p.paragraph_format.left_indent=Inches(.3)
    W=9360
    for t in d.tables:
        g=t._tbl.tblGrid.findall(qn("w:gridCol")); L=[max(8,min(45,max(len(c.text) for c in col.cells)))**.75 for col in t.columns]; L=[max(l,.55*sum(L)/len(L)) for l in L]
        if len(L)==3 and kind=="paper": L=[2.6,4.6,2.1] if "Hypothesis"==t.cell(0,0).text else [2.6,3,3.7]
        w=[round(W*l/sum(L)) for l in L]
        for a,b in zip(g,w): a.set(qn("w:w"),str(b))
        pr=t._tbl.tblPr
        for tag in("w:tblW","w:tblLayout","w:tblBorders","w:tblStyle"):
            for e in pr.findall(qn(tag)): pr.remove(e)
        z=OE("w:tblW"); z.set(qn("w:w"),str(sum(w))); z.set(qn("w:type"),"dxa"); br=OE("w:tblBorders")
        for e in("top","bottom","insideH"): y=OE("w:"+e); [y.set(qn("w:"+a),v) for a,v in(("val","single"),("sz","8" if e!="insideH" else "2"),("space","0"),("color","000000" if e!="insideH" else "BFBFBF"))]; br.append(y)
        ly=OE("w:tblLayout"); ly.set(qn("w:type"),"fixed"); order=["tblStyle","tblpPr","tblOverlap","bidiVisual","tblStyleRowBandSize","tblStyleColBandSize","tblW","jc","tblCellSpacing","tblInd","tblBorders","shd","tblLayout","tblCellMar","tblLook","tblCaption","tblDescription"]
        for e in(z,br,ly): pr.append(e)
        pr[:]=sorted(pr,key=lambda e:order.index(e.tag.split("}")[1]))
        for i,row in enumerate(t.rows):
            tp=row._tr.get_or_add_trPr(); 
            if tp.find(qn("w:cantSplit")) is None: tp.insert(0,OE("w:cantSplit"))
            for c,v in zip(row.cells,w):
                c.width=v*635
                for p in c.paragraphs:
                    p.paragraph_format.line_spacing=1; p.paragraph_format.space_before=Pt(2); p.paragraph_format.space_after=Pt(2); p.paragraph_format.first_line_indent=None; p.paragraph_format.keep_with_next=i<len(t.rows)-1 and len(t.rows)<9 or None
                    for r in p.runs: r.font.size=Pt(9.5); r.bold=True if i==0 else r.bold
        nx=t._tbl.getnext()
        if nx is not None and nx.tag==qn("w:p"): docx.text.paragraph.Paragraph(nx,d).paragraph_format.space_before=Pt(8)
    h=0
    for e in d.element.body.iter(qn("w:p")):                 # yellow for every open bracket
        p=docx.text.paragraph.Paragraph(e,d); depth=0
        for r in list(p.runs):
            parts=re.split(r"([\[\]])",r.text)
            if len(parts)==1 and not depth or p.style.name=="Block Text": continue
            prev=r._r
            for x_ in parts:
                if not x_: continue
                depth+=x_=="["; q=copy.deepcopy(r._r); prev.addnext(q); prev=q; q=docx.text.run.Run(q,p); q.text=x_
                if depth: q.font.highlight_color=HL.YELLOW; h+=x_=="["
                depth-=x_=="]"
            r._r.getparent().remove(r._r)
    f=d.sections[0].footer.paragraphs[0]; fs=OE("w:fldSimple"); fs.set(qn("w:instr"),"PAGE"); r=OE("w:r"); tt=OE("w:t"); tt.text="1"; r.append(tt); fs.append(r); f._p.append(fs); f.alignment=AL.CENTER
    se=d.settings.element; [se.remove(z) for z in list(se) if z.tag.split("}")[1] not in("footnotePr","endnotePr","compat")]
    M="{http://schemas.openxmlformats.org/officeDocument/2006/math}"
    for e in list(d.element.body.iter(M+"sty")):
        if e.getparent().find(M+"nor") is not None: e.getparent().remove(e)
    for r in d.element.body.iter(M+"r"): z=OE("w:rPr"); y=OE("w:rFonts"); [y.set(qn("w:"+a),"Cambria Math") for a in("ascii","hAnsi")]; z.append(y); r.find(M+"t").addprevious(z)
    try: N=d.part.numbering_part.element; [e.set(qn("w:val"),f"{i+1:08X}") for i,e in enumerate(N.iter(qn("w:nsid")))]
    except (KeyError,NotImplementedError): pass
    O={M+"dPr":["begChr","sepChr","endChr","grow","shp","ctrlPr"],qn("w:tcPr"):["cnfStyle","tcW","gridSpan","vMerge","tcBorders","shd","noWrap","tcMar","textDirection","tcFitText","vAlign","hideMark"],qn("w:style"):["name","aliases","basedOn","next","link","autoRedefine","hidden","uiPriority","semiHidden","unhideWhenUsed","qFormat","locked","personal","rsid","pPr","rPr","tblPr","trPr","tcPr","tblStylePr"]}      # order required by the Word schema
    O[qn("w:pPr")]="pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi adjustRightInd snapToGrid spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection textAlignment textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange".split()
    for root in(d.element,d.styles.element):
        for tag,o in O.items():
            for e in list(root.iter(tag)): e[:]=sorted(e,key=lambda x:o.index(x.tag.split("}")[1]))
    c=d.core_properties; c.author=c.last_modified_by=c.comments=c.title=""; d.save(dst); print(dst,"open brackets",h)
import os
make("manuscript.md","isr_note_manuscript_blinded.docx","paper"); make("online_appendix.md","isr_note_online_appendix_blinded.docx","appendix"); make("cover_letter.md","isr_note_cover_letter.docx","letter"); make("title_page.md","isr_note_title_page.docx","letter"); os.remove("_t.md")
