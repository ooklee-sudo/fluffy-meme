"""Correction to log_analysis.py. A literature entry that the first pass removed cannot be recognized as missing from the
materials the verifier saw (ten other source records are absent on purpose). Six such errors are not fair misses and are excluded."""
import contextlib,io,numpy as np
from collections import Counter,defaultdict
with contextlib.redirect_stdout(io.StringIO()): import log_analysis as L
rows=[r for r in L.rows if not(L.part(r[3],r[0])=="literature" and r[7]["literature"]<60)]
print("excluded",len(L.rows)-len(rows))
for n,x in(("round 1",[r for r in rows if r[0]==1]),("round 2",[r for r in rows if r[0]==2]),("both",rows)): k=sum(not r[4] for r in x); print(n,len(x),"errors,",k,"not flagged",f"{100*k/len(x):.0f}%")
cl=defaultdict(list); [cl[r[0],r[1]].append(not r[4]) for r in rows]; K=list(cl); g=np.random.default_rng(20261228)
print(len(K),"packets, 95% interval",np.round(100*np.percentile([np.mean([v for i in g.integers(0,len(K),len(K)) for v in cl[K[i]]]) for _ in range(10000)],[2.5,97.5]),0))
print("by model",{m:(sum(not r[4] for r in rows if r[2]==m),sum(r[2]==m for r in rows)) for m in sorted({r[2] for r in rows})})
print("missed",Counter(r[:1]+(r[3],) for r in rows if not r[4]),"in",len({r[:3] for r in rows if not r[4]}),"runs")
print("flagged",Counter("fixed" if r[5] else "left" for r in rows if r[4]),"missed",Counter("fixed" if r[5] else "left" for r in rows if not r[4]))
