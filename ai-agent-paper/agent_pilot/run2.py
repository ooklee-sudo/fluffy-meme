"""Round 2. Usage: run2.py OUT.jsonl CAP_USD SEED [SEED ...]"""
import json,sys,copy,concurrent.futures as cf
import run
from run import call,ctx,single,generic,verify,revise,step,dj,MODELS,UN
from materials2 import build,score
run.UN["reviews"]="every entry in reviews. For each, read the review text, derive topic and sentiment from the codebook before looking at the recorded codes, and look for an earlier duplicate as the protocol defines it"
def setcheck(p,f): return ctx(p,f)+'You are the verifier. You did not prepare this file. Other verifiers check single units. Check only what no single unit reveals: units that repeat each other, units that are missing or extra, totals that do not follow from the units, and statements in different parts that contradict each other. Build each total and each comparison yourself from the units before looking at the recorded value. Return only one JSON object: {"checks":[{"unit":"id or field","evidence":"what you compared or counted","ok":true or false,"correct_value":"only if not ok"}]}.'
def patch(p,f,v): return ctx(p,f)+f"VERIFICATION LOG\n{dj(v)}\n\n"+'Decide which corrections to make. For each unit marked not ok, confirm the correction in the source. If corrected units change a total, correct the total too. Do not return the file. Return only one JSON object with the edits, which a program will apply; everything without an edit stays as it is: {"edits":[{"part":"literature, reviews or analysis","id":"unit id, or null for analysis","action":"set or remove","field":"field name; for analysis a dotted path such as reported_coefficients.model1.age","value":"new value in its proper JSON type","reason":"short"}]}'
def apply(f,E):
    f=copy.deepcopy(f); done=bad=0
    for e in E if isinstance(E,list) else []:
        try:
            if e["part"]=="analysis":
                k=e["field"].split("."); x=f["analysis"]
                for a in k[:-1]: x=x[a]
                assert e["action"]=="set" and k[-1] in x and type(e["value"])!=str or k[-1]=="cluster_by"; x[k[-1]]=e["value"]
            else:
                l=f[e["part"]]; u=next(x for x in l if x["id"]==e["id"])
                if e["action"]=="remove": l.remove(u)
                else: assert e["field"] in u and e["field"]!="id"; u[e["field"]]=e["value"]
            done+=1
        except Exception: bad+=1
    return f,done,bad
def unit(seed,model,papers):
    p=build(seed,papers); out=[]
    def rec(arm,f,l,**k): s,n=score(p,f); out.append({"seed":seed,"model":model,"arm":arm,"scores":s,"new_errors":n,"file_size":{x:len(f[x]) for x in f},"log":l,**k})
    base,c,l=step(model,single(p,p["draft"]),p["draft"]); fail=lambda c:sum("STAGE FAILED" in str(x) for x in c); rec("single",base,l,failed=fail(c))
    f=base; L=[]; n=0
    for _ in range(5): f,c,l=step(model,generic(p,f),f); L+=l; n+=fail(c)
    rec("generic_review",f,L,failed=n)
    v={}; L=[]
    for k in UN: x,l=call(model,verify(p,base,k)); v[k]=(x or {}).get("checks",[]); L+=l
    f,c,l=step(model,revise(p,base,v),base); rec("original_method",f,L+l,failed=fail(c)+sum(not x for x in v.values()))
    x,l=call(model,setcheck(p,base)); v["whole_set"]=(x or {}).get("checks",[]); L=L+l
    x,l=call(model,patch(p,base,v)); f,d,b=apply(base,(x or {}).get("edits")); flag={e:any(str(s) in str(c.get("unit")) for q in v.values() for c in q if isinstance(c,dict) and c.get("ok") is not True) for e,s in p["seeds"].items()}
    rec("revised_method",f,L+l,failed=(x is None)+sum(not q for q in v.values()),edits_applied=d,edits_rejected=b,flagged=flag,checked={k:len(q) for k,q in v.items()})
    return out
if __name__=="__main__":
    run.CAP=float(sys.argv[2]); papers=[p for p in json.load(open("../abstracts.json")) if p["type"]=="article"]
    with open(sys.argv[1],"a") as fh,cf.ThreadPoolExecutor(32) as ex:
        jobs={ex.submit(unit,int(s),m,papers):(s,m) for s in sys.argv[3:] for m in MODELS}
        for j in cf.as_completed(jobs):
            try: rs=j.result()
            except BaseException as e: print("FAILED",jobs[j],repr(e)); continue
            for r in rs: fh.write(json.dumps(r)+"\n")
            fh.flush(); print(jobs[j],[(r["arm"][:8],sum(r["scores"].values()),r["new_errors"]) for r in rs],flush=True)
    print("cost",round(run.spent,3))
