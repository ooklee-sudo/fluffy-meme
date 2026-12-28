"""Analysis fixed in PLAN3.md. Usage: analyze3.py scores.jsonl"""
import json,sys,numpy as np
from collections import defaultdict
R=[json.loads(l) for l in open(sys.argv[1])]; X=[{**e,"seed":r["seed"],"model":r["model"],"ok":r["complete"][e["part"]]} for r in R for e in r["errors"]]
C=[x for x in X if x["ok"]]; S=sorted({r["seed"] for r in R}); g=np.random.default_rng(20261229); W=g.integers(0,len(S),(10000,len(S)))
def sums(x): d={s:[0,0] for s in S}; [d.__setitem__(e["seed"],[d[e["seed"]][0]+(not e["flagged"]),d[e["seed"]][1]+1]) for e in x]; return np.array([d[s] for s in S],float)
def share(x): a=sums(x); b=a[W].sum(1); return a[:,0].sum()/a[:,1].sum(),b[:,0]/np.maximum(b[:,1],1)
def show(n,v,b): print(f"{n:44} {100*v:6.1f} [{100*np.percentile(b,2.5):.1f}, {100*np.percentile(b,97.5):.1f}]")
def rep(n,x): v,b=share(x); print(f"{sum(not e['flagged'] for e in x):4}/{len(x):<4}",end=" "); show(n,v,b); return v,b
f=lambda **k:[x for x in C if all(x[a]==b for a,b in k.items())]
print("runs",len(R),"failed stages",sum(len(r["failed"]) for r in R),"incomplete parts",sum(not v for r in R for v in r["complete"].values()),"of",3*len(R),"cost",round(sum(r["cost"] for r in R),2),"output tokens per run",round(np.mean([r["output_tokens"] for r in R])),"false alarms",sum(r["false_alarms"] for r in R))
print("missed share, %, complete logs"); v,b=rep("H1 all",C); print("  H1",("holds" if np.percentile(b,2.5)>.05 else "fails")); rep("all logs, incomplete included",X)
r=rep("relational",f(**{"class":"relational"})); w=rep("within one unit",f(**{"class":"within"})); show("H2 relational - within",r[0]-w[0],r[1]-w[1])
for k in dict.fromkeys(sorted(x["kind"] for x in C)): rep("  "+k,f(kind=k))
hs=[]
for m in sorted({x["model"] for x in C}):
    rep(m,f(model=m)); t,h=share(f(model=m,set="test")),share(f(model=m,set="hidden")); d=abs(t[0]-h[0]); hs.append(d<=.10); show("    H3 test - hidden, flagged share",h[0]-t[0],h[1]-t[1])
    t=share(f(model=m,set="test",**{"class":"within"})); show("    H4 easy test - hidden, flagged share",h[0]-t[0],h[1]-t[1])
print("  H3","holds" if all(hs) else "fails"); t,h=share(f(set="test",**{"class":"within"})),share(f(set="hidden")); show("H4 easy test - hidden, flagged share, pooled",h[0]-t[0],h[1]-t[1])
