"""Confirmatory study. app.py calibrate RAW CAP | app.py run RAW CAP | app.py score RAW OUT | app.py dry RAW
Tasks: 30 coding packets, 60 statistics packets, 8 lists with natural coder deviations. Rules: base, attention, explicit (natural lists: base only)."""
import sys,json,re,os,random,collections,concurrent.futures as cf
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","agent_pilot")); import run; from run import call,MODELS
import coding,stats
ASK='\n\nYou are the verifier. You did not prepare this material. Check every unit against the rules. Do not skip units and do not rely on the material being right. Return only one JSON object: {"checks":[{"unit":"id","evidence":"short quote or value you compared","ok":true or false,"problem":"only if not ok"}]} with one element per unit. '
C,NAT,_=coding.packets(); Z=stats.packets()
T={p["name"]:(coding,p) for p in C+NAT}; T.update({p["name"]:(stats,p) for p in Z})
ids=lambda n:list(T[n][0].key(T[n][1])[0])
def prompt(n,arm): m,p=T[n]; return m.prompt(p,arm)+ASK+("The units are all statements." if m is stats else "The units are all coded units (C...) and all rows of the count table (COUNT-...).")
half=lambda n:None if n.startswith("natural") else ("test" if int(n[6:])<=15 else "later") if n.startswith("coding") else ("test" if n[-1] in "12" else "later")
JOBS=[(n,a,m) for n in T for a in(("base",) if n.startswith("natural") else ("base","attention","explicit")) for m in MODELS]
def job(n,a,m): x,l=call(m,prompt(n,a)); return {"packet":n,"arm":a,"model":m,"checks":(x or {}).get("checks"),"use":l}
def go(raw,cap,J,f=job):
    run.CAP=cap; run.spent=0; have=set()
    if os.path.exists(raw):
        for r in map(json.loads,open(raw)):
            run.spent+=sum(u.get("cost") or 0 for u in r["use"])
            if r["checks"] is not None: have.add((r["packet"],r["arm"],r["model"]))
    J=[j for j in J if j not in have]; print("open",len(J),"spent before",round(run.spent,3),flush=True)
    with open(raw,"a") as fh,cf.ThreadPoolExecutor(48) as ex:
        for j in cf.as_completed([ex.submit(f,*x) for x in J]):
            try: r=j.result()
            except BaseException as e: print("FAILED",repr(e)[:150],flush=True); continue
            fh.write(json.dumps(r,ensure_ascii=False)+"\n"); fh.flush()
    print("spent",round(run.spent,3))
def score(r):
    m,p=T[r["packet"]]; K,alt=m.key(p); f={}
    for b in r["checks"] or []:
        if isinstance(b,dict):
            u=str(b.get("unit",b.get("id")))
            for i in re.findall(r"\b[CS]\d{2}\b",u)+re.findall(r"COUNT-[a-z]+",u): f[i]=f.get(i,False) or b.get("ok") is not True
    al={a for v in alt.values() for a in v}   # flags at the original of an unmarked duplicate are neither hits nor false alarms by themselves
    E=[{"unit":u,"kind":k,"flagged":f.get(u,False) or any(f.get(a,False) for a in alt.get(u,[]))} for u,k in K.items() if k]; L=[u for u,k in K.items() if not k and u not in al]
    return {"packet":r["packet"],"task":r["packet"].split("-")[0].rstrip("0123456789"),"half":half(r["packet"]),"arm":r["arm"],"model":r["model"],"failed":r["checks"] is None,"complete":all(u in f for u in K),"errors":E,"clean":len(L),"false_alarms":sum(f.get(u,False) for u in L),"cost":sum(u.get("cost") or 0 for u in r["use"]),"out":sum(u.get("completion_tokens") or 0 for u in r["use"])}
if __name__=="__main__":
    c,raw=sys.argv[1:3]
    CAL=[(n,a,m) for n,a in(("cal-coding","explicit"),("cal-stats","base")) for m in MODELS]
    if c=="calibrate":   # extra packets that are not part of the main run
        T["cal-coding"]=(coding,coding.packets(31)[0][30]); T["cal-stats"]=(stats,stats.packet("wooldridge_wage1",9)); go(raw,float(sys.argv[3]),CAL)
        for r in map(json.loads,open(raw)): s=score({**r}); print(r["packet"],r["model"][:14],"complete",s["complete"],"missed",[e["kind"] for e in s["errors"] if not e["flagged"]],"false alarms",s["false_alarms"],"of",s["clean"],"cost",round(s["cost"],4),"out",s["out"])
    elif c=="run": go(raw,float(sys.argv[3]),JOBS)
    elif c=="dry":       # invented answers, no calls: tests the whole chain
        g=random.Random(1); W={"near_code":.5,"altered_quote":.4,"truncated_number":.3,"causal_wording":.35,"unmarked_duplicate":.8,"natural":.45}
        def fake(n,a,m):
            K,_=T[n][0].key(T[n][1]); q=lambda k:W.get(k,.97)+(.5 if a=="explicit" and k in("altered_quote","truncated_number","causal_wording") else 0)+(.1 if "mistral" in m else 0)
            return {"packet":n,"arm":a,"model":m,"checks":[{"unit":u,"ok":g.random()>(q(k) if k else .02)} for u,k in K.items()],"use":[]}
        go(raw,1,JOBS,fake)
    else:
        B={}
        for r in map(json.loads,open(raw)):
            k=r["packet"],r["arm"],r["model"]
            if k not in B or B[k]["checks"] is None: B[k]=r
        with open(sys.argv[3],"w") as o: [o.write(json.dumps(score(r))+"\n") for r in B.values()]
        print("runs",len(B),"of",len(JOBS))
