"""Exploratory, after the run: where the misses sit across the 40 pairs of model and error type. Usage: variation.py main_results_round3.jsonl"""
import json,sys,numpy as np
R=[json.loads(l) for l in open(sys.argv[1])]; M=sorted({r["model"] for r in R}); K=sorted({e["kind"] for r in R for e in r["errors"]}); S=sorted({r["seed"] for r in R})
D=np.zeros((len(S),len(M),len(K))); N=D.copy()
for r in R:
    for e in r["errors"]: i=S.index(r["seed"]),M.index(r["model"]),K.index(e["kind"]); N[i]+=1; D[i]+=not e["flagged"]
m,n=D.sum(0),N.sum(0); s=m/n; o=np.sort(m.ravel())[::-1]
print("missed %",*[f"{M[i].split('/')[1]}: "+", ".join(f"{k} {int(m[i,j])}/{int(n[i,j])}" for j,k in enumerate(K) if m[i,j]) for i in range(len(M))],sep="\n ")
print("pairs",m.size,"without a miss",(m==0).sum(),"above 5%",(s>.05).sum(),"range",round(100*s.min(),1),round(100*s.max(),1)); print("total misses",int(m.sum()),"cumulative in the worst pairs",{k:round(100*o[:k].sum()/o.sum()) for k in(3,4,5,6,8)})
w=(s>.10); print("pairs above 10%",w.sum(),"their share of errors",round(100*n[w].sum()/n.sum(),1),"of misses",round(100*m[w].sum()/m.sum(),1))
print("n per model",{k:int(n[0,j]) for j,k in enumerate(K)},"by type %",{k:round(100*m[:,j].sum()/n[:,j].sum(),1) for j,k in enumerate(K)})
g=np.random.default_rng(1); q=g.binomial(n.astype(int),m.sum()/n.sum(),(20000,)+n.shape); sh=q/n
print("if every pair missed 5.4%: pairs without a miss",np.percentile((q==0).sum((1,2)),[2.5,50,97.5]),"highest pair %",np.round(100*np.percentile(sh.max((1,2)),[2.5,50,97.5]),1),"simulations as uneven as observed",((sh.max((1,2))>=s.max())|((q==0).sum((1,2))>=(m==0).sum())).mean())
b=D[np.random.default_rng(2).integers(0,len(S),(4000,len(S)))].sum(1); w_=b[:,w].sum(1)/b.sum((1,2)); print("share of misses in these pairs, packets resampled",np.round(100*np.percentile(w_,[2.5,97.5])))
