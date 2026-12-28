"""Analysis fixed in PLAN.md. Usage: analyze.py scores.jsonl U"""
import json,sys,numpy as np
from collections import defaultdict
R=[json.loads(l) for l in open(sys.argv[1])]; u=float(sys.argv[2]); g=np.random.default_rng(20270102); arm=lambda r:r["list"].rstrip("0123456789"); R=[r for r in R if arm(r)!="cal"]; M=sorted({r["model"] for r in R}); AR=["imagined","sampled","natural"]
VOID=("sampled9",)  # one planted author swap changed nothing: both authors are named Kim
print("runs",len(R),"failed",sum(r["failed"] for r in R),"incomplete",sum(not r["complete"] for r in R),"false alarms",sum(r["false_alarms"] for r in R),"of",sum(r["clean"] for r in R),"cost",round(sum(r["cost"] for r in R),2))
def dat(skip):
    D={}
    for a in AR:
        L=sorted({r["list"] for r in R if arm(r)==a}); D[a]=np.array([[[sum(e["flagged"] for r in R if r["list"]==l and r["model"]==m for e in r["errors"] if e["form"] not in skip),sum(e["form"] not in skip for r in R if r["list"]==l and r["model"]==m for e in r["errors"])] for m in M] for l in L],float)
    return D
def rep(name,skip):
    D=dat(skip); print("\n==",name); rate={}; bo={}
    for a in AR: x=D[a]; w=g.integers(0,len(x),(10000,len(x))); s=x[w].sum(1); rate[a]=x.sum(0)[:,0]/np.maximum(x.sum(0)[:,1],1); bo[a]=s[...,0]/np.maximum(s[...,1],1); print(f"{a:9}",*(f"{m.split('/')[1][:14]} {int(x.sum(0)[i,0])}/{int(x.sum(0)[i,1])}={100*rate[a][i]:.0f}% " for i,m in enumerate(M)),f"all {100*x[...,0].sum()/x[...,1].sum():.1f}%")
    ci=lambda v,b:f"{100*v:6.1f} [{100*np.percentile(b,2.5):.1f}, {100*np.percentile(b,97.5):.1f}]"; q=lambda r,a:np.abs(r[a]-r["natural"]).mean(-1)
    for a in AR[:2]: print(a,"mean absolute gap",ci(q(rate,a),q(bo,a)),"per model",(100*(rate[a]-rate["natural"])).round(1))
    d=q(bo,"imagined")-q(bo,"sampled"); print("H1 gap imagined - sampled",ci(q(rate,"imagined")-q(rate,"sampled"),d),"holds" if np.percentile(d,2.5)>0 else "fails")
    print("H2","holds" if (np.abs(rate["sampled"]-rate["natural"])<=.10).all() else "fails"); b=(1-u)*rate["sampled"]; print("H3 bound",(100*b).round(1),"holds" if (b<=rate["natural"]).all() else "fails")
    for a in AR[:2]:
        ok=rate[a]>=.9; n=D["natural"].sum(0); mi=lambda z:f"{int((n[z,1]-n[z,0]).sum())}/{int(n[z,1].sum())}"; print("H4 accept on",a,[m.split("/")[1] for m,o in zip(M,ok) if o],"missed natural: accepted",mi(ok),"rejected",mi(~ok))
rep("all forms",()); V=json.loads(json.dumps(R))
for r in R:
    if r["list"] in VOID: i=next(i for i,e in enumerate(r["errors"]) if e["form"]=="author_coauthor_first"); del r["errors"][i]
rep("all forms, without the one plant that changed nothing (correction)",())
rep("without the form '1 in place of an article number' (exploratory)",("page_one_for_article_number",))
F=defaultdict(lambda:[0,0]); [F[(arm(r),e["form"])].__setitem__(slice(None),[F[(arm(r),e["form"])][0]+e["flagged"],F[(arm(r),e["form"])][1]+1]) for r in R for e in r["errors"]]
print(); [print(k,v[0],"/",v[1]) for k,v in sorted(F.items())]
