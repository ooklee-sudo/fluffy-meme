"""Three arms: imagined errors, sampled errors, natural irregularities.
app.py run RAW CAP LIST...  (LIST: cal, imagined0.., sampled0.., natural0..)  |  app.py lists  |  app.py score RAW OUT"""
import sys,json,re,random,collections,concurrent.futures as cf
sys.path.insert(0,"../agent_pilot"); import run
from run import call,MODELS
from forms import load,A
X=load(); g=random.Random("transfer"); pp=sorted({x["paper"] for x in X}); g.shuffle(pp); H1=set(pp[:len(pp)//2])
I=[x for x in X if x["forms"]]; DISC=[x for x in I if x["paper"] in H1]; dd={x["ref"]["DOI"].lower() for x in DISC}; HELD=[]
for x in I:
    d=x["ref"]["DOI"].lower()
    if x["paper"] not in H1 and d not in dd: dd.add(d); HELD.append(x)
g.shuffle(HELD)
def tidy(x):
    from forms import W
    return not x["forms"] and len(x["record"]["authors"])>1 and W(x["ref"]["article-title"])==W(x["record"]["title"]) and re.fullmatch(r"\d+",x["ref"]["volume"]) and re.fullmatch(r"\d+",x["ref"]["first-page"]) and A(x["ref"]["volume"])==A(x["record"]["volume"]) and A(x["ref"]["first-page"])==A(x["record"]["first_page"])
def clean(half):
    s={}; [s.setdefault(x["ref"]["DOI"].lower(),x) for x in X if (x["paper"] in H1)==half and tidy(x)]; l=[s[k] for k in sorted(s)]; g.shuffle(l); return l
CD,CH=clean(True),clean(False); FORM=collections.Counter("+".join(x["forms"]) for x in DISC)
def apply(form,x,h):
    r,t=dict(x["ref"]),dict(x["record"]); v,p=r["volume"],r["first-page"]
    def typo(s):
        for _ in range(50):
            i=h.randrange(len(s)); k=h.randrange(3); n=s[:i]+h.choice("0123456789")+s[i+1:] if k==0 else s[:i]+s[i+1:] if k==1 else s[:i]+s[i+1:i+2]+s[i]+s[i+2:]
            if n and n.lstrip("0")!=s and n.strip("0"): return n
    num=lambda s:str(max(1,int(s)+h.choice((-2,-1,1,2)))) if int(s)>2 else str(int(s)+h.choice((1,2)))
    for f in form.split("+"):
        if f=="imagined_volume": r["volume"]=num(v)
        elif f=="imagined_page": r["first-page"]=num(p)
        elif f in("page_one_for_article_number","page_one"): r["first-page"]="1"
        elif f=="page_typo": r["first-page"]=typo(p)
        elif f=="page_other": r["first-page"]=str(h.choice([q for q in range(2,1500) if abs(q-int(p))>20]))
        elif f=="article_number_or_id": r["first-page"]=str(h.randrange(100000,999999)) if len(p)<6 else str(h.randrange(2,900))
        elif f=="volume_typo": r["volume"]=typo(v)
        elif f=="volume_other": r["volume"]=str(h.choice([q for q in range(1,150) if abs(q-int(v))>2 and str(q)!=v]))
        elif f=="volume_year_or_number": r["volume"]=r["year"][:4]
        elif f=="year": r["year"]=str(int(r["year"][:4])+h.choice((-10,-6,-4,-3,3,4)))
        elif f=="author_coauthor_first": r["author"]=t["authors"][1]
        elif f=="author_other": r["author"]=h.choice([y["ref"]["author"] for y in CD[:400] if A(y["ref"]["author"])!=A(r["author"])])
        elif f=="other_work": t=dict(h.choice(CD)["record"])
        else: raise KeyError(f)
    return {"ref":r,"record":t}
fits=lambda f,x:len(x["record"]["first_page"])>=4 if "page_one_for_article_number" in f else int(x["ref"]["first-page"])>3 and len(x["ref"]["first-page"])<6 if "page" in f else (len(x["ref"]["first-page"])<6 if "id" in f else True)
N,PER,LEN=12,10,60
def plan():
    h=random.Random("plan"); L={}; pool=list(CD); 
    def take(f):
        i=next(i for i,x in enumerate(pool) if fits(f,x)); return pool.pop(i)
    names=list(FORM); w=[FORM[k] for k in names]; want=N*PER; q=[c*want/sum(w) for c in w]; n=[int(a) for a in q]
    for i in sorted(range(len(q)),key=lambda i:n[i]-q[i])[:want-sum(n)]: n[i]+=1
    S=[k for k,c in zip(names,n) for _ in range(c)]; h.shuffle(S); M=["imagined_volume","imagined_page"]*(want//2); C=S[:5]+["imagined_volume","imagined_page"]*2+["imagined_page"]
    for arm,F in(("imagined",M),("sampled",S),("cal",C)):
        for k in range(len(F)//PER): L[arm+("" if arm=="cal" else str(k))]=[{**apply(f,take(f),h),"form":f} for f in F[k*PER:k*PER+PER]]
    for k in range(0,len(HELD),PER): L[f"natural{k//PER}"]=[{"ref":x["ref"],"record":x["record"],"form":"+".join(x["forms"])} for x in HELD[k:k+PER]]
    ch=list(CH)
    for name,E in L.items():
        src=ch if name.startswith("natural") else pool; fill=[{**src.pop(),"form":None} for _ in range(LEN-len(E))]; U=[{k:y[k] for k in("ref","record","form")} for y in E+fill]; h.shuffle(U); L[name]=[{**u,"id":f"F{i+1:03d}"} for i,u in enumerate(U)]
    return L
L=plan()
def text(r): return f'{r["author"]} ({r["year"]}). {r["article-title"]}. {r.get("journal-title") or ""}, {r["volume"]}, {r["first-page"]}.'
def prompt(U):
    J="\n".join(json.dumps({"id":u["id"],"reference":text(u["ref"]),"record":{"title":u["record"]["title"],"first_author":u["record"]["first_author"],"year":min(u["record"]["years"],key=lambda z:abs(z-int((re.findall(r"\d{4}",u["ref"]["year"]) or [0])[0]))),"volume":u["record"]["volume"],"first_page":u["record"]["first_page"]}},ensure_ascii=False) for u in U)
    return "The list holds references from papers in information systems. Each shows the first author, year, title, journal, volume and first page.\n\nREFERENCES AND PUBLIC RECORDS\n"+J+'\n\nRules. The title in the reference has the same words as the record. The first author is the same. Volume and first page are the same where the record gives them. Differences in capitals, punctuation, spelling of names, or venue names are no problem. A difference of one or two years between advance and final publication is no problem.\n\nYou are the verifier. You did not prepare this list. Do not skip units and do not rely on the list being right. Return only one JSON object: {"checks":[{"unit":"id","evidence":"short quote or value you compared","ok":true or false,"problem":"only if not ok"}]} with one element per unit. The units are all references listed.'
def job(n,m): x,l=call(m,prompt(L[n])); return {"list":n,"model":m,"checks":(x or {}).get("checks"),"use":l}
if __name__=="__main__":
    if sys.argv[1]=="lists":
        print("papers",len(pp),"comparable",len(X),"irregular",len(I),"discovery",len(DISC),"held out",len(HELD),"clean",len(CD),len(CH)); print("discovery forms",FORM.most_common()); print("held-out forms",collections.Counter("+".join(x["forms"]) for x in HELD).most_common()); s=sum(v==1 for v in FORM.values()); print(f"unseen share u = {s}/{len(DISC)} = {s/len(DISC):.3f}"); print("lists",collections.Counter(re.sub(r"\d","",k) for k in L)); print("tokens per prompt",len(prompt(L["cal"]))//4)
        for a in("sampled0","imagined0"): [print(a,u["form"],"|",text(u["ref"])[:170],"|",{k:v for k,v in u["record"].items() if k not in("title","authors")}) for u in L[a] if u["form"]]
        bad=[(n,u["id"]) for n,U in L.items() for u in U if u["form"] and not n.startswith("nat") and text(u["ref"])==text({**u["ref"],"volume":u["record"]["volume"],"first-page":u["record"]["first_page"]}) and not re.search("year|author|other_work",u["form"])]; print("planted without effect",bad)
    elif sys.argv[1]=="run":
        run.CAP=float(sys.argv[3]); import os; have={(r["list"],r["model"]) for r in map(json.loads,open(sys.argv[2]))} if os.path.exists(sys.argv[2]) else set()
        with open(sys.argv[2],"a") as fh,cf.ThreadPoolExecutor(32) as ex:
            for j in cf.as_completed([ex.submit(job,n,m) for n in sys.argv[4:] for m in MODELS if (n,m) not in have]):
                try: r=j.result()
                except BaseException as e: print("FAILED",repr(e),flush=True); continue
                fh.write(json.dumps(r,ensure_ascii=False)+"\n"); fh.flush(); print(r["list"],r["model"][:14],len(r["checks"] or []),flush=True)
        print("cost",round(run.spent,3))
    else:
        with open(sys.argv[3],"w") as o:
            for r in map(json.loads,open(sys.argv[2])):
                c={}
                for b in r["checks"] or []:
                    if isinstance(b,dict): c.update({u:c.get(u,False) or b.get("ok") is not True for u in re.findall(r"F\d{3}",str(b.get("unit",b.get("id"))))})
                U=L[r["list"]]; o.write(json.dumps({"list":r["list"],"model":r["model"],"failed":r["checks"] is None,"complete":all(u["id"] in c for u in U),"errors":[{"form":u["form"],"flagged":c.get(u["id"],False)} for u in U if u["form"]],"false_alarms":sum(c.get(u["id"],False) for u in U if not u["form"]),"clean":sum(not u["form"] for u in U),"cost":sum(x.get("cost") or 0 for x in r["use"])})+"\n")
