import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.stats import norm
from mpmath import mp, mpf, log as mlog, exp as mexp, findroot
mp.dps=60
def solveN(F,a,g,MH=50,H=1,rho=1):
    K=MH*H; F=mpf(F); a=mpf(a)
    f=lambda N: N+(K+N**g)/a-rho/F-MH
    lo=mpf(MH); hi=rho/F+MH+1
    for _ in range(400):
        mid=(lo+hi)/2
        if f(mid)>0: hi=mid
        else: lo=mid
    return (lo+hi)/2
def eq(F,pi,g,MH=50,A=1,H=1,rho=1):
    out={}
    for L in (0,1):
        a=mpf(A)*mexp(-pi*L); N=solveN(F,a,g,MH,H,rho)
        MA=N-MH; sA=MA*mpf(F)/rho; S=1-mpf(F)*N**g/(rho*a); RH=MH*H*mpf(F)/a
        out[L]=dict(N=N,MA=MA,sA=sA,S=S,RH=RH)
    dW=-(pi*(1-out[0]['sA'])-g*mlog(out[0]['N']/out[1]['N']))  # W1-W0
    return out,dW
print("gamma*:",{p:round(p/(np.exp(p)-1),3) for p in (0.1,0.2,0.38,1)})
print("Table 3 (pi=1,MH=50)")
for F in (1e-3,1e-5):
  for g in (0,0.4,0.8):
    o,dW=eq(F,1,g)
    print(F,g,"MA %.0f->%.0f"%(o[0]['MA'],o[1]['MA']),"sA %.3f->%.3f"%(o[0]['sA'],o[1]['sA']),"dW %+.4f"%dW,"RH x%.3f"%(o[1]['RH']/o[0]['RH']),"S %.3f->%.3f"%(o[0]['S'],o[1]['S']))
print("Table 6 (pi=0.38)")
for F in (1e-3,1e-7,1e-11):
  print(F,["%+.2e"%float(eq(F,0.38,g)[1]) for g in (0.59,0.82,0.95)])
# calibration
print("pi_hat",-np.log(1-0.315)); dN=np.log(253/202); 
for ug in (0,0.05,0.10): print("gamma",ug, 1-(np.log(1.096)-np.log(1+ug))/dN)
# recommender q*
def limit(q,pi,k,A=1):
    p0=k*A/(1+k*A); p1=k*A*np.exp(-pi)/(1+k*A*np.exp(-pi))
    return q*np.log((q+(1-q)*p1)/(q+(1-q)*p0))+(1-q)*(np.log((1-p0)/(1-p1))+pi*p0)
def qstar(pi,k):
    if limit(1-1e-9,pi,k)>0 and limit(0.999999,pi,k)>0:
        try: return brentq(lambda q: limit(q,pi,k),1e-9,1-1e-7)
        except: return None
    return brentq(lambda q: limit(q,pi,k),1e-9,1-1e-9)
for pi in (0.1,0.2,0.38,1,2):
  print("q*",pi,[ (round(qstar(pi,k),3) if qstar(pi,k) else None) for k in (1,5,20)])
# structural lognormal fits
th=np.log([1e3,1e5,1e7])
for name,p in (("AI",[.047,.001,.000002]),("H",[.105,.01,.0002])):
    z=norm.ppf(1-np.array(p)); s,m=np.polyfit(z,th,1)
    print(name,"median",np.exp(m),"sd",s,"resid",(th-(m+s*z))/s)
