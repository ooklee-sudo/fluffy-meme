"""Exploratory, after the confirmatory run. What does a planted-error test change in a researcher's decision?
Packets are split at random: 15 to test the checkers, 15 as later work. Repeated 2,000 times. Usage: decision_analysis.py main_results_round3.jsonl"""
import json,sys,numpy as np
from collections import defaultdict
R=[json.loads(l) for l in open(sys.argv[1])]; M=sorted({r["model"] for r in R}); K=sorted({e["kind"] for r in R for e in r["errors"]}); S=sorted({r["seed"] for r in R})
N=np.zeros((len(M),len(K),len(S))); D=N.copy()
for r in R:
    for e in r["errors"]: i=M.index(r["model"]),K.index(e["kind"]),S.index(r["seed"]); N[i]+=1; D[i]+=e["flagged"]
g=np.random.default_rng(1); out=defaultdict(list)
for _ in range(2000):
    p=g.permutation(len(S)); a,b=p[:15],p[15:]; n1,d1,n2,d2=N[:,:,a].sum(2),D[:,:,a].sum(2),N[:,:,b].sum(2),D[:,:,b].sum(2); miss=n2-d2; r1=d1/np.maximum(n1,1)
    out["1 trust every complete log: missed %"].append(100*miss.sum()/n2.sum())
    ok=d1.sum(1)/n1.sum(1)>=.9
    if ok.any(): out["2 accept checker if 90% flagged overall: missed %"].append(100*miss[ok].sum()/n2[ok].sum())
    out["2 accepted share of work %"].append(100*n2[ok].sum()/n2.sum())
    A=r1>=.9; out["3 accept checker per type if 90% flagged: missed %"].append(100*miss[A].sum()/n2[A].sum()); out["3 accepted share of work %"].append(100*n2[A].sum()/n2.sum()); out["3 missed % in the rejected part"].append(100*miss[~A].sum()/max(1,n2[~A].sum()))
    r2=d2/np.maximum(n2,1); out["4 error of prediction, same type tested (points)"].append(100*np.abs(r1-r2).mean())
    oth=(d1.sum(1,keepdims=True)-d1)/(n1.sum(1,keepdims=True)-n1); out["5 error of prediction, type left out of the test (points)"].append(100*np.abs(oth-r2).mean())
    w=(r2<.9); out["6 weak cells (below 90%): predicted share, same type tested"].append(100*r1[w].mean()); out["6 weak cells: predicted share, type left out"].append(100*oth[w].mean()); out["6 weak cells: actual share"].append(100*r2[w].mean())
for k,v in out.items(): print(f"{k:62} {np.mean(v):5.1f}  [{np.percentile(v,2.5):.1f}, {np.percentile(v,97.5):.1f}]")
print("errors per cell in the test half, mean",round(N.sum(2).mean()/2,1)); print("flagged %, model by type"); print(" "*28,K)
for i,m in enumerate(M): print(f"{m:28}",(100*D[i].sum(1)/N[i].sum(1)).round().astype(int))
