"""Confirmatory experiment. Usage: run3.py RAW.jsonl CAP_USD SEED [SEED ...]. RAW holds full logs with abstract quotes; score3.py reduces it."""
import json,sys,concurrent.futures as cf
import run
from run import call,verify,MODELS
from materials3 import build
run.UN.update(literature="every entry in literature. For each, find the source record by title, compare title, journal and year, and compare the finding with the abstract word for word, including direction words and numbers. Also check that every selected paper has exactly one entry; report each missing paper as a unit of its own, named by its title",
 reviews="every entry in reviews. For each, read the review text, derive topic and sentiment from the codebook before looking at the recorded codes, and look for an earlier duplicate as the protocol defines it",
 analysis="every field of analysis, every topic total and every single coefficient. For each, derive the value from the protocol, the reviews or the regression output before looking at the recorded value")
def unit(s,m,papers):
    p=build(s,papers); logs={}; use=[]
    for k in("literature","reviews","analysis"):
        x,l=call(m,verify(p,p["draft"],k)); logs[k]=(x or {}).get("checks"); use+=l
    return {"seed":s,"model":m,"failed":[k for k,v in logs.items() if not isinstance(v,list) or not v],"logs":{k:v if isinstance(v,list) else [] for k,v in logs.items()},"use":use}
if __name__=="__main__":
    run.CAP=float(sys.argv[2]); papers=[p for p in json.load(open("../abstracts.json")) if p["type"]=="article"]
    with open(sys.argv[1],"a") as fh,cf.ThreadPoolExecutor(24) as ex:
        jobs={ex.submit(unit,int(s),m,papers):(s,m) for s in sys.argv[3:] for m in MODELS}
        for j in cf.as_completed(jobs):
            try: r=j.result()
            except BaseException as e: print("FAILED",jobs[j],repr(e),flush=True); continue
            fh.write(json.dumps(r,ensure_ascii=False)+"\n"); fh.flush(); print(jobs[j],{k:len(v) for k,v in r["logs"].items()},r["failed"],flush=True)
    print("cost",round(run.spent,3))
