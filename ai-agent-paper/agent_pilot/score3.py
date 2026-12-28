"""Reduces raw logs to scores without source text. Usage: score3.py RAW.jsonl OUT.jsonl"""
import json,sys
from materials3 import build,flagged,complete,PART
P=[p for p in json.load(open("../abstracts.json")) if p["type"]=="article"]
with open(sys.argv[2],"w") as o:
    for r in sorted(map(json.loads,open(sys.argv[1])),key=lambda r:(r["seed"],r["model"])):
        p=build(r["seed"],P); c=complete(p,r["logs"]); bad=[x for l in r["logs"].values() for x in l if isinstance(x,dict) and x.get("ok") is not True]; pool={k:bad for k in r["logs"]}  # a flag counts in whichever log it stands
        o.write(json.dumps({"seed":r["seed"],"model":r["model"],"failed":r["failed"],"complete":c,"checks":{k:len(v) for k,v in r["logs"].items()},"false_alarms":sum(not any(flagged(e,{k:[x] for k in pool}) for e in p["errors"]) for x in bad),
          "errors":[{"kind":e["kind"],"class":e["class"],"set":e["set"],"part":PART[e["kind"]],"flagged":flagged(e,pool)} for e in p["errors"]],"output_tokens":sum(x.get("completion_tokens") or 0 for x in r["use"]),"cost":sum(x.get("cost") or 0 for x in r["use"])})+"\n")
