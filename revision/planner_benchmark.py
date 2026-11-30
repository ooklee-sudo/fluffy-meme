"""Joint-profit and social-planner benchmarks for the ISRE-2026-4569 model (base parameters, Table 1).
No payoff shocks. Prices do not affect transitions, so flow payoffs are maximized over prices state by state."""
import numpy as np, itertools
kappa=15; lams=np.array([10,25,45]); P=np.array([[.7,.2,.1],[.2,.6,.2],[.1,.3,.6]])
grid=[0.4,0.8,1.2,1.5]; pbar=1.5; c=0.3; Pk=2; FC=(12,15); contr=0.3; beta=0.95; M=5
def q_and_pen(pA,pB,KA,KB,lam,psi):
    if pA<pB: dA,dB=lam,0
    elif pA>pB: dA,dB=0,lam
    else: dA=dB=lam/2
    qA=min(KA,dA+max(0,dB-KB)); qB=min(KB,dB+max(0,dA-KA))
    return qA,qB,psi*max(0,dA-KA),psi*max(0,dB-KB)
def flow(mA,mB,lam,psi,obj):
    KA,KB=kappa*mA,kappa*mB; best=-1e9
    for pA,pB in itertools.product(grid,grid):
        qA,qB,penA,penB=q_and_pen(pA,pB,KA,KB,lam,psi)
        if obj=="joint": v=(pA-c)*qA+(pB-c)*qB-penA-penB
        else: v=(pbar-c)*(qA+qB)            # planner: consumer value pbar, routing internal, penalty not a social cost
        best=max(best,v)
    return best-Pk*(mA+mB)
def ac(k,i): return 0 if k==0 else (FC[i] if k==1 else contr*FC[i])
def nxt(m,k): return max(0,min(M-1,m+(k==1)-(k==2)))
def solve(psi,obj):
    S=[(a,b,l) for a in range(M) for b in range(M) for l in range(3)]
    F={s:flow(s[0],s[1],lams[s[2]],psi,obj) for s in S}
    V=np.zeros((M,M,3)); pol={}
    for it in range(5000):
        Vn=np.zeros_like(V)
        for (a,b,l) in S:
            best=-1e9
            for kA,kB in itertools.product(range(3),range(3)):
                a2,b2=nxt(a,kA),nxt(b,kB)
                v=F[(a,b,l)]-ac(kA,0)-ac(kB,1)+beta*P[l]@V[a2,b2,:]
                if v>best: best,arg=v,(kA,kB)
            Vn[a,b,l]=best; pol[(a,b,l)]=arg
        if np.max(abs(Vn-V))<1e-10: break
        V=Vn
    # ergodic distribution from (0,0,stationary lambda)
    idx={s:i for i,s in enumerate(S)}; T=np.zeros((len(S),len(S)))
    for (a,b,l) in S:
        kA,kB=pol[(a,b,l)]; a2,b2=nxt(a,kA),nxt(b,kB)
        for l2 in range(3): T[idx[(a,b,l)],idx[(a2,b2,l2)]]+=P[l,l2]
    pi=np.zeros(len(S)); pi[idx[(0,0,1)]]=1
    for _ in range(20000): pi=pi@T
    cap=sum(pi[idx[s]]*kappa*(s[0]+s[1]) for s in S)
    pay=sum(pi[idx[s]]*(F[s]-ac(pol[s][0],0)-ac(pol[s][1],1)) for s in S)
    nodes=(sum(pi[idx[s]]*s[0] for s in S),sum(pi[idx[s]]*s[1] for s in S))
    return cap,pay,nodes
for psi in [0.3,0.0,0.6]:
    for obj in ["joint","planner"]:
        cap,pay,nodes=solve(psi,obj)
        print(f"psi={psi} {obj:8s} mean capacity={cap:.1f} per-period objective={pay:.2f} nodes A/B={nodes[0]:.2f}/{nodes[1]:.2f}")
