"""Numerical illustration for the paper: reproduces Table 2, Table 3 and Figure 1."""
import numpy as np
B=(np.arange(200000)+.5)/200000
def run(k,c,q=.4,d=.7,cap=None,t=0,b=B):
    """User continues while q_n*b >= k+t (at most cap calls). Returns share calling, calls, resolved, user surplus (gross of t), agency cost, welfare."""
    calls=res=ben=0.; S=np.ones_like(b); C=np.zeros_like(b);R=np.zeros_like(b); n=1
    share=np.mean(q*b>=k+t)
    while cap is None or n<=cap:
        qn=q*d**(n-1); a=qn*b>=k+t
        if not a.any(): break
        C+=S*a; R+=S*qn*a; S=np.where(a,S*(1-qn),S); n+=1
    u=np.mean(R*b-k*C); g=c*C.mean()
    return share,C.mean(),R.mean(),u,g,u-g
def self_help_share(k,c,t=0,cap=None):
    """Share choosing self-help when effort cost e ~ U[0,1] (Section 5.5)."""
    r=run(k,c,t=t,cap=cap); return .5-(r[3]-t*r[1])
if __name__=="__main__":
    print("self-help: direct %.3f free %.3f charge %.3f"%(self_help_share(.1,.05),self_help_share(1e-4,.05),self_help_share(1e-4,.05,t=.05)))
    q,d,c,kH=.4,.7,.05,.10
    f=lambda n,r:print(f"{n:28s}"+" ".join(f"{x:7.3f}" for x in r))
    f("direct",run(kH,c))
    for k in (.05,.01,.001,.0001,.00001): f(f"AI k={k}",run(k,c))
    k=.0001
    f("charge t=c",run(k,c,t=c))
    for N in range(1,8): f(f"cap {N}",run(k,c,cap=N))
    f("ban",run(kH,c))
    for F in (.05,.1,.2):   # flat fee; non-adopters call directly
        # user values by type
        def types(k):
            S=np.ones_like(B);C=0*B;R=0*B
            for n in range(1,200):
                qn=q*d**(n-1);a=qn*B>=k
                if not a.any():break
                C+=S*a;R+=S*qn*a;S=np.where(a,S*(1-qn),S)
            return C,R*B-k*C
        CA,UA=types(k);CH,UH=types(kH);ad=UA-F>=UH
        C=np.where(ad,CA,CH);U=np.where(ad,UA,UH)
        print("flat",F,"adopt %.3f calls %.3f calls/adopter %.3f (all users %.3f) W %.3f"%(ad.mean(),C.mean(),CA[ad].mean(),CA.mean(),U.mean()-c*C.mean()))
    WH=run(kH,c)[5]
    ks=np.logspace(-1,-6,400)
    for cc in (.02,.05,.10):
        wh=run(kH,cc)[5]; w=[run(x,cc,b=B[::40])[5] for x in ks]
        i=int(np.argmax(w)); below=[x for x,y in zip(ks[i:],w[i:]) if y<wh]
        N=1+int(np.floor(np.log(q/(2*cc))/np.log(1/d)))
        print("c",cc,"direct %.3f peak %.3f at k=%.4f threshold k=%s free(1e-4) %.3f charge %.3f cap%d %.3f"%(wh,w[i],ks[i],"%.1e"%max(below) if below else "none>=1e-6",run(1e-4,cc)[5],run(1e-4,cc,t=cc)[5],N,run(1e-4,cc,cap=N)[5]))
    print("Pinf",np.prod(1-q*d**np.arange(200)), "N*",[1+int(np.floor(np.log(q/(2*x))/np.log(1/d))) for x in (.02,.05,.1)])
