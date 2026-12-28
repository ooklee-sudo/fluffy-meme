import json,os,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__)); plt.rcParams.update({"font.family":"Liberation Serif","font.size":10})
M=["mistralai/mistral-5-flash","anthropic/claude-haiku-5.5","qwen/qwen4-35b-a3b","openai/gpt-6-luna"]; ML=["Mistral\n5 Flash","Claude\nHaiku 5.5","Qwen4\n35B","GPT-6\nLuna"]
A=[("Unmarked duplicate",0,5.6,12.2,40.0),("Wrong sentiment",0,0,25.0,23.3),("Wrong topic",0,1.7,16.7,30.0),("Wrong reference",0,10.0,6.7,16.7),("Missing entry",0,0,0,6.7),("Paper listed twice",0,0,0,3.3),("Wrong coefficient",0,0,0,1.7),("Wrong total",0,0,0,1.7),("Altered finding",0,0,0,0),("Altered number",0,0,0,0)]   # Study 1, agent_pilot/results_variation.txt
R=[json.loads(l) for l in open(H+"/../confirm/scores.jsonl")]
K={"near_code":"Easily confused code","altered_quote":"Altered quote*","far_code":"Opposite code","unmarked_duplicate":"Unmarked duplicate","wrong_count":"Wrong count","causal_wording":"Causal wording*","truncated_number":"Truncated number*","altered_number":"Altered number","wrong_comparison":"Wrong comparison","wrong_controls":"Wrong controls","wrong_direction":"Wrong direction","wrong_sample":"Wrong sample","wrong_significance":"Wrong significance","wrong_unit":"Wrong unit"}
B=[(n,*[100*np.mean([not e["flagged"] for r in R if r["arm"]=="base" and r["model"]==m for e in r["errors"] if e["kind"]==k]) for m in M]) for k,n in K.items()]
f,ax=plt.subplots(1,2,figsize=(6.5,3.9),gridspec_kw={"wspace":.75})
for x,D,t in((ax[0],A,"(a) Study 1"),(ax[1],B,"(b) Study 3")):
    V=np.array([d[1:] for d in D],float); x.imshow(V,cmap="Greys",vmin=0,vmax=75,aspect="auto")
    for i in range(V.shape[0]):
        for j in range(4): x.text(j,i,f"{V[i,j]:.0f}" if V[i,j] else "0",ha="center",va="center_baseline",fontsize=9,color="white" if V[i,j]>38 else "black" if V[i,j]>=.5 else "#8a8a8a")
    x.set_xticks(range(4),ML,fontsize=8.5); x.set_yticks(range(len(D)),[d[0] for d in D],fontsize=9); x.xaxis.tick_top(); x.tick_params(length=0); x.set_xlabel(t,fontsize=10.5,labelpad=6)
    for s in x.spines.values(): s.set_linewidth(.6)
    x.set_xticks(np.arange(-.5,4),minor=True); x.set_yticks(np.arange(-.5,len(D)),minor=True); x.grid(which="minor",color="#d0d0d0",linewidth=.5); x.tick_params(which="minor",length=0)
ax[1].axhline(4.5,color="black",linewidth=1); f.savefig(H+"/figure1.png",dpi=300,bbox_inches="tight")
