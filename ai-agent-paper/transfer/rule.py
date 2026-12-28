"""Old and explicit rule. rule.py apprun OUT | followrun OUT | score APP FOLLOW"""
import sys,json,os,collections,re,concurrent.futures as cf
OLD="A difference of one or two years between advance and final publication is no problem."
NEW=OLD+" A reference that leaves out the volume, or that gives other pages or another article number than the record, is a problem, also when it cites the advance version."
mode,out=sys.argv[1],os.path.abspath(sys.argv[2])
if mode=="apprun" or mode=="score":
    here=os.getcwd(); os.chdir("../application"); sys.path.insert(0,os.getcwd()); import app as A; sys.path.pop(0); NAT=[193,131,36,46,58,134,135]
if mode=="followrun" or mode=="score":
    if mode=="score": os.chdir(here); del sys.modules["app"]; sys.modules.pop("run",None)
    sys.path.insert(0,os.getcwd()); import follow as F
MODELS=(A if mode=="apprun" else F).MODELS; call=(A if mode=="apprun" else F).call
def go(jobs):
    n=0; c=0
    with open(out,"w") as fh,cf.ThreadPoolExecutor(32) as ex:
        for j in cf.as_completed([ex.submit(lambda t:(t[0],call(t[1],t[2])),(k,m,p)) for k,m,p in jobs]):
            k,(x,l)=j.result(); c+=sum(q.get("cost") or 0 for q in l); fh.write(json.dumps({**k,"checks":(x or {}).get("checks"),"use":l},ensure_ascii=False)+"\n"); fh.flush(); n+=1
    print(mode,n,"cost",round(c,3))
if mode=="apprun":
    J=[]
    for c in("real1","real2","real3"):
        R,Fs,E=A.build(c); p=A.prompts(R,Fs)["C"]; assert OLD in p
        for m in MODELS:
            for k in range(3):
                for rule,t in(("old",p),("explicit",p.replace(OLD,NEW))): J.append(({"copy":c,"model":m,"run":k,"rule":rule},m,t))
    go(J)
elif mode=="followrun": go([({"list":n,"model":m},m,F.app.prompt(F.L[n]).replace(OLD,NEW)) for n in F.L for m in MODELS])
else:
    import numpy as np
    D=collections.defaultdict(list); M=collections.defaultdict(list); o=collections.Counter(); null=0; o2=collections.Counter(); g=np.random.default_rng(6)
    for r in map(json.loads,open(out)):
        R,Fs,E=(os.chdir("../application"),A.build(r["copy"]),os.chdir(here))[1]; back={f["id"]:f["o"] for f in Fs}; null+=r["checks"] is None; seen=set()
        for b in r["checks"] or []:
            j=back.get(b.get("unit") or b.get("id")); fl=b.get("ok") is not True
            if j in NAT and j not in seen: D[r["rule"],j].append(fl); M[r["rule"],r["model"]].append(fl); seen.add(j)
            elif j is not None and j not in NAT: o[r["rule"]]+=fl; o2[r["rule"]]+=1
    print("application, failed",null); [print(k[0],k[1],f"{sum(v)}/{len(v)}") for k,v in sorted(D.items(),key=str)]; [print(k,f"{sum(v)}/{len(v)}") for k,v in sorted(M.items())]
    for r in("old","explicit"): v=sum((D[r,j] for j in NAT),[]); print(r,f"{sum(v)}/{len(v)} = {100*np.mean(v):.1f}%","flags on other references",o[r],"of",o2[r])
    d=np.array([np.mean(D["explicit",j])-np.mean(D["old",j]) for j in NAT])*100; b=d[g.integers(0,7,(10000,7))].mean(1); print("R1 difference",round(d.mean(),1),np.percentile(b,[2.5,97.5]).round(1))
    T=collections.defaultdict(lambda:[0,0]); fa=collections.Counter(); cl=collections.Counter()
    for rule,fs in(("old",[f"raw_follow{k}.jsonl" for k in(1,2,3)]),("explicit",[sys.argv[3]])):
        for f in fs:
            for r in map(json.loads,open(f)):
                c={b.get("unit",b.get("id")):b.get("ok") is not True for b in r["checks"] or []}
                for u in F.L[r["list"]]:
                    x=c.get(u["id"],False)
                    if not u["form"]: fa[rule]+=x; cl[rule]+=1; continue
                    v=u["record"]["volume"]; k="natural, run together" if u["ref"]["first-page"]==v+u["record"]["first_page"] else u["form"]
                    for m in(r["model"],"all"): T[rule,k,m][0]+=x; T[rule,k,m][1]+=1
    print("\nfollow-up lists"); [print(*k,f"{v[0]}/{v[1]} = {100*v[0]/v[1]:.0f}%") for k,v in sorted(T.items())]; print("false alarms",dict(fa),"of",dict(cl))
