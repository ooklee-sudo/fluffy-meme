"""Cumulative-loss robustness check (monopoly provider).

Baseline: every copy/transfer recovers a share R of the FULL value.
Here:     after j consecutive transfers since the last retraining the firm keeps R**j,
          and it retrains at every (K+1)-th release, K chosen optimally (K = infinity allowed).
Also counts how often mean customer surplus falls when R improves in the baseline model.
Usage: python compounding_check.py <distribution index 0..5>
"""
import itertools, json, sys
import numpy as np
from scipy import stats
C=1.0
D=[("Uniform [0,40]",stats.uniform(0,40)),("Exponential",stats.expon(scale=20)),("Gamma, shape 3",stats.gamma(3,scale=20/3)),
   ("Lognormal, s=0.5",stats.lognorm(.5,scale=20*np.exp(-.125))),("Lognormal, s=1.0",stats.lognorm(1.,scale=20*np.exp(-.5))),
   ("Pareto, 2.5",stats.pareto(2.5,scale=12))]
name,d=D[int(sys.argv[1])]
# equal-probability nodes with conditional quantile midpoints, rescaled to mean 20
N=8000; v=d.ppf((np.arange(N)+.5)/N); v*=20/v.mean()
cum=np.concatenate([[0],np.cumsum(v)])/N
mus=np.arange(0,40.0001,.02)
RS=(.1,.3,.5,.7,.8)
def Em_base(R,rho):
    vh=C*(rho+mus)/(1-R); i=np.searchsorted(v,vh)
    return mus/rho*((1-R)/(rho+mus)*cum[i]+C*(1-i/N))
def Em_comp(R,rho):
    """lower envelope over K of lines a_K v + b_K; integrated exactly over the value nodes."""
    out=np.zeros_like(mus); x=1-R
    for n,mu in enumerate(mus):
        if mu==0: continue
        q=mu/(rho+mu); K=np.arange(0,400)
        qk=q**(K+1); S=(np.cumsum(q**K)-np.cumsum((q*R)**K))/(rho+mu)
        a=S/(1-qk); b=qk*C/(1-qk)
        a=np.append(a,mu*x/(rho*(rho+mu*x))); b=np.append(b,0.)
        # walk the envelope from low v (small a preferred at high v)
        i0=0; k=int(np.argmin(a*v[0]+b)); tot=0.
        while i0<N:
            m=a<a[k]-1e-15
            if not m.any(): i1=N; nk=k
            else:
                cr=(b[m]-b[k])/(a[k]-a[m]); j=np.argmin(cr); nk=np.flatnonzero(m)[j]; i1=max(i0,np.searchsorted(v,cr[j]))
            tot+=a[k]*(cum[i1]-cum[i0])+b[k]*(i1-i0)/N; i0=i1; k=nk
        out[n]=tot
    return out
def opt(obj):
    i=int(np.argmax(obj)); 
    conc=np.all(np.diff(obj,2)<=1e-7*max(1,np.abs(obj).max()))
    if i in(0,len(mus)-1): return None
    y0,y1,y2=obj[i-1:i+2]; den=y0-2*y1+y2
    return mus[i]+(.02*.5*(y0-y2)/den if den<0 else 0.), i, conc
res={"dist":name}
for lab,fn in (("base",Em_base),("comp",Em_comp)):
    E={(R,rho):fn(R,rho) for R in RS for rho in(.05,.1,.2)}

    cnt=dict(valid=0,pos=0,zero=0,neg=0,surplus_falls=0); worst=0; sl=[]
    for rho,b,psi,c,th in itertools.product((.05,.1,.2),(2,4,7,10,14),(0,3,6,9),(1,2,4),(.25,.5,.75)):
        o=[]
        for R in RS:
            r=opt(psi*mus-c*mus**2/2+th*(b*mus-E[R,rho])); p=opt(psi*mus-c*mus**2/2+(b*mus-E[R,rho]))
            o.append(None if r is None or p is None or not r[2] or not p[2] else (r[0],b*r[0]-np.interp(r[0],mus,E[R,rho])))
        if (rho,b,psi,c,th)==(.1,7,6,2,.5): res["table4_"+lab]=[None if z is None else round(z[0],3) for z in o]
        for A,B,R0,R1 in zip(o,o[1:],RS,RS[1:]):
            if A is None or B is None: continue
            s=(B[0]-A[0])/(R1-R0); cnt["valid"]+=1; sl.append(s); worst=min(worst,s)
            cnt["pos" if s>2e-3 else "neg" if s<-2e-3 else "zero"]+=1
            cnt["surplus_falls"]+= B[1]<A[1]-1e-3
    res[lab]=cnt; res[lab+"_min_slope"]=worst; res[lab+"_median_slope"]=float(np.median(sl))
print(json.dumps(res, default=lambda o: o.item()))
