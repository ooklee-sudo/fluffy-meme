from app import *
import collections
print({c:len(v) for c,v in PL.items()},"reused",dict(REUSED)); print("abstract rows",sum(map(bool,map(ABS,range(213)))),"records",sum(map(bool,REC)))
for c in PL:
    R,F,E=build(c); assert not c.startswith("test") or collections.Counter(e["check"] for e in E)==collections.Counter("AAABBBCCCDDDEEE"),c
    ks={rk(f["text"]) for f in F}; a={r["o"] for r in R if ck(r["paper"]) not in ks}; assert a=={e["row"] for e in E if e["check"]=="A"}|set(NAT_A),(c,a)
    b={r["o"] for r in R if r["year"] not in r["paper"] or not all(r[k] for k in("context","description","analysis")) or r.get("twin")}; assert b=={e["row"] for e in E if e["check"]=="B"}|set(NAT_Y+NAT_E),(c,b)
    for e in E: ids=[r["id"] for r in R if r["o"]==e["row"]]; assert hit(e,[{"unit":ids[0]}] if e["check"]!="C" else [{"unit":f["id"]} for f in F if f["o"]==e["ref"]],R,F) and not hit(e,[],R,F)
for c in("test1","test2"):
    R,F,E=build(c)
    for e in E:
        r=[r for r in R if r["o"]==e["row"]][0]; print(e["kind"],"|",r["type"],r["paper"],r["year"],"|",(r["context"][:60],r["analysis"][:90]) if e["check"] in "DE" else "", [(f["text"][:190],showrec("",REC[f["o"]])) for f in F if f["o"]==e.get("ref")])
R,F,E=build("real1"); assert not E; p=prompts(R,F); print({k:len(v)//4 for k,v in p.items()})
