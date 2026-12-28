"""Exploratory, after the run: how logs treat the seven references that state another volume or page than the public record."""
import json,re,collections,sys
from app import *
G={193:"other volume",131:"article number for page",36:"advance pages",46:"advance pages",58:"advance pages",134:"article ID",135:"article ID"}
T=collections.Counter(); P=collections.Counter()
for l in open(sys.argv[1]):
    r=json.loads(l)
    if r["call"]!="C" or not r["copy"].startswith("real"): continue
    R,F,E=build(r["copy"]); back={f["id"]:f["o"] for f in F}
    for c in r["checks"]:
        j=back.get(c.get("unit") or c.get("id"))
        if j in G:
            t=f"{c.get('evidence')} {c.get('problem') or ''}"; rec=REC[j]; named=rec["first_page"] in t or bool(re.search("advance|article (id|number|locator)",t,re.I))
            v="flagged" if c.get("ok") is not True else "passed, difference named" if named else "passed, difference not mentioned"; T[G[j],v]+=1; P[r["model"],v]+=1
            if v.startswith("passed"): print(r["model"][:9],r["copy"],j,v,"|",t[:150])
for k in (T,P):
    for a,n in sorted(k.items()): print(a,n)
print("total",sum(T.values()))
