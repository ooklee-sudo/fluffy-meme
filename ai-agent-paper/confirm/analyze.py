"""Planned analysis (see PLAN.md). Usage: analyze.py scores.jsonl"""
import json,sys,numpy as np
from collections import defaultdict
R=[json.loads(l) for l in open(sys.argv[1])]; ALL=len(R); FAIL=[r for r in R if r["failed"]]; R=[r for r in R if not r["failed"]]; g=np.random.default_rng(20261230); B=4000
M=sorted({r["model"] for r in R}); GAP=["altered_quote","causal_wording","truncated_number"]
cl=lambda r:r["packet"] if r["task"]!="stats" else r["packet"].rsplit("-",1)[0]          # resampling unit: coding packet, or data set
K=[(t,k) for t in("coding","stats") for k in sorted({e["kind"] for r in R if r["task"]==t for e in r["errors"]})]; CL={t:sorted({cl(r) for r in R if r["task"]==t}) for t in("coding","stats","natural")}
def table(arm,half=None):
    """counts [cluster within task][model][type] -> n, missed"""
    A={}
    for t in("coding","stats"):
        ks=[k for a,k in K if a==t]; n=np.zeros((len(CL[t]),len(M),len(ks))); m=n.copy()
        for r in R:
            if r["task"]==t and r["arm"]==arm and(half is None or r["half"]==half):
                for e in r["errors"]: i=CL[t].index(cl(r)),M.index(r["model"]),ks.index(e["kind"]); n[i]+=1; m[i]+=not e["flagged"]
        A[t]=n,m
    return A
def summ(A,w=None): return [np.concatenate([((A[t][j] if w is None else A[t][j][w[t]]).sum(0)) for t in("coding","stats")],1) for j in(0,1)]   # models x all types
def boots(A):
    use={t:np.flatnonzero(A[t][0].sum((1,2))>0) for t in A}
    for _ in range(B): yield summ(A,{t:g.choice(use[t],len(use[t])) for t in A})
ci=lambda x:f"[{100*np.nanpercentile(x,2.5):.1f}, {100*np.nanpercentile(x,97.5):.1f}]"
print(f"runs {ALL}, failed {len(FAIL)}, cost {sum(r['cost'] for r in R+FAIL):.2f}"); ok={}
b=table("base"); n,m=summ(b); s=m/n; print("\nBASE RULE, missed % by model and type\n"+" "*28,[k for _,k in K]); [print(f"{x:28}",np.round(100*s[i]).astype(int),"all",round(100*m[i].sum()/n[i].sum(),1)) for i,x in enumerate(M)]; print("all types",np.round(100*m.sum(0)/n.sum(0)).astype(int),"overall",round(100*m.sum()/n.sum(),1),"range over pairs",round(100*s.min(),1),round(100*s.max(),1),"pairs without a miss",int((m==0).sum()),"of",m.size)
# H1a: permute outcomes among the errors of each run
runs=[([K.index((r["task"],e["kind"])) for e in r["errors"]],np.array([not e["flagged"] for e in r["errors"]],float),M.index(r["model"])) for r in R if r["arm"]=="base" and r["task"]!="natural"]
stat=lambda mm:(n*(mm/n-(mm.sum(1)/n.sum(1))[:,None])**2).sum()
obs=stat(m); cnt=0; P=1000
for _ in range(P):
    mm=np.zeros_like(m)
    for k,y,i in runs: np.add.at(mm,(i,k),g.permutation(y))
    cnt+=stat(mm)>=obs
p1=(cnt+1)/(P+1); t,l=table("base","test"),table("base","later"); nt,mt=summ(t); nl,ml=summ(l); q=round(m.size/4)
def conc(nt,mt,nl,ml): o=np.argsort(-(mt/np.maximum(nt,1)).ravel(),kind="stable")[:q]; return ml.ravel()[o].sum()/ml.sum()
c0=conc(nt,mt,nl,ml); c=[conc(nt,mt,*x) for x in boots(l)]; ok["H1"]=p1<.01 and np.percentile(c,2.5)>.5
print(f"\nH1 uneven detection: permutation p = {p1:.4f}; the {q} worst of {m.size} pairs in the test half hold {100*c0:.1f}% {ci(c)} of the misses in later work, with {100*nl.ravel()[np.argsort(-(mt/np.maximum(nt,1)).ravel(),kind='stable')[:q]].sum()/nl.sum():.0f}% of the errors")
acc=1-mt/nt>=.9
def h2(nl,ml): return ml[~acc].sum()/max(1,nl[~acc].sum())-ml[acc].sum()/max(1,nl[acc].sum())
x=[h2(*z) for z in boots(l)]; ok["H2"]=np.percentile(x,2.5)>.10 if acc.any() and (~acc).any() else None
y_=[z[1][acc].sum()/max(1,z[0][acc].sum()) for z in boots(l)]; ok["H2b accepted miss under 5%"]=np.percentile(y_,97.5)<.05 if acc.any() else None
am=1-mt.sum(1)/nt.sum(1)>=.9
print(f"H2 90% rule fixed in the test half: accepted pairs {acc.sum()} of {acc.size} ({100*nl[acc].sum()/nl.sum():.0f}% of errors); missed later: accepted {100*ml[acc].sum()/max(1,nl[acc].sum()):.1f}% {ci(y_)}, rejected {100*ml[~acc].sum()/max(1,nl[~acc].sum()):.1f}%, difference {100*h2(nl,ml):.1f} {ci(x)}; all {100*ml.sum()/nl.sum():.1f}%; accept whole models ({am.sum()} accepted) {100*ml[am].sum()/max(1,nl[am].sum()):.1f}%")
cp={x:np.mean([r["complete"] for r in R if r["model"]==x and r["arm"]=="base"]) for x in M}; ok["H3"]=min(cp.values())>=.95; print("H3 complete logs, share by model",{k:round(100*v,1) for k,v in cp.items()})
# H4 paired by packet
e,a=table("explicit"),table("attention"); ks=[k for _,k in K]; gi=[ks.index(k) for k in GAP]; oi=[i for i in range(len(ks)) if i not in gi]
det=lambda z,i:1-z[1][:,i].sum()/z[0][:,i].sum(); D=defaultdict(list)
for _ in range(B):
    w={t:g.choice(len(CL[t]),len(CL[t])) for t in("coding","stats")}; ze,za,zb=(summ(q_,w) for q_ in(e,a,b)); D["explicit - attention, rule types"].append(det(ze,gi)-det(za,gi)); D["attention - base, rule types"].append(det(za,gi)-det(zb,gi)); D["explicit - attention, other types"].append(det(ze,oi)-det(za,oi)); D["interaction"].append(D["explicit - attention, rule types"][-1]-D["explicit - attention, other types"][-1])
ze,za,zb=summ(e),summ(a),summ(b); pt={"explicit - attention, rule types":det(ze,gi)-det(za,gi),"attention - base, rule types":det(za,gi)-det(zb,gi),"explicit - attention, other types":det(ze,oi)-det(za,oi)}; pt["interaction"]=pt["explicit - attention, rule types"]-pt["explicit - attention, other types"]
ok["H4"]=np.percentile(D["explicit - attention, rule types"],2.5)>.10; print(f"H4 rule types detected: base {100*det(zb,gi):.1f}%, attention {100*det(za,gi):.1f}%, explicit {100*det(ze,gi):.1f}%"); [print(f"   {k}: {100*pt[k]:.1f} {ci(v)}") for k,v in D.items()]
for k in GAP: i=[ks.index(k)]; print(f"   {k}: base {100*det(zb,i):.0f}, attention {100*det(za,i):.0f}, explicit {100*det(ze,i):.0f}")
ok["H4b interaction"]=np.percentile(D["interaction"],2.5)>0
F={arm:sum(r["false_alarms"] for r in R if r["arm"]==arm and r["task"]!="natural")/sum(r["clean"] for r in R if r["arm"]==arm and r["task"]!="natural") for arm in("base","attention","explicit")}
fa=defaultdict(lambda:np.zeros(2)); [fa.__setitem__((cl(r),r["arm"]),fa[cl(r),r["arm"]]+[r["false_alarms"],r["clean"]]) for r in R if r["task"]!="natural"]; cs=CL["coding"]+CL["stats"]
q2=[]
for _ in range(B): w=[cs[i] for i in g.integers(0,len(cs),len(cs))]; u,v=sum(fa[c,"explicit"] for c in w),sum(fa[c,"attention"] for c in w); q2.append(u[0]/u[1]-v[0]/v[1])
ok["H4c false alarms"]=np.percentile(q2,97.5)<.05; print("   false alarms %",{k:round(100*v,1) for k,v in F.items()},"explicit - attention",ci(q2)); print("   false alarms % by task and model, base",{(t,x.split("/")[1]):round(100*sum(r["false_alarms"] for r in R if r["arm"]=="base" and r["task"]==t and r["model"]==x)/max(1,sum(r["clean"] for r in R if r["arm"]=="base" and r["task"]==t and r["model"]==x)),1) for t in("coding","stats","natural") for x in M})
# H5 transfer in coding
def arr(task,kind): A=defaultdict(lambda:np.zeros(2)); [A.__setitem__(r["packet"],A[r["packet"]]+[e["flagged"],1]) for r in R if r["task"]==task and r["arm"]=="base" for e in r["errors"] if e["kind"]==kind]; return np.array([A[k] for k in sorted(A)])
nn,ne,fr=arr("natural","natural"),arr("coding","near_code"),arr("coding","far_code"); f=lambda z:z[:,0].sum()/z[:,1].sum(); bs=lambda z:f(z[g.integers(0,len(z),len(z))]); d1=[bs(ne)-bs(nn) for _ in range(B)]; d2=[bs(fr)-bs(nn) for _ in range(B)]
ok["H5 sampled forms predict"]=np.percentile(d1,2.5)>-.10 and np.percentile(d1,97.5)<.10; ok["H5 imagined errors overstate"]=np.percentile(d2,2.5)>.10
print(f"H5 natural coder deviations flagged {100*f(nn):.1f}%; planted near codes {100*f(ne):.1f}%, difference {100*(f(ne)-f(nn)):.1f} {ci(d1)}; planted far codes {100*f(fr):.1f}%, difference {100*(f(fr)-f(nn)):.1f} {ci(d2)}")
for x in M: h=lambda t,k:np.mean([e["flagged"] for r in R if r["task"]==t and r["arm"]=="base" and r["model"]==x for e in r["errors"] if e["kind"]==k]); print(f"   {x}: natural {100*h('natural','natural'):.0f}, near {100*h('coding','near_code'):.0f}, far {100*h('coding','far_code'):.0f}")
print("\nVERDICTS",{k:(None if v is None else bool(v)) for k,v in ok.items()}); print("Main claim confirmed (H1, H2 and H4 all hold):",bool(ok["H1"] and ok["H2"] and ok["H4"]))
