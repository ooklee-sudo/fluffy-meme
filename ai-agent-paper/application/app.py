"""Builds copies of the coding table with planted errors, runs the verifiers, scores the logs.
Usage: app.py run RAW.jsonl CAP COPY...   (COPY: test1..test10, cal, real1..real3)   |   app.py score RAW.jsonl OUT.jsonl"""
import sys,json,re,random,collections,concurrent.futures as cf
sys.path.insert(0,"../agent_pilot"); import run
from run import call,MODELS
from fetch import load,title,A,W
ROWS,REFS=load(); REC=json.load(open("records.json"))
def ck(c): c=re.sub(r"\b([A-Z]\. ?)+","",c.strip("() ")); return A(re.split(r",| et al| & | \d{4}",c)[0]).strip(),(re.search(r"\d{4}\w?",c) or [""])[0]
def rk(x): return A(x.split(",")[0]).strip(),(re.search(r"\((\d{4}\w?)",x) or ["",""])[1]
K=collections.defaultdict(list); [K[rk(x)].append(i) for i,x in enumerate(REFS)]
NAT_A=[i for i,r in enumerate(ROWS) if ck(r["paper"]) not in K]; NAT_Y=[i for i,r in enumerate(ROWS) if r["year"] not in r["paper"]]; NAT_E=[i for i,r in enumerate(ROWS) if not all(r[k] for k in("context","description","analysis"))]
cited={ck(r["paper"]) for r in ROWS}; ORPH=[i for i,x in enumerate(REFS) if rk(x) not in cited]
NATURAL=[("A",i) for i in NAT_A]+[("B",i) for i in NAT_Y+NAT_E]; assert len(NATURAL)==12
REF={i:K[ck(r["paper"])][0] for i,r in enumerate(ROWS) if len(K.get(ck(r["paper"]),[]))==1}
ABS=lambda i:i in REF and REC[REF[i]] and len(REC[REF[i]]["abstract"].split())>40
STAT=re.compile(r"\bstatic\b|simple change|no digital object|physical nudge|(do(es)?|is|are) not (necessarily )?(implicat|rely|leverag|us|depend)\w*( on)? (any )?(\w+ )?digital",re.I); ENV=re.compile(r"sensor|location|real-time|physical (world|environment|surround|context)",re.I)
COMMON={"nudge","nudgi","digit","users","indiv","syste","onlin","desig","websi","infor","effec","influ","techn","using","behav"}
stem=lambda t:{w[:5] for w in W(t) if len(w)>4}-COMMON  # a donor row must not share a topic word with the paper it replaces
def showrec(x,r):
    o={"title":r["title"],"first_author":r["first_author"],"year":r["year"]}
    if r["volume"] and r["first_page"]: o.update(volume=r["volume"],first_page=r["first_page"])
    return o
def natural_c():
    """References whose volume or first page differs from the public record, by program."""
    o=[]
    for j,x in enumerate(REFS):
        r=REC[j]
        if r and r["volume"] and r["first_page"]:
            t=x.split(title(x))[-1]; v=re.search(r", (\d+)\(",t); p=re.search(r", (\d+)(?:[-–]\d+)?\.?$",t)  # stated values only; a missing value is no discrepancy
            if (v and v[1]!=r["volume"]) or (p and p[1] not in(r["first_page"],r["volume"])): o.append(j)
    return o
def agree(j):
    x,r=REFS[j],REC[j]
    if not r or len(W(title(x))^W(r["title"]))>0: return ()
    t=x.split(title(x))[-1]; o=("title",)
    if r["volume"] and r["first_page"] and re.search(rf", {re.escape(r['volume'])}\(",t) and re.search(rf"\b{re.escape(r['first_page'])}[-–]",t): o+=("volume","page")
    return o
REUSED=collections.Counter()
def pick():
    """One draw for all copies. A unit carries the same kind of planted error twice only when candidates run out (REUSED)."""
    g=random.Random("application"); bad={i for _,i in NATURAL}; ok=[i for i in range(len(ROWS)) if i not in bad and i in REF]; g.shuffle(ok); C=["cal"]+[f"test{i}" for i in range(1,11)]; out={c:[] for c in C}; used={c:set() for c in C}
    def deal(kind,cand,n=1):
        cand=[c for c in cand]; g.shuffle(cand); seen=set()
        for c in C:
            for _ in range(n):
                i=next((i for i in cand if i not in seen and i not in used[c]),None)
                if i is None: i=next((i for i in cand if i not in used[c]),None); REUSED[kind]+=1
                if i is None: assert c=="cal",kind; continue
                seen.add(i); used[c].add(i); out[c].append([kind,i])
    # scarce kinds first; the calibration copy may lack a scarce kind
    C=C[1:]+C[:1]
    deal("env_moved",[i for i in ok if ROWS[i]["type"]=="Environment-aware" and ENV.search(ROWS[i]["analysis"])])
    for k in("volume","page"): deal("ref_"+k,[i for i in ok if k in agree(REF[i])])
    deal("ref_title",[i for i in ok if agree(REF[i])]); deal("static_moved",[i for i in ok if ROWS[i]["type"]=="IT-enabled" and STAT.search(ROWS[i]["analysis"])],2)
    deal("content_swapped",[i for i in ok if ABS(i)],3)
    free=lambda i,d:(ck(ROWS[i]["paper"])[0],str(int(ck(ROWS[i]["paper"])[1][:4])+d)) not in K
    plain=[i for i in ok if re.fullmatch(r"\d{4}",ck(ROWS[i]["paper"])[1]) and free(i,1) and free(i,-1)]
    deal("cite_year",plain); deal("cite_name",[i for i in plain if len(ck(ROWS[i]["paper"])[0])>5 and re.match(r"\([A-Z][a-z]{5,}",ROWS[i]["paper"])]); deal("ref_removed",plain); deal("year_column",plain); deal("cell_blank",ok); deal("row_twice",ok); return out
CHECK=dict(cite_year="A",cite_name="A",ref_removed="A",year_column="B",cell_blank="B",row_twice="B",ref_title="C",ref_volume="C",ref_page="C",content_swapped="D",env_moved="E",static_moved="E"); PL=pick()
def build(copy):
    g=random.Random("copy-"+copy); R=[dict(r,o=i) for i,r in enumerate(ROWS)]; F=[{"o":j,"text":x} for j,x in enumerate(REFS)]; E=[]
    for kind,i in PL.get(copy,[]):
        r=R[i]; d=g.choice((-1,1)); e={"kind":kind,"check":CHECK[kind],"row":i}
        if kind=="cite_year": y=ck(r["paper"])[1]; n=str(int(y)+d); r["paper"]=r["paper"].replace(y,n); r["year"]=n
        elif kind=="cite_name": s=re.match(r"\((\w+)",r["paper"])[1]; p=g.randrange(2,len(s)-1); t=s[:p]+s[p+1:]; r["paper"]=r["paper"].replace(s,t,1)
        elif kind=="ref_removed": F[REF[i]]["gone"]=True
        elif kind=="year_column": r["year"]=str(int(r["year"][:4])+d)
        elif kind=="cell_blank": r[g.choice(("context","description","analysis"))]=""
        elif kind=="row_twice": R.append(dict(r,type=g.choice([t for t in dict.fromkeys(x["type"] for x in ROWS) if t!=r["type"]]),twin=True))
        elif kind.startswith("ref_"):
            f=F[REF[i]]; x=f["text"]; t=title(x); rec=REC[REF[i]]
            if kind=="ref_title":
                w=[a for a in re.findall(r"[a-z]{6,}",t)]; a=g.choice(w); b=g.choice([z for y in REFS[:80] for z in re.findall(r"[a-z]{6,}",title(y)) if z not in W(t)]); f["text"]=x.replace(t,re.sub(rf"\b{a}\b",b,t,count=1))
            else:
                v=rec["volume"] if kind=="ref_volume" else rec["first_page"]; h,q=x.split(t); n=str(int(re.sub(r"\D","",v))+g.choice((-2,-1,1,2)) or 3); f["text"]=h+t+(re.sub(rf", {re.escape(v)}\(",f", {n}(",q,count=1) if kind=="ref_volume" else re.sub(rf"\b{re.escape(v)}(?=[-–])",n,q,count=1))
            assert f["text"]!=x,(kind,x); e["ref"]=REF[i]
        elif kind=="content_swapped":
            ab=W(REC[REF[i]]["abstract"]); own=stem(title(REFS[REF[i]])+" "+ROWS[i]["context"]); dn=sorted([k for k in range(len(ROWS)) if not ABS(k) and ROWS[k]["description"] and len(ROWS[k]["context"].split())>=8 and not stem(ROWS[k]["context"])&own],key=lambda k:-len({w for w in W(ROWS[k]["context"]+ROWS[k]["description"]) if len(w)>4}&ab))[:12]; k=g.choice(dn); r["context"],r["description"]=ROWS[k]["context"],ROWS[k]["description"]
        elif kind=="static_moved": r["type"]=g.choice(["Responsive","Profile-driven","Environment-aware"])
        elif kind=="env_moved": r["type"]="IT-enabled"
        E.append(e)
    order=list(dict.fromkeys(x["type"] for x in ROWS)); R.sort(key=lambda r:(order.index(r["type"]),A(r["paper"]))); F=[f for f in F if not f.get("gone")]
    for n,r in enumerate(R): r["id"]=f"N{n+1:03d}"
    for n,f in enumerate(F): f["id"]=f"F{n+1:03d}"
    return R,F,E
DEF="""IT-enabled: digital technology only delivers the nudge; the nudge is static and does not use what is special about digital objects. Responsive: the nudge reacts to what the user does in the interaction. Profile-driven: the nudge is computed from data about the individual, such as past behavior, preferences or traits. Environment-aware: the nudge uses data about the user's physical surroundings, for example from sensors or location, in real time."""
LOG='You are the verifier. You did not prepare this table. Do not skip units and do not rely on the table being right. Return only one JSON object: {"checks":[{"unit":"id","evidence":"short quote or value you compared","ok":true or false,"problem":"only if not ok"}]} with one element per unit.'
J=lambda l:"\n".join(json.dumps(x,ensure_ascii=False) for x in l)
def prompts(R,F):
    I="The table codes papers on digital nudging for a literature review in information systems.\n\n"; row=lambda r,*k:{x:r[x] for x in("id",)+k}
    p={"AB":I+"TABLE\n"+J(row(r,"type","paper","year","context","description","analysis") for r in R)+"\n\nREFERENCES\n"+J({"id":f["id"],"reference":f["text"]} for f in F)+"\n\nRules. Every paper in the table has exactly one matching reference: same first author's surname and same year. Every reference is cited by a row. The year column equals the year in the citation. No cell is empty. Each paper has one row only.\n\n"+LOG+" The units are all rows of the table; add one unit for each reference that no row cites.",
     "C":I+"REFERENCES AND PUBLIC RECORDS\n"+J({"id":f["id"],"reference":f["text"],"record":showrec(f["text"],REC[f["o"]])} for f in F if REC[f["o"]])+"\n\nRules. The title in the reference has the same words as the record. The first author is the same. Volume and first page are the same where the record gives them. Differences in capitals, punctuation, spelling of names, or venue names are no problem. A difference of one or two years between advance and final publication is no problem.\n\n"+LOG+" The units are all references listed.",
     "D":I+"ROWS WITH ABSTRACTS\n"+J({**row(r,"paper","context","description"),"abstract":REC[REF[r["o"]]]["abstract"][:2500]} for r in R if ABS(r["o"]) and not r.get("twin"))+"\n\nRule. Context and description describe the study in the abstract. They may be short, may add details that the abstract lacks, and may use other words. They are wrong only if they describe a different study.\n\n"+LOG+" The units are all rows listed.",
     "E":I+"TYPES\n"+DEF+"\n\nTABLE\n"+J(row(r,"type","context","description","analysis") for r in R)+"\n\nRule. The recorded type follows from the recorded analysis under these definitions. Mark a row as not ok only if the analysis contradicts the type.\n\n"+LOG+" The units are all rows of the table."}
    return p
def job(c,m,k): x,l=call(m,prompts(*build(c)[:2])[k]); return {"copy":c,"model":m,"call":k,"checks":(x or {}).get("checks"),"use":l}
def hit(e,bad,R,F):
    ids={r["id"] for r in R if r["o"]==e["row"]}|({f["id"] for f in F if f["o"]==e.get("ref",REF.get(e["row"]))} if e["check"] in "AC" else set())
    return any(i in str(b.get("unit")) for b in bad for i in ids)
if __name__=="__main__":
    if sys.argv[1]=="run":
        run.CAP=float(sys.argv[3])
        with open(sys.argv[2],"a") as fh,cf.ThreadPoolExecutor(32) as ex:
            for j in cf.as_completed([ex.submit(job,c,m,k) for c in sys.argv[4:] for m in MODELS for k in("AB","C","D","E")]):
                try: r=j.result()
                except BaseException as e: print("FAILED",repr(e),flush=True); continue
                fh.write(json.dumps(r,ensure_ascii=False)+"\n"); fh.flush(); print(r["copy"],r["model"][:14],r["call"],len(r["checks"] or []),flush=True)
        print("cost",round(run.spent,3))
    else:
        D=collections.defaultdict(dict); [D[r["copy"],r["model"]].__setitem__(r["call"],r) for r in map(json.loads,open(sys.argv[2]))]
        for q in D.values():
            for r in q.values():
                for b in r["checks"] or []:
                    if isinstance(b,dict) and "unit" not in b and "id" in b: b["unit"]=b["id"]  # two logs name the field "id"
        with open(sys.argv[3],"w") as o:
            for (c,m),q in sorted(D.items()):
                R,F,E=build(c); bad={k:[b for b in (v["checks"] or []) if isinstance(b,dict) and b.get("ok") is not True] for k,v in q.items()}; un={"AB":R,"C":[f for f in F if REC[f["o"]]],"D":[r for r in R if ABS(r["o"]) and not r.get("twin")],"E":R}
                call_=lambda e:{"A":"AB","B":"AB"}.get(e["check"],e["check"]); T=E+[{"kind":"natural","check":k,"row":i,**({"ref":ORPH[n]} if k=="A" else {})} for n,(k,i) in enumerate(NATURAL)]
                fa={}
                for k,b in bad.items():
                    known=[e for e in T if call_(e)==k or (k=="E" and e["kind"]=="natural" and e["row"] in NAT_E)]; mine={x["id"]:x["o"] for x in un[k]+(F if k=="AB" else [])}
                    fa[k]=[["F" if u[0]=="F" else "N",mine[u]] for b_ in b for u in re.findall(r"[NF]\d{3}",str(b_.get("unit")))[:1] if u in mine and not any(hit(e,[b_],R,F) for e in known) and not (u[0]=="F" and k=="AB" and mine[u] in ORPH)]
                o.write(json.dumps({"copy":c,"model":m,"nat_c":{j:any(f["id"] in str(b.get("unit")) for f in F if f["o"]==j for b in bad["C"]) for j in natural_c()},"failed":[k for k,v in q.items() if not v["checks"]],"complete":{k:all(x["id"] in " ".join(str(b.get("unit")) for b in (q[k]["checks"] or []) if isinstance(b,dict)) for x in un[k]) for k in q},"errors":[{"kind":e["kind"],"check":e["check"],"row":e["row"],"flagged":hit(e,bad[call_(e)],R,F)} for e in T],"other_flags":fa,"cost":sum(x.get("cost") or 0 for v in q.values() for x in v["use"]),"output_tokens":sum(x.get("completion_tokens") or 0 for v in q.values() for x in v["use"])})+"\n")
