"""Exploratory checks, not in PLAN.md. Usage: extra.py scores.jsonl raw.jsonl"""
import json,sys,collections,numpy as np
R=[json.loads(l) for l in open(sys.argv[1])]; GAP={"altered_quote","causal_wording","truncated_number"}
E=[(r["model"].split("/")[1],r["task"],r["half"],r["arm"],e["kind"],not e["flagged"],r["packet"]) for r in R for e in r["errors"]]
def conc(F,name):
    n=collections.Counter();m=collections.Counter();nl=collections.Counter();ml=collections.Counter()
    for a,t,h,_,k,x,_ in F: (n if h=="test" else nl)[a,k]+=1; (m if h=="test" else ml)[a,k]+=x
    o=sorted(n,key=lambda p:-m[p]/n[p])[:round(len(n)/4)]; acc=[p for p in n if 1-m[p]/n[p]>=.9]; rej=[p for p in n if p not in acc]; f=lambda l:100*sum(ml[p] for p in l)/max(1,sum(nl[p] for p in l))
    print(f"{name:32} pairs {len(n)}, worst quarter holds {100*sum(ml[p] for p in o)/max(1,sum(ml.values())):.0f}% of {sum(ml.values())} later misses | accepted {len(acc)}: {f(acc):.1f}% missed, rejected {len(rej)}: {f(rej):.1f}%, all {f(list(n)):.1f}%")
B=[x for x in E if x[3]=="base" and x[1]!="natural"]; conc(B,"all")
for a in sorted({x[0] for x in B}): conc([x for x in B if x[0]!=a],"without "+a)
for t in("coding","stats"): conc([x for x in B if x[1]==t],t+" only")
conc([x for x in B if x[4] not in GAP],"without the rule types")
print("\nrejected in test half -> later miss %")
c=collections.defaultdict(list); [c[x[0],x[4],x[2]].append(x[5]) for x in B]
for a,k in sorted({(x[0],x[4]) for x in B}):
    if np.mean(c[a,k,"test"])>.1: print(f"  {a:20}{k:22}{100*np.mean(c[a,k,'test']):.0f} -> {100*np.mean(c[a,k,'later']):.0f}")
print("accepted, later miss > 10%:",[(a,k,round(100*np.mean(c[a,k,'later']))) for a,k in sorted({(x[0],x[4]) for x in B}) if np.mean(c[a,k,'test'])<=.1 and np.mean(c[a,k,'later'])>.1])
print("\nrule types, detected % base/attention/explicit")
for k in sorted(GAP):
    for a in sorted({x[0] for x in B}): print(f"  {k:18}{a:20}",*[round(100*(1-np.mean([x[5] for x in E if x[0]==a and x[4]==k and x[3]==r]))) for r in("base","attention","explicit")])
tot=lambda r:(sum(x[5] for x in E if x[4] in GAP and x[3]==r),sum(1 for x in E if x[4] in GAP and x[3]==r)); print("missed, rule types",{r:tot(r) for r in("base","attention","explicit")})
for r in("base","attention","explicit"): y=[x[5] for x in E if x[4]=="near_code" and x[3]==r]; print("near code missed",r,round(100*np.mean(y),1))
import app
# what are the false alarms about? code / other, and clean rows with neutral code; words in the verifier's own notes
W=collections.Counter(); S=collections.Counter(); smp=[]
for r in map(json.loads,open(sys.argv[2])):
    if r["arm"]!="base" or not r["packet"].startswith("coding"): continue
    K,alt=app.T[r["packet"]][0].key(app.T[r["packet"]][1]); U={u["id"]:u for u in app.T[r["packet"]][1]["units"]}; al={a for v in alt.values() for a in v}
    for u,k in K.items():
        if k is None and u not in al: S["count" if u[:3]=="COU" else "coded unit"]+=1
    for b in r["checks"]:
        u=str(b.get("unit")); 
        if b.get("ok") is not True and u in K and K[u] is None and u not in al: W["count" if u[:3]=="COU" else "coded unit"]+=1; smp.append((r["model"][:9],u,U.get(u,{}).get("comment","")[:90],U.get(u,{}).get("code"),str(b.get("problem"))[:130]))
print("\nfalse alarms, coding, base:",{k:f"{W[k]} of {S[k]} = {100*W[k]/S[k]:.1f}%" for k in S}); import random; random.seed(2); [print("  ",*x,sep=" | ") for x in random.sample(smp,14)]
