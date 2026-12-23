"""Numerical check of the internalization weight w(phi) in Appendix G."""
import numpy as np
from scipy.optimize import brentq, fsolve
eta=1.0
def shares(u1,u2,p1,p2,A0): 
    a,b=np.exp((u1-p1)/eta),np.exp((u2-p2)/eta); s=A0+a+b; return a/s,b/s
def eq(u1,u2,A0,p0):
    f=lambda p:[p[i]-eta/(1-shares(u1,u2,*p,A0)[i]) for i in(0,1)]
    p=fsolve(f,[p0,p0],xtol=1e-13); return p[0]*shares(u1,u2,*p,A0)[0]
for phi in (.5,.45,.4,.3,.25,.1):
    p=eta/(1-phi); A0=np.exp(-p)*(1-2*phi)/phi; h=1e-4
    num=(eq(h,0,A0,p)-eq(-h,0,A0,p))/(2*h); w=phi-phi**4*(1-phi)/((1-phi)**2-phi**4)
    print(f"phi={phi:.2f} numerical={num:.6f} formula={w:.6f} w/phi={w/phi:.2f}"); assert abs(num-w)<1e-5
