"""Analysis fixed in PLAN.md. Usage: analyze.py scores.jsonl"""
import json,sys,collections
from math import comb
R=[json.loads(l) for l in open(sys.argv[1])]; M=sorted({r["model"] for r in R}); T=[r for r in R if r["copy"].startswith("test")]; Q=[r for r in R if r["copy"].startswith("real")]
def lo(k,n):
    a,b=0.,1.
    for _ in range(60):
        p=(a+b)/2; s=sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1)); a,b=(p,b) if s<.05 else (a,p)
    return a
print("jobs",len(R),"failed calls",sum(len(r["failed"]) for r in R),"incomplete logs",sum(not v for r in R for v in r["complete"].values()),"of",4*len(R),"cost",round(sum(r["cost"] for r in R),2))
acc={}
print("planted errors flagged, one-sided 95% lower bound, accepted at 28 of 30")
for m in M:
    for c in "ABCDE":
        e=[x["flagged"] for r in T if r["model"]==m for x in r["errors"] if x["kind"]!="natural" and x["check"]==c]; k=sum(e); acc[m,c]=k>=28; print(f"  {m:28}{c} {k}/{len(e)}  {lo(k,len(e)):.2f}  {'accepted' if acc[m,c] else 'not accepted'}")
k=collections.Counter((x["kind"],x["flagged"]) for r in T for x in r["errors"] if x["kind"]!="natural"); print("by kind, missed",{a:(k[a,False],k[a,False]+k[a,True]) for a in sorted({a for a,_ in k})})
print("natural irregularities flagged on the real table (3 runs)")
for m in M:
    for c in "ABC":
        e=[x["flagged"] for r in Q if r["model"]==m for x in r["errors"] if x["check"]==c] if c!="C" else [v for r in Q if r["model"]==m for v in r["nat_c"].values()]; s=sum(e)/len(e); print(f"  {m:28}{c} {sum(e)}/{len(e)} = {100*s:.0f}%","CONTRADICTS the planted test" if acc[m,c] and s<2/3 else "")
print("natural irregularities missed",collections.Counter((x["check"],x["row"]) for r in Q for x in r["errors"] if not x["flagged"])); n=collections.Counter(j for r in Q for j,v in r["nat_c"].items() if not v); print("natural C missed of 12",dict(n))
print("other flags on the real table, per run")
for m in M: print("  ",m,{k:[len(r["other_flags"][k]) for r in Q if r["model"]==m] for k in("AB","C","D","E")})
for k in "DE":
    v=collections.defaultdict(set)
    for m in M:
        h=collections.Counter(o for r in Q if r["model"]==m for o in {a[1] for a in r["other_flags"][k]})
        for o,z in h.items():
            if z>=2: v[o].add(m)
    print("units flagged in 2+ of 3 runs:",k,"by at least n models",{n:sum(len(s)>=n for s in v.values()) for n in(1,2,3,4)})
known={int(j) for r in Q for j in r["nat_c"]}; c=[a for r in Q for a in r["other_flags"]["C"]]; print("C flags",len(c),"of which program confirms volume or page difference",sum(a[1] in known for a in c))
