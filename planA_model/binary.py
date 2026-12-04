import numpy as np
from scipy.optimize import brentq
def solve(L,F,pi,gam,MH=50,H=1.0,A=1.0,rho=1.0):
    a=A*np.exp(-pi*L); K=MH*H; B=rho/F+MH
    f=lambda N: N+(K+N**gam)/a-B
    if f(MH)>=0: return None
    N=brentq(f,MH,B,xtol=1e-12)
    I=N**-gam*(K+(N-MH)*a)
    sA=(N-MH)*F/rho
    W=np.log(1+I)-(pi*sA if L==0 else 0)
    S=I/(1+I); HR=rho*K*N**-gam/(1+I)
    return dict(N=N,W=W,S=S,HR=HR,sA=sA)
