"""Section 5.9: fear and price as joint barriers to another call (Table 7)."""
import numpy as np
from model import B
q,d,c,kA=.4,.7,.05,1e-4
def out(real,charge=0):
    """real: user's real cost per call (time, fear); charge: transfer per call. Returns calls, share resolved, welfare."""
    S=np.ones_like(B);N=0*B;R=0*B;n=1
    while True:
        qn=q*d**(n-1);a=qn*B>=real+charge-1e-12
        if not a.any():break
        N+=S*a;R+=S*qn*a;S=np.where(a,S*(1-qn),S);n+=1
    return N.mean(),R.mean(),(R*B-(real+c)*N).mean()
if __name__=="__main__":
    print("direct, ordinary office",out(.10)); print("direct, powerful office",out(.20))
    for f in (.05,.10,.15):
        T={}
        for fear in (f,0):
            for p in (c,0):
                T[fear>0,p>0]=o=out(kA+fear,p);print("phi",f,"fear remains" if fear else "fear removed","charge" if p else "free","calls %.3f resolved %.3f W %.3f"%o)
        b=T[True,True][0];x=T[False,True][0]-b;y=T[True,False][0]-b;z=T[False,False][0]-b
        print("  effect on calls: fear alone %.2f, free alone %.2f, sum %.2f, both %.2f"%(x,y,x+y,z))
