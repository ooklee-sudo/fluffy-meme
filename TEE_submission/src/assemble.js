// ---------------- Assembly (journal order: title page; abstract; keywords; main text; acknowledgments;
// declarations; references; appendices; tables on individual pages) ----------------
const WORDS=process.env.WORDS||'[word count]';
const decl=(withAuthor)=>{
  const out=[];
  const sec=(h,t)=>{out.push(H1(h)); (Array.isArray(t)?t:[t]).forEach(x=>out.push(PN(x)));};
  sec('Acknowledgments','None.');
  sec('Funding','No funding was obtained for this work.');
  sec('Disclosure statement', withAuthor?'The author reports there are no competing interests to declare.':'The authors report there are no competing interests to declare.');
  sec('Declaration of generative AI use','[AUTHOR TO CONFIRM] Generative AI (Claude, Anthropic) was used for language editing, manuscript formatting, and assistance in writing and debugging the experiment code and robustness analyses. The author designed the study, derived and checked the propositions and proofs, verified all code and results, and takes full responsibility for the content.');
  sec('Data availability statement','The code, configuration files, and per-seed measurement results that support the findings of this study are openly available at [repository DOI, e.g., Zenodo or Figshare]. The models and the GSM8K data are publicly available from the Hugging Face Hub; the Hub metadata used in Appendix D are public.');
  sec('Ethics statement','This study used only publicly available models and data and involved no human participants, animals, or non-public data; ethics approval was therefore not required.');
  return out;
};
function assemble(withAuthor){
  const D=[];
  const kv=(k,v)=>new Paragraph({spacing:{after:120,line:360},children:[new TextRun({text:k,bold:true}),new TextRun(v)]});
  D.push(new Paragraph({alignment:AlignmentType.CENTER,spacing:{after:360,line:360},children:[new TextRun({text:TITLE,bold:true,size:28})]}));
  if(withAuthor){
    D.push(kv('Author: ','Ook Lee'));
    D.push(kv('Affiliation: ','Department of Information Systems, Hanyang University, Seoul, Republic of Korea'));
    D.push(kv('ORCID: ','[ORCID iD]'));
    D.push(kv('Corresponding author: ','Ook Lee, Department of Information Systems, Hanyang University, Seoul, Republic of Korea. Email: ooklee@hanyang.ac.kr'));
  }
  D.push(kv('Word count: ',WORDS+' (all text, including references, appendices and tables)'));
  D.push(new Paragraph({children:[new PageBreak()]}));
  D.push(H1('Abstract')); D.push(PN(ABSTRACT));
  D.push(new Paragraph({spacing:{before:240,line:480},children:[new TextRun({text:'Keywords: ',bold:true}),new TextRun(KEYWORDS)]}));
  const B=buildBody();
  for(const x of B){ if(x==='__DECL__'){ decl(withAuthor).forEach(y=>D.push(y));
      if(withAuthor){
        D.push(H1('Author contributions (CRediT)'));
        D.push(PN('Ook Lee: conceptualization; methodology; formal analysis; software; investigation; data curation; visualization; writing – original draft; writing – review and editing.'));
        D.push(H1('Biographical note'));
        D.push(PN('Ook Lee is a Professor in the Department of Information Systems at Hanyang University, Seoul, Korea. He received a PhD in Management of Information Systems from Claremont Graduate University, USA. He was previously a faculty member at the University of Queensland, Australia, the University of Nevada, Las Vegas, USA, and North Carolina A&T State University, USA. His research interests are information systems economics, information systems maintenance, large language models, and critical social theory.'));
      }
    } else D.push(x); }
  for(const t of TABLES){
    D.push(new Paragraph({children:[new PageBreak()]}));
    D.push(new Paragraph({children:runs(t.cap),keepNext:true,spacing:{after:120,line:276}}));
    D.push(realTBL(t.tbl[0],t.tbl[1]));
    if(t.note) D.push(new Paragraph({children:runs(t.note),spacing:{before:120,line:276}}));
  }
  return D;
}
