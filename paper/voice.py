"""Section 7.3: citizens for whom calling a powerful office carries an added psychological cost."""
from model import run
for k in (.10,.15,.20,.25):
    r=run(k,.05); print("direct, k_H=%.2f: share calling %.3f resolved %.3f welfare %.3f"%(k,r[0],r[2],r[5]))
for n,a in (("agent, no limit",{}),("agent, cap of four",dict(cap=4))):
    r=run(1e-4,.05,**a); print(n+": share calling %.3f resolved %.3f welfare %.3f"%(r[0],r[2],r[5]))
