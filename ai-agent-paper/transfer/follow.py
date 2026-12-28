"""Follow-up on references without a volume. follow.py lists | run RAW CAP | score RAW... """
import sys,json,glob,random,re,collections,concurrent.futures as cf
import app,run
from app import text,prompt,call,MODELS
from forms import truth,forms
app.text=lambda r: f'{r["author"]} ({r["year"]}). {r["article-title"]}. {r.get("journal-title") or ""}, '+(f'{r["volume"]}, ' if r.get("volume") else "")+f'{r["first-page"]}.'
KEEP={"page_one","page_one_for_article_number","page_other","article_number_or_id","page_typo"}; N={}
for f in sorted(glob.glob("cache/novol_*.json")):
    P,T=json.load(open(f))
    for x in P:
        d=x["ref"]["DOI"].lower(); t=truth(T[d]) if d in T else None
        if t:
            o=forms({**x["ref"],"volume":t["volume"]},t)
            if len(o)==1 and o[0] in KEEP: N.setdefault(d,{"ref":x["ref"],"record":t,"form":"natural_no_volume"})
used={u["ref"]["DOI"].lower() for U in app.L.values() for u in U}|set(N); pool=[x for x in app.CD+app.CH if x["ref"]["DOI"].lower() not in used and x["record"]["first_page"]!="1"]
s={}; [s.setdefault(x["ref"]["DOI"].lower(),x) for x in pool]; pool=[s[k] for k in sorted(s)]; h=random.Random("follow"); h.shuffle(pool); L={}; NL=list(N.values()); h.shuffle(NL)
def mk(name,E): U=[{**y,"form":y.get("form")} for y in E]+[{"ref":x["ref"],"record":x["record"],"form":None} for x in (pool.pop() for _ in range(60-len(E)))]; h.shuffle(U); L[name]=[{**u,"id":f"F{i+1:03d}"} for i,u in enumerate(U)]
for k in range(6): mk(f"planted{k}",[{"ref":{**{a:b for a,b in x["ref"].items() if a!="volume"},"first-page":"1"},"record":x["record"],"form":"planted_no_volume"} for x in (pool.pop() for _ in range(10))])
for k in range(2): mk(f"natural{k}",NL[k::2])
def job(n,m): x,l=call(m,app.prompt(L[n])); return {"list":n,"model":m,"checks":(x or {}).get("checks"),"use":l}
if __name__=="__main__":
    if sys.argv[1]=="lists": print({k:sum(bool(u["form"]) for u in U) for k,U in L.items()}); [print(app.text(u["ref"])[-110:],"|",u["record"]["volume"],u["record"]["first_page"]) for k in("natural0","natural1","planted0") for u in L[k] if u["form"]]
    elif sys.argv[1]=="run":
        run.CAP=float(sys.argv[3])
        import os; have={(r["list"],r["model"]) for r in map(json.loads,open(sys.argv[2]))} if os.path.exists(sys.argv[2]) else set()
        with open(sys.argv[2],"a") as fh,cf.ThreadPoolExecutor(32) as ex:
            for j in cf.as_completed([ex.submit(job,n,m) for n in L for m in MODELS if (n,m) not in have]): fh.write(json.dumps(j.result(),ensure_ascii=False)+"\n"); fh.flush()
        print("cost",round(run.spent,3))
    else:
        T=collections.defaultdict(lambda:[0,0]); cost=fa=inc=null=0; cases=collections.Counter(); named=collections.Counter()
        with open("scores_follow.jsonl","w") as o:
          for f in sys.argv[2:]:
            for r in map(json.loads,open(f)):
                c={str(b.get("unit",b.get("id"))):b for b in r["checks"] or [] if isinstance(b,dict)}; null+=r["checks"] is None; cost+=sum(x.get("cost") or 0 for x in r["use"]); E=[]
                for u in L[r["list"]]:
                    b=c.get(u["id"]); inc+=b is None; fl=bool(b) and b.get("ok") is not True
                    if u["form"]:
                        t=T[u["form"],r["model"]]; t[0]+=fl; t[1]+=1; E.append(fl); cases[u["form"],r["list"],u["id"]]+=fl
                        if b and not fl: named[u["form"],bool(re.search(r"advance|online|article (id|number)|no volume|omit|absent|not (stated|given)|missing",f"{b.get('evidence')} {b.get('problem')}",re.I)) or u["record"]["first_page"] in str(b.get("evidence"))]+=1
                    else: fa+=fl
                o.write(json.dumps({"list":r["list"],"model":r["model"],"flagged":E})+"\n")
        print("failed",null,"units without a check",inc,"false alarms",fa,"cost",round(cost,3))
        for k,v in sorted(T.items()): print(*k,f"{v[0]}/{v[1]} = {100*v[0]/v[1]:.0f}%")
        for f in("planted_no_volume","natural_no_volume"): a=[v for k,v in T.items() if k[0]==f]; x=[v for k,v in cases.items() if k[0]==f]; import numpy as np; g=np.random.default_rng(3); b=[np.mean(g.choice(x,len(x)))/12*100 for _ in range(10000)]; print(f,sum(v[0] for v in a),"/",sum(v[1] for v in a),f"{np.mean(x)/.12:.1f} [{np.percentile(b,2.5):.1f}, {np.percentile(b,97.5):.1f}] by reference")
        print("passed, (form, difference named)",dict(named))
