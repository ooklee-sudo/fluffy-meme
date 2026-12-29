"""Section 5.1: free (Korean) and paid (U.S.) provision of calling agents (Table 3)."""
import numpy as np
from model import B
q,d,c,kH,kA=.4,.7,.05,.10,1e-4
def path(k,cap=10**6):
    S=np.ones_like(B);C=0*B;R=0*B;n=1
    while n<=cap:
        qn=q*d**(n-1);a=qn*B>=k
        if not a.any():break
        C+=S*a;R+=S*qn*a;S=np.where(a,S*(1-qn),S);n+=1
    return C,R,R*B-k*C
H=path(kH)
def regime(F=0,cap=10**6):
    """Share using agent, calls per agent user, calls per request, share resolved, welfare."""
    A=path(kA,cap); ad=(A[2]-F>=H[2])&(A[0]>0)
    C,R,U=[np.where(ad,a,h) for a,h in zip(A,H)]
    return ad.mean(),A[0][ad].mean() if ad.any() else 0,C.mean(),R.mean(),U.mean()-c*C.mean()
if __name__=="__main__":
    p=lambda n,r:print("%-28s"%n+" ".join("%.3f"%x for x in r))
    print("no agent: calls %.2f resolved %.3f W %.3f"%(H[0].mean(),H[1].mean(),H[2].mean()-c*H[0].mean()))
    p("free",regime())
    for F in (.05,.10,.20,.25,.30,.40): p("fee %.2f"%F,regime(F)); p("fee %.2f cap4"%F,regime(F,4))
    p("free cap4",regime(0,4))
    fs=np.linspace(0,.6,601);w=[regime(f)[4] for f in fs];print("best F",fs[int(np.argmax(w))],max(w))
    # $20 a month in model units: assumed KRW 1,320 per dollar, 2,650 won = c
    m0=20*1320/2650*c; print("monthly $20 = %.2f; per request at 1,2,4,5,10 requests:"%m0,[round(m0/m,3) for m in (1,2,4,5,10)])
    for m in (1,2,4,5,10): p("m=%d"%m,regime(m0/m))
