"""Analysis fixed in PLAN.md. Usage: analyze.py main.jsonl"""
import json,sys,itertools,numpy as np
from collections import defaultdict,Counter
R=[json.loads(l) for l in open(sys.argv[1])]; X={(r["seed"],r["model"],r["arm"]):r for r in R}
ARMS=["single","generic_review","accountable_delegation"]; S=sorted({r["seed"] for r in R}); M=sorted({r["model"] for r in R})
print("records",len(R),"pairs",len(R)/3)
ok=lambda r:sum(v==2 for v in r["scores"].values())/10
def boot(D):
    g=np.random.default_rng(20261228); a=np.array([np.mean(D[s]) for s in S]); b=a[g.integers(0,len(S),(10000,len(S)))].mean(1)
    obs=abs(a.mean()); p=np.mean([abs(np.mean(a*np.array(z)))>=obs-1e-12 for z in itertools.product((1,-1),repeat=len(S))])
    return "%.2f pp [%.2f, %.2f] p=%.3f"%(100*a.mean(),*(100*np.percentile(b,[2.5,97.5])),p)
for a in ARMS:
    q=[r for r in R if r["arm"]==a]; T=sum(sum(x.get("completion_tokens") or 0 for x in r["log"]) for r in q); C=sum(sum(x.get("cost") or 0 for x in r["log"]) for r in q)
    print(f"{a:24} corrected {sum(round(10*ok(r)) for r in q)}/{10*len(q)} = {100*np.mean([ok(r) for r in q]):.2f}%  new errors {sum(r['new_errors'] for r in q)} in {sum(r['new_errors']>0 for r in q)} files  extra output tokens/run {T/len(q):.0f} cost {C:.2f}  failed stages {sum(sum('STAGE FAILED' in str(c) for c in r['changes']) for r in q)}")
    print("   not corrected",dict(Counter(f"{e}:{v}" for r in q for e,v in r["scores"].items() if v!=2)))
for a,b in (("accountable_delegation","generic_review"),("accountable_delegation","single"),("generic_review","single")):
    for nm,f in(("corrected",ok),("new errors",lambda r:r["new_errors"]/100)):
        print(a,"-",b,nm,boot({s:[f(X[s,m,a])-f(X[s,m,b]) for m in M if (s,m,a) in X] for s in S}))
for m in M: print(m,{a:(sum(round(10*ok(X[s,m,a])) for s in S if (s,m,a) in X),sum(X[s,m,a]["new_errors"] for s in S if (s,m,a) in X)) for a in ARMS})
from materials import build
papers=[p for p in json.load(open("../abstracts.json")) if p["type"]=="article"]; fl=Counter()
for s in S:
    seeds=build(s,papers)["seeds"]
    for m in M:
        r=X.get((s,m,"single")); q=X.get((s,m,"accountable_delegation"))
        if not r: continue
        bad=json.loads(q["changes"][-1]); 
        for e,v in r["scores"].items():
            if v!=2:
                h=any(seeds[e] in str(c.get("unit")) for k in bad for c in bad[k]); u=q["checked_units"]
                fl["flagged" if h else "not flagged"]+=1; print("  residual",s,m,e,"score",v,"flagged" if h else "NOT flagged","units checked",u,"final",q["scores"][e],"generic",X[s,m,"generic_review"]["scores"][e])
print("residual errors after first pass",dict(fl))
