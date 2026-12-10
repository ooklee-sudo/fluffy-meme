import sys; sys.path.insert(0,'.')
from model_and_calibration import solveN
from mpmath import mpf, exp, log, diff
from scipy.optimize import minimize_scalar
def S(x,F,g,MH=50): N=solveN(F,exp(x),g,MH); return float(1-mpf(F)*N**g*exp(-x))
def best(x0,F,g,psi):
    r=minimize_scalar(lambda x: -(S(x,F,g)-psi*(x-x0)**2/2), bounds=(x0-1,x0+60),method='bounded',options={'xatol':1e-10})
    return r.x
for F in (1e-6,1e-9):
 for pi in (0.5,2):
  for psi in (0.1,0.001):
    xa=best(0,F,0.4,psi); xb=best(-pi,F,0.4,psi); dx=xa-xb
    print(F,pi,psi,"offset %.3f"%(1-dx/pi),"RH gain %.2f"%float(exp(dx)))
