"""How far can the verification logs be trusted? Pools errors left by the first pass in both rounds. Written after seeing both results."""
import json,numpy as np
from collections import Counter,defaultdict
from materials import build as b1; from materials2 import build as b2
P=[p for p in json.load(open("../abstracts.json")) if p["type"]=="article"]; rows=[]; other=0; flags=0
A={(r["seed"],r["model"],r["arm"]):r for r in map(json.loads,open("main_results.jsonl"))}; B={(r["seed"],r["model"],r["arm"]):r for r in map(json.loads,open("main_results_round2.jsonl"))}
for (s,m,a),r in A.items():
    if a!="single": continue
    q=A[s,m,"accountable_delegation"]; sd=b1(s,P)["seeds"]; bad=json.loads(q["changes"][-1]); n=[str(c.get("unit")) for k in bad for c in bad[k]]; flags+=len(n)
    for e,v in r["scores"].items():
        if v!=2: rows.append((1,s,m,e,any(sd[e] in u for u in n),q["scores"][e]==2,q["checked_units"],r["file_size"]))
for (s,m,a),r in B.items():
    if a!="single": continue
    q=B[s,m,"revised_method"]
    for e,v in r["scores"].items():
        if not v: rows.append((2,s,m,e,q["flagged"][e],bool(q["scores"][e]),q["checked"],r["file_size"]))
part=lambda e,rd:"literature" if e in("E01","E02","E03","E04") or (rd==2 and e=="E05") else "analysis" if e in("E09","E10") or (rd==1 and e=="E08") else "reviews"
def rep(x,t): k=sum(not r[4] for r in x); print(f"{t}: {len(x)} errors, {k} not flagged ({100*k/len(x):.0f}%)")
rep(rows,"both rounds"); [rep([r for r in rows if r[0]==i],f"round {i}") for i in(1,2)]
cl=defaultdict(list); [cl[r[0],r[1]].append(not r[4]) for r in rows]; K=list(cl); g=np.random.default_rng(20261228); bt=[]
for _ in range(10000):
    x=[v for i in g.integers(0,len(K),len(K)) for v in cl[K[i]]]; bt.append(np.mean(x))
print("packets with a remaining error",len(K),"95% interval, packets resampled",np.round(100*np.percentile(bt,[2.5,97.5]),0))
for m in sorted({r[2] for r in rows}): rep([r for r in rows if r[2]==m],m)
print("types",Counter((r[0],r[3],"flagged" if r[4] else "missed") for r in rows))
print("missed, with log covering that part:"); full=0
for r in rows:
    if not r[4]:
        k=part(r[3],r[0]); full+=(k!="analysis" and r[6].get(k,0)>=(60 if k=="literature" else 152)); print("  ",r[:4],k,"log lists",r[6].get(k),"file holds",r[7].get(k),"fixed anyway" if r[5] else "left")
print("missed units whose log lists at least as many checks as the correct file has units",full)
print("flagged",Counter("fixed" if r[5] else "left" for r in rows if r[4]),"missed",Counter("fixed" if r[5] else "left" for r in rows if not r[4])); print("round 1 flags in total",flags)
runs=[(q,r) for X,arm in((A,"accountable_delegation"),(B,"revised_method")) for (s,m,a),r in X.items() if a=="single" for q in [X[s,m,arm]]]
print("runs",len(runs),"runs with at least one missed error",len({r[:3] for r in rows if not r[4]}))
