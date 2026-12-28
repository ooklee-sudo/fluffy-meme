"""Analysis fixed in PLAN2.md. Usage: analyze2.py results.jsonl"""
import json,sys,itertools,numpy as np
from collections import Counter
from materials2 import CROSS
R=[json.loads(l) for l in open(sys.argv[1])]; X={(r["seed"],r["model"],r["arm"]):r for r in R}
S=sorted({r["seed"] for r in R}); M=sorted({r["model"] for r in R}); ARMS=["single","generic_review","original_method","revised_method"]
al=lambda r:np.mean(list(r["scores"].values())); cr=lambda r:np.mean([v for e,v in r["scores"].items() if e in CROSS]); un=lambda r:np.mean([v for e,v in r["scores"].items() if e not in CROSS]); nw=lambda r:r["new_errors"]/100
def diff(a,b,f):
    d=np.array([np.mean([f(X[s,m,a])-f(X[s,m,b]) for m in M if (s,m,a) in X]) for s in S]); g=np.random.default_rng(20261228); bt=d[g.integers(0,len(d),(10000,len(d)))].mean(1)
    p=np.mean([abs(np.mean(d*np.array(z)))>=abs(d.mean())-1e-12 for z in itertools.product((1,-1),repeat=len(d))]); return "%.2f [%.2f, %.2f] p=%.3f"%(100*d.mean(),*(100*np.percentile(bt,[2.5,97.5])),p)
print("records",len(R))
for a in ARMS:
    q=[r for r in R if r["arm"]==a]; n=len(q)
    print(f"{a:16} all {sum(sum(r['scores'].values()) for r in q)}/{10*n} = {100*np.mean([al(r) for r in q]):.1f}%  set-level {sum(round(3*cr(r)) for r in q)}/{3*n}  unit-level {sum(round(7*un(r)) for r in q)}/{7*n}  new errors {sum(r['new_errors'] for r in q)} in {sum(r['new_errors']>0 for r in q)} files  output tokens {np.mean([sum(x.get('completion_tokens') or 0 for x in r['log']) for r in q]):.0f}  cost {sum(sum(x.get('cost') or 0 for x in r['log']) for r in q):.2f}  failed stages {sum(r['failed'] for r in q)}")
    print("    not corrected",dict(Counter(e for r in q for e,v in r["scores"].items() if not v)),"largest damage",max(r["new_errors"] for r in q))
for a,b in(("revised_method","generic_review"),("revised_method","original_method"),("revised_method","single"),("generic_review","single")):
    print(a,"-",b); [print("   ",n,diff(a,b,f)) for n,f in(("all errors, pp",al),("set-level, pp",cr),("unit-level, pp",un),("new errors per file",nw))]
for m in M: print(m,{a:(sum(sum(X[s,m,a]["scores"].values()) for s in S if (s,m,a) in X),sum(X[s,m,a]["new_errors"] for s in S if (s,m,a) in X)) for a in ARMS})
fl=Counter()
for (s,m,a),r in X.items():
    if a=="single": 
        for e,v in r["scores"].items():
            if not v: q=X[s,m,"revised_method"]; fl[e,"flagged" if q["flagged"][e] else "not flagged","fixed" if q["scores"][e] else "left"]+=1
print("errors left by the first pass",dict(fl)); print("edits",sum(r.get("edits_applied",0) for r in R),"rejected",sum(r.get("edits_rejected",0) for r in R))
