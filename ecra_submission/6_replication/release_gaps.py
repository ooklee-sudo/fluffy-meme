"""Completed gaps, open spells and the epoch multiplier under gamma and deterministic arrivals (Table 2, Section 7.1).
Dates in release_dates_approx.csv were read off the published Figure 1, so each is accurate to about one day only."""
import csv, collections, datetime as D, os
from math import exp
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); d=collections.defaultdict(list)
for r in csv.DictReader(open(os.path.join(H,"release_dates_approx.csv"))):
    d[r["family"]].append(D.date.fromisoformat(r["approx_date"]))
end=D.date(2026,9,28); r=.10-.20; allg=[]; cvs=[]
for f,t in d.items():
    g=np.diff([x.toordinal() for x in sorted(t)])/30.4375; allg+=list(g); T=(end-min(t)).days/365.25
    m=g.mean()/12; cv=g.std(ddof=1)/g.mean(); cvs.append(cv); k=1/cv**2
    po=1/(1/m+r); ga=(1-(1+r*m/k)**-k)/r; de=(1-exp(-r*m))/r
    print(f"{f:9s} n={len(g)} T={T:.2f} rate={len(g)/T:.2f} mean gap={g.mean():.1f} CV={cv:.2f} open={(end-max(t)).days/30.4375:.1f} gamma/Poisson={ga/po:.2f} fixed/Poisson={de/po:.2f}")
print(f"pooled mean gap={np.mean(allg):.1f}, mean CV={np.mean(cvs):.2f}")
