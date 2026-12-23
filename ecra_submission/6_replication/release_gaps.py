"""Release statistics in Table 2, Section 3.2 and Section 7.1.
Dates in release_dates_approx.csv were read off an earlier version of Figure 1 and are accurate to about one day."""
import csv, collections, datetime as D, os
from math import exp, log
import numpy as np
from scipy.stats import chi2
H=os.path.dirname(os.path.abspath(__file__)); d=collections.defaultdict(list); w=collections.defaultdict(list)
for x in csv.DictReader(open(os.path.join(H,"release_dates_approx.csv"))):
    t=D.date.fromisoformat(x["approx_date"]); (w if x["definition"]=="broad only" else d)[x["family"]].append(t)
end=D.date(2026,9,28); r=.10-.20; allg=[]; cvs=[]; N=[]; TT=[]; B=[]
for f,t in d.items():
    g=np.diff([x.toordinal() for x in sorted(t)])/30.4375; allg+=list(g); T=(end-min(t)).days/365.25
    m=g.mean()/12; cv=g.std(ddof=1)/g.mean(); cvs.append(cv); k=1/cv**2
    po=1/(1/m+r); ga=(1-(1+r*m/k)**-k)/r; de=(1-exp(-r*m))/r
    N.append(len(g)); TT.append(T); B.append(len(g)+len(w[f]))
    print(f"{f:9s} n={len(g)} T={T:.2f} rate={len(g)/T:.2f} mean gap={g.mean():.1f} CV={cv:.2f} open={(end-max(t)).days/30.4375:.1f} gamma/Poisson={ga/po:.2f} fixed/Poisson={de/po:.2f}")
print(f"pooled mean gap={np.mean(allg):.1f}, mean CV={np.mean(cvs):.2f}")
def lr(n,T):
    n,T=np.array(n,float),np.array(T); s=2*sum(n*np.log((n/T)/(n.sum()/T.sum()))); return n.sum()/T.sum(),s,chi2.sf(s,len(n)-1)
print("primary rate, LR, p: %.2f %.2f %.2f"%lr(N,TT)); print("broad rate, LR, p: %.2f %.2f %.2f"%lr(B,TT))
c=D.date(2025,1,1); a=sum(x<c for t in d.values() for x in sorted(t)[1:]); Ta=sum((c-min(t)).days for t in d.values())/365.25
print("rate before 2025, after: %.2f %.2f"%(a/Ta,(sum(N)-a)/(sum(TT)-Ta)), "p=%.2f"%lr([a,sum(N)-a],[Ta,sum(TT)-Ta])[2])
