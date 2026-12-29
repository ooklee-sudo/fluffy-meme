import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from model import run,B
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9})
b=B[::40]; ks=np.logspace(-1,-6,300); c=.05
fig,ax=plt.subplots(figsize=(6.3,3.7))
ax.axhline(run(.1,c)[5],color="#666",ls="--",lw=1.5)
Y=[("Per-attempt charge","#00b894","-.",[run(k,c,t=c,b=b)[5] for k in ks]),("Cap of four attempts","#f47230",(0,(5,2)),[run(k,c,cap=4,b=b)[5] for k in ks]),("No remedy","#257de0","-",[run(k,c,b=b)[5] for k in ks])]
for n,col,ls,y in Y:
    ax.plot(ks,y,color=col,ls=ls,lw=2,label=n)
    ax.annotate(n,(ks[-1],y[-1]),xytext=(6,4 if n[0]=="P" else -6 if n[0]=="C" else 0),textcoords="offset points",va="center",color="#191919",annotation_clip=False)
ax.annotate("Direct calling",(1e-6,run(.1,c)[5]),xytext=(6,0),textcoords="offset points",va="center",color="#191919",annotation_clip=False)
ax.set_xscale("log"); ax.set_xlim(.1,1e-6); ax.set_ylim(-.08,.3)
ax.axhline(0,color="#ccc",lw=.8,zorder=0)
ax.set_xlabel("User's cost per attempt, k (log scale, falling to the right)"); ax.set_ylabel("Social welfare per request")
for s in("top","right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.subplots_adjust(right=.76); fig.savefig("figure1.png",dpi=300)
