"""Re-implementation of the simultaneous-pricing logit MPE (Sections 3-5, Appendix B of ISRE-2026-4569),
written from the manuscript text. Supports the original penalty and an unserved-only variant.

STATUS: NOT VALIDATED. In the base case the outer value iteration oscillates (max change 15-26 after
200-1000 iterations) instead of converging, so it does not reproduce the manuscript (1.12607 / 12.9059 / 59.7798).
Use the authors' original bertrand_mpe.py for any reported numbers.
"""
import numpy as np, itertools, argparse, json
G=0.5772156649015329
def make(**kw):
    p=dict(kappa=15,lams=[10,25,45],P=[[.7,.2,.1],[.2,.6,.2],[.1,.3,.6]],grid=[0.4,0.8,1.2,1.5],
           c=0.3,Pk=2.0,FC=(12.0,15.0),contr=0.3,psi=0.3,beta=0.95,rho=1.0,M=5,pen="directed")
    p.update(kw); return p
def stage(p):
    """Pi0[i][s, pi_idx, pj_idx]: stage profit of firm i (own price index first), excl. AC, incl. holding."""
    M,g,L=p['M'],np.array(p['grid']),p['lams']; n=len(g)
    Pi=np.zeros((2,M,M,3,n,n))
    for a,b,l in itertools.product(range(M),range(M),range(3)):
        K=(p['kappa']*a,p['kappa']*b); lam=L[l]
        for x,y in itertools.product(range(n),range(n)):
            pr=(g[x],g[y])
            if pr[0]<pr[1]: d=(lam,0)
            elif pr[0]>pr[1]: d=(0,lam)
            else: d=(lam/2,lam/2)
            q=(min(K[0],d[0]+max(0,d[1]-K[1])),min(K[1],d[1]+max(0,d[0]-K[0])))
            for i in range(2):
                j=1-i; over=max(0,d[i]-K[i])
                if p['pen']=="unserved": over=max(0,over-max(0,K[j]-d[j]))
                v=(pr[i]-p['c'])*q[i]-p['psi']*over-p['Pk']*(a if i==0 else b)
                if i==0: Pi[0,a,b,l,x,y]=v
                else: Pi[1,a,b,l,y,x]=v   # firm B: own index first
    return Pi
def qre(A,B,rho,damp=0.1,tol=1e-12,it=200000):
    """A[x,y] payoff to row (own x, rival y); B[y,x] payoff to col (own y, rival x)."""
    n=A.shape[0]; s=np.ones(n)/n; t=np.ones(n)/n
    for _ in range(it):
        fa=A@t; fb=B@s
        ns=np.exp((fa-fa.max())/rho); ns/=ns.sum(); nt=np.exp((fb-fb.max())/rho); nt/=nt.sum()
        s2=(1-damp)*s+damp*ns; t2=(1-damp)*t+damp*nt
        if max(abs(s2-s).max(),abs(t2-t).max())<tol: s,t=s2,t2; break
        s,t=s2,t2
    return s,t,A@t,B@s
def lse(v,rho): m=v.max(); return m+rho*np.log(np.exp((v-m)/rho).sum())
def solve(p,seed=None,maxit=20000,verbose=False):
    M,rho,beta=p['M'],p['rho'],p['beta']; Pm=np.array(p['P']); Pi=stage(p)
    S=list(itertools.product(range(M),range(M),range(3)))
    sigP={}; IV=np.zeros((2,M,M,3))
    for s in S:
        sa,sb,fa,fb=qre(Pi[0][s],Pi[1][s],rho); sigP[s]=(sa,sb); IV[0][s]=lse(fa,rho); IV[1][s]=lse(fb,rho)
    AC=[np.array([0,p['FC'][i],p['contr']*p['FC'][i]]) for i in range(2)]
    nxt=lambda m,k: max(0,min(M-1,m+(k==1)-(k==2)))
    rng=np.random.default_rng(seed)
    if seed is None: V=np.zeros((2,M,M,3)); sigK={s:(np.ones(3)/3,np.ones(3)/3) for s in S}
    else: V=rng.uniform(0,150,(2,M,M,3)); sigK={s:(rng.dirichlet([1,1,1]),rng.dirichlet([1,1,1])) for s in S}
    for it in range(maxit):
        EV=np.einsum('abl,ml->abm',np.zeros(1)+0,np.zeros((3,3))) if False else None
        Vn=np.zeros_like(V); newK={}
        for s in S:
            a,b,l=s
            # W_i[kA,kB] continuation for each firm
            WA=np.array([[Pm[l]@V[0][nxt(a,kA),nxt(b,kB),:] for kB in range(3)] for kA in range(3)])
            WB=np.array([[Pm[l]@V[1][nxt(a,kA),nxt(b,kB),:] for kA in range(3)] for kB in range(3)])  # own kB first
            A=-AC[0][:,None]+beta*WA; B=-AC[1][:,None]+beta*WB
            sa,sb,ga,gb=qre(A,B,rho,damp=0.3,tol=1e-10)
            newK[s]=(sa,sb)
            Vn[0][s]=rho*G+IV[0][s]+lse(ga,rho); Vn[1][s]=rho*G+IV[1][s]+lse(gb,rho)
        diff=np.abs(Vn-V).max(); V=V+0.3*(Vn-V); sigK=newK
        if verbose and it%200==0: print(it,diff)
        if diff<1e-4: break
    conv=diff<1e-4
    # ergodic statistics
    idx={s:i for i,s in enumerate(S)}; T=np.zeros((len(S),len(S)))
    for s in S:
        a,b,l=s; sa,sb=sigK[s]
        for kA,kB in itertools.product(range(3),range(3)):
            for l2 in range(3): T[idx[s],idx[(nxt(a,kA),nxt(b,kB),l2)]]+=sa[kA]*sb[kB]*Pm[l,l2]
    pi=np.ones(len(S))/len(S)
    for _ in range(20000): pi=pi@T
    g=np.array(p['grid']); stats=dict(price_num=0,q=0,profit=0,cs=0,cap=0,mA=0,mB=0)
    for s in S:
        a,b,l=s; w=pi[idx[s]]; sa,sb=sigP[s]; ka,kb=sigK[s]
        K=(p['kappa']*a,p['kappa']*b); lam=p['lams'][l]
        for x,y in itertools.product(range(len(g)),range(len(g))):
            pr=sa[x]*sb[y]; pA,pB=g[x],g[y]
            d=(lam,0) if pA<pB else ((0,lam) if pA>pB else (lam/2,lam/2))
            qA=min(K[0],d[0]+max(0,d[1]-K[1])); qB=min(K[1],d[1]+max(0,d[0]-K[0]))
            stats['price_num']+=w*pr*(pA*qA+pB*qB); stats['q']+=w*pr*(qA+qB)
            stats['cs']+=w*pr*((p['grid'][-1]-pA)*qA+(p['grid'][-1]-pB)*qB)
            stats['profit']+=w*pr*(Pi[0][s][x,y]+Pi[1][s][y,x])
        stats['profit']-=w*(ka@AC[0]+kb@AC[1])
        stats['cap']+=w*p['kappa']*(a+b); stats['mA']+=w*a; stats['mB']+=w*b
    return dict(avg_price=stats['price_num']/stats['q'],profit=stats['profit'],cs=stats['cs'],
                cap=stats['cap'],nodes=(stats['mA'],stats['mB']),converged=bool(conv),iters=it)
if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument('--seed',type=int,default=None); a=ap.parse_args()
    print(solve(make(),seed=a.seed,verbose=True))
