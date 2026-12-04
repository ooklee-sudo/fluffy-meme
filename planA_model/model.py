import numpy as np
from scipy.optimize import brentq
def eq(d, F, lam=1.0, pi=0.5, gam=0.0, MH=50, H=1.0, A=1.0, rho=1.0):
    def I0(MA): N=MH+MA; return N**-gam*(MH*H+MA*A)
    def I1(MA): N=MH+MA; return N**-gam*(MH*H+MA*A*np.exp(-pi))
    def rev(MA):
        N=MH+MA; w=N**-gam
        return rho*(( (1-lam*d)*A*w/(1+I0(MA)) + lam*d*A*np.exp(-pi)*w/(1+I1(MA)) ))
    if rev(0)<=F: MA=0.0
    else:
        hi=1.0
        while rev(hi)>F: hi*=2
        MA=brentq(lambda m: rev(m)-F,0,hi,xtol=1e-10)
    N=MH+MA; w=N**-gam; i0=I0(MA); i1=I1(MA)
    sA0=MA*A*w/(1+i0)
    W=(1-lam)*np.log(1+i0)+lam*(1-d)*(np.log(1+i0)-pi*sA0)+lam*d*np.log(1+i1)
    HR=rho*MH*H*w*((1-lam*d)/(1+i0)+lam*d/(1+i1))
    S=(1-lam*d)*i0/(1+i0)+lam*d*i1/(1+i1)
    return dict(MA=MA,W=W,HR=HR,S=S)
