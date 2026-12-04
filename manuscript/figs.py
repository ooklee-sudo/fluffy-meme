import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10})
ACC="#2a6fdb"; MUT="#8a8a8a"
# Exhibit 1
fig,ax=plt.subplots(figsize=(6.5,4.2))
ax.fill([0,1,1],[0,1,0],color="#e7f1fb"); ax.plot([0,1],[0,1],ls="--",color="#555",lw=1)
ax.axvline(.5,color="#ddd",lw=.8); ax.axhline(.5,color="#ddd",lw=.8)
ax.text(.53,.49,"Adoption boundary: cost gap = quality loss",rotation=33,fontsize=8.5,color="#555",ha="center",va="bottom",rotation_mode="anchor",transform=ax.transData)
for x,y,t in [(.03,.94,"Human retained"),(.53,.94,"Contested")]: ax.text(x,y,t,fontsize=8.5,weight="bold",color="#666")
ax.text(.47,.04,"Little at stake",fontsize=8.5,weight="bold",color="#666",ha="right"); ax.text(.97,.04,"Fast adoption",fontsize=8.5,weight="bold",color="#666",ha="right")
pts=[(.875,.156,"Advertising",1,"left"),(.732,.313,"Recorded music",1,"right"),(.786,.85,"Feature-film leads",0,"right"),(.179,.844,"Live performance",0,"left")]
for x,y,t,h,al in pts:
    ax.scatter([x],[y],s=55,facecolor=ACC if h else "white",edgecolor=ACC if h else "#555",lw=1.5,zorder=3)
    ax.text(x+(.025 if al=="left" else -.025),y,t,ha=al,va="center",fontsize=9)
ax.set_xlim(0,1); ax.set_ylim(0,1); ax.set_xticks([0,1]); ax.set_xticklabels(["low","high"]); ax.set_yticks([0,1]); ax.set_yticklabels(["low","high"])
ax.set_xlabel("Cost gap between human and AI input (rises with variant count)"); ax.set_ylabel("Value of quality loss + authenticity premium")
for s in ["top","right"]: ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig("exhibit1.png",dpi=200)
# Exhibit 2
k=np.arange(-8,3); med=[101]*6+[41,3,1,1,1]; q25=[101]*5+[37.25,8.25,2,1,1,1]; q75=[101]*7+[9.25,1,1,2]; ai=[89,55,33,12,4,3,2,2,1,1,1]
fig,ax=plt.subplots(figsize=(6.5,4.2))
f=lambda r: np.where(np.array(r)>100,150,r)
ax.fill_between(k,f(q25),f(q75),color=MUT,alpha=.25,lw=0,label="Other No. 1 songs, middle 50% (n = 28)")
ax.plot(k,f(med),color=MUT,lw=2,marker="o",ms=3,label="Other No. 1 songs, median")
ax.plot(k,ai,color=ACC,lw=2.5,marker="o",ms=4.5,label="AI-assisted track (MEOMURU)")
ax.set_yscale("log"); ax.set_ylim(170,0.8); ax.set_yticks([1,3,10,30,100,150]); ax.set_yticklabels(["1","3","10","30","100","Not in\nTop 100"])
ax.axvline(0,color="#999",ls="--",lw=1); ax.text(-.15,1.25,"First week at No. 1\n(AI track: Nov 9–15, 2026)",ha="right",va="top",fontsize=8.5,color="#555")
ax.set_xticks(k); ax.set_xticklabels([f"+{i}" if i>0 else str(i) for i in k])
ax.set_xlabel("Weeks relative to first week at No. 1"); ax.set_ylabel("Melon weekly Top 100 rank (log scale)")
for s in ["top","right"]: ax.spines[s].set_visible(False)
ax.legend(loc="lower left",fontsize=8,frameon=False)
fig.tight_layout(); fig.savefig("exhibit2.png",dpi=200)
