"""Runs the three arms. Usage: run.py OUT.jsonl SEED [SEED ...]. Needs abstracts.json from ../fetch_abstracts.py."""
import json,sys,time,re,threading,urllib.request,concurrent.futures as cf
from materials import build,score
MODELS=["anthropic/claude-haiku-5.5","openai/gpt-6-luna","mistralai/mistral-5-flash","qwen/qwen4-35b-a3b"]
CAP=5.0; spent=0.0; lock=threading.Lock()
def call(model,prompt):
    global spent
    log=[]
    for t in range(3):
        if spent>CAP: raise SystemExit("spending cap reached")
        body={"model":model,"max_tokens":48000,"messages":[{"role":"user","content":prompt}],"usage":{"include":True}}
        try:
            rq=urllib.request.Request("https://openrouter.ai/api/v1/chat/completions",json.dumps(body).encode(),{"Content-Type":"application/json","Authorization":"Bearer sk-or-dummy"})
            r=json.load(urllib.request.urlopen(rq,timeout=900)); u=r.get("usage",{})
            with lock: spent+=u.get("cost") or 0
            log.append({k:u.get(k) for k in("prompt_tokens","completion_tokens","cost")})
            x=r["choices"][0]["message"]["content"] or ""; m=re.search(r"\{.*\}",x,re.S)
            return json.loads(m[0]),log
        except (json.JSONDecodeError,TypeError,KeyError) as e: log.append({"parse_failure":str(e)[:80]})
        except Exception as e: log.append({"error":str(e)[:120]}); time.sleep(5*(t+1))
    return None,log
dj=lambda x:json.dumps(x,ensure_ascii=False,indent=0)
SHAPE='Return only one JSON object: {"literature":[...],"reviews":[...],"analysis":{...},"changes":["one short line per change, naming the id or field"]}. Keep the ids and field names of the working file and return all three parts in full.'
def ctx(p,f): m=p["materials"]; return f'PROTOCOL\n{m["protocol"]}\n\nSOURCE RECORDS\n{dj(m["source_records"])}\n\nREVIEW TEXTS\n{dj(m["reviews"])}\n\nREGRESSION OUTPUT\n{m["regression_output"]}\n\nWORKING FILE\n{dj(f)}\n\n'
def single(p,f): return ctx(p,f)+"A research assistant prepared this working file for an information systems study. Prepare the final version of the file according to the protocol. "+SHAPE
def generic(p,f): return ctx(p,f)+"Review this working file carefully against the protocol and the materials. Correct any mistakes you find and improve it where needed, then return the final version. "+SHAPE
UN={"literature":"every entry in literature. For each, find the source record by title, compare title, journal and year, and compare the finding with the abstract word for word, including direction words and numbers",
"reviews":"every entry in reviews. For each, read the review text, derive topic and sentiment from the codebook before looking at the recorded codes, and look for an identical earlier text",
"analysis":"every field of analysis and every single coefficient. For each, derive the value from the protocol or the regression output before looking at the recorded value"}
def verify(p,f,k): return ctx(p,f)+f"You are the verifier. You did not prepare this file. Check {UN[k]}. Do not skip units and do not rely on the file being right. Return only one JSON object: "+'{"checks":[{"unit":"id or field","evidence":"short quote or value from the source","ok":true or false,"correct_value":"only if not ok"}]} with one element per unit.'
def revise(p,f,v): return ctx(p,f)+f"VERIFICATION LOG\n{dj(v)}\n\nApply the verification log to the working file. For each unit marked not ok, confirm the correction in the source and apply it. Leave units marked ok unchanged. "+SHAPE
def clean(x): return {k:x.get(k) for k in("literature","reviews","analysis")} if x else None
def valid(x): return bool(x) and isinstance(x.get("literature"),list) and isinstance(x.get("reviews"),list) and isinstance(x.get("analysis"),dict)
def step(model,prompt,prev):
    x,l=call(model,prompt)
    return (clean(x),x.get("changes",[]),l) if valid(x) else (prev,["STAGE FAILED, previous file kept"],l)
def unit(seed,model,papers):
    p=build(seed,papers); out=[]; base,ch,l0=step(model,single(p,p["draft"]),p["draft"])
    def rec(arm,f,ch,l):
        s,n=score(p,f,ch); out.append({"seed":seed,"model":model,"arm":arm,"scores":s,"new_errors":n,"log":l,"changes":ch,"file":f})
    rec("single",base,ch,l0)
    f=base; C=list(ch); l=[]
    for _ in range(4): f,c,k=step(model,generic(p,f),f); C+=c; l+=k
    rec("generic_review",f,C,l)
    v={}; l=[]
    for k in UN: x,q=call(model,verify(p,base,k)); v[k]=(x or {}).get("checks",[]); l+=q
    bad={k:[c for c in x if isinstance(c,dict) and c.get("ok") is not True] for k,x in v.items()}
    f,c,q=step(model,revise(p,base,v),base); rec("accountable_delegation",f,ch+c+[dj(bad)],l+q); out[-1]["checked_units"]={k:len(x) for k,x in v.items()}
    return out
if __name__=="__main__":
    out=sys.argv[1]; papers=[p for p in json.load(open("../abstracts.json")) if p["type"]=="article"]
    with open(out,"a") as fh, cf.ThreadPoolExecutor(32) as ex:
        jobs={ex.submit(unit,int(s),m,papers):(s,m) for s in sys.argv[2:] for m in MODELS}
        for j in cf.as_completed(jobs):
            try: rs=j.result()
            except Exception as e: print("FAILED",jobs[j],repr(e)); continue
            for r in rs: fh.write(json.dumps(r,ensure_ascii=False)+"\n")
            fh.flush(); print(jobs[j],[(r["arm"][:6],sum(v==2 for v in r["scores"].values()),r["new_errors"]) for r in rs],flush=True)
    print("cost",round(spent,3))
