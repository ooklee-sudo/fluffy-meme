"""Section 5.6: self-help effort and welfare as functions of the price (Table 5, Figure 2)."""
import numpy as np
from model import B
b=B[::20]; q,d,c,kH,kA=.4,.7,.05,.10,1e-4
def path(pc,real):
    """Stopping rule uses private cost pc; returns private payoff, welfare (real user cost + c), attempts."""
    S=np.ones_like(b);U=0*b;V=0*b;N=0*b
    for n in range(1,200):
        qn=q*d**(n-1);a=qn*b>=pc-1e-12
        if not a.any():break
        U+=S*a*(qn*b-pc);V+=S*a*(qn*b-real-c);N+=S*a;S=np.where(a,S*(1-qn),S)
    return U,V,N
UH,VH,NH=path(kH,kH)
def outcome(t=0,F=0):
    UA,VA,NA=path(kA+t,kA); ag=UA-F>=UH-1e-12
    U=np.where(ag,UA-F,UH);V=np.where(ag,VA,VH);N=np.where(ag,NA,NH)
    eh=np.clip(b-U,0,1)                       # self-help iff e<=eh, e~U[0,1]
    W=b*eh-eh**2/2+(1-eh)*V
    return eh.mean(),((1-eh)*N).mean(),W.mean(),((1-eh)*(ag&(NA>0))).mean()
if __name__=="__main__":
    for t in (0,.01,.025,.05,.075,.09,.12): print("t=%.3f self %.3f calls %.3f W %.4f agent users %.3f"%(t,*outcome(t)))
    ts=np.linspace(0,.13,521);w=[outcome(x)[2] for x in ts];print("best t",ts[int(np.argmax(w))],max(w))
    fs=np.linspace(0,.4,401);w=[outcome(0,x)[2] for x in fs];i=int(np.argmax(w));print("best F",fs[i],w[i],outcome(0,fs[i]))
    import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9})
    fig,ax=plt.subplots(1,2,figsize=(6.5,2.9)); R=[outcome(x) for x in ts]
    for a,j,l in((ax[0],0,"Share choosing self-help"),(ax[1],2,"Social welfare per request")):
        a.plot(ts,[r[j] for r in R],color="#257de0",lw=2);a.set_title(l,fontsize=9,loc="left")
        a.axvline(c,color="#666",ls="--",lw=1);a.set_xlabel("Price per attempt, t");a.set_xlim(0,.13)
        for s in("top","right"):a.spines[s].set_visible(False)
    ax[0].set_ylim(0,.4)
    for a in ax:
        y0,y1=a.get_ylim();a.text(c+.002,y0+.05*(y1-y0),"t = c",color="#191919")
    fig.tight_layout();fig.savefig("figure2.png",dpi=300)
