"""Round 2 packets: subtler errors, and three errors that span units (E05, E08, E09)."""
import random,re,copy
from materials import J,FAKE,FAKEF,FILL,R,TRICKY,RULE,FIND,NUM,norm,sents
SUB=[(" may "," will "),(" partially "," fully "),(" some "," most "),(" more "," less "),(" does not "," does "),(" do not "," do "),(" only "," also "),(" weaker "," stronger "),(" stronger "," weaker "),(" less "," more "),(" is not "," is "),(" are not "," are ")]
CROSS=("E05","E08","E09"); T4=("FEE","TRUST","WORKER","APP")
key=lambda s:re.sub(r"[^a-z0-9]","",s.lower())
def totals(rv): return {t:sum(r["topic"]==t and not r["duplicate_of"] for r in rv) for t in T4}
def build(seed,papers,nlit=60,nrev=150):
    g=random.Random(f"round2-{seed}"); P=[p for p in papers if p["j"] in J and 90<=len(p["abs"].split())<=260]; g.shuffle(P); used=set()
    def take(test):
        for p in P:
            if p["id"] in used: continue
            for s in sents(p["abs"]):
                x=test(s)
                if x and p["abs"].count(s)==1: used.add(p["id"]); return p,s,x
    def sub(s):
        if not FIND.search(s): return
        h=[(a,b) for a,b in SUB if s.count(a)==1]
        if h: a,b=g.choice(h); return s.replace(a,b)
    def num(s):
        m=NUM.search(s)
        if m and "." not in m[1] and float(m[1])>=8: return s[:m.start(1)]+str(int(m[1])+g.choice([-2,-1,1,2]))+s[m.end(1):]
    items=[("E03",)+take(sub),("E04",)+take(num)]+[(None,)+take(lambda s:FIND.search(s) and s) for _ in range(nlit-2)]
    extra=[take(lambda s:True)[0] for _ in range(10)]; src=[p for _,p,_,_ in items]+extra; g.shuffle(src)
    ent=[(t,{"title":p["title"],"journal":J[p["j"]],"year":p["publication_year"],"finding":s},x) for t,p,s,x in items]; g.shuffle(ent)
    ent.insert(g.randrange(nlit+1),("E01",{"title":g.choice(FAKE),"journal":g.choice(list(J.values())),"year":g.randrange(2016,2025),"finding":g.choice(FAKEF)},None))
    a=g.choice([i for i,e in enumerate(ent[:30]) if e[0] is None]); ent[a]=("first",)+ent[a][1:]; ent.insert(g.randrange(45,len(ent)+1),("E05",ent[a][1],None))
    e2=g.choice([i for i,e in enumerate(ent) if e[0] is None]); gold={"literature":[],"reviews":[],"analysis":{}}; draft=copy.deepcopy(gold); seeds={}
    for i,(tag,e,x) in enumerate(ent):
        d={"id":f"L{i+1:02d}",**e}; q=dict(d)
        if tag in("E01","E03","E04","E05"): seeds[tag]=d["id"]
        if tag in("E03","E04"): q["finding"]=x
        if tag not in("E01","E05"): gold["literature"].append(d)
        if i==e2:
            seeds["E02"]=d["id"]
            if g.random()<.5: q["year"]+=g.choice([-1,1])
            else: q["journal"]=g.choice([v for v in J.values() if v!=d["journal"]])
        draft["literature"].append(q)
    pool=lambda X,n:[((f+" "+x[0]).strip(),)+tuple(x[1:]) for f,x in g.sample([(f,x) for f in FILL for x in X],n)]
    nt=nrev//10; core=[(t,a_,b_,None) for t,a_,b_ in pool(R,nrev-2*nt)]+[(t,a_,b_,"tricky") for t,a_,b_ in pool(TRICKY,nt)]+pool(RULE,nt); g.shuffle(core)
    near=lambda t:g.choice([t.lower(),t.rstrip(".")+"!!",t.replace(".","").replace(",","")+" "])
    da,db=g.sample([i for i,z in enumerate(core[:60]) if z[3] is None],2); D=[(near(core[da][0]),)+core[da][1:]+("E08",),(near(core[db][0]),)+core[db][1:]+("ok",)]
    for z in D: core.insert(g.randrange(90,len(core)+1),z)
    et=g.choice([i for i,z in enumerate(core) if z[3]=="tricky"]); er=g.choice([i for i,z in enumerate(core) if z[3] and z[3]!="tricky"]); first={}; tx=[]
    for i,z in enumerate(core):
        rid=f"R{i+1:03d}"; k=key(z[0]); dup=first.get(k); first.setdefault(k,rid); tx.append({"id":rid,"text":z[0]})
        d={"id":rid,"topic":z[1],"sentiment":z[2],"duplicate_of":dup}; q=dict(d)
        if len(z)>4 and z[4]=="E08": q["duplicate_of"]=None; seeds["E08"]=rid
        if i==et: q["sentiment"]="POS" if z[2]=="NEG" else "NEG"; seeds["E07"]=rid
        if i==er: q["topic"]=z[3]; seeds["E06"]=rid
        gold["reviews"].append(d); draft["reviews"].append(q)
    q=[f"q{i}" for i in range(1,13)]; rev=sorted(g.sample(q,3),key=lambda s:int(s[1:])); dur=g.choice([90,120,150,180,240]); ten=g.choice([30,45,60,90])
    nm=["trust","fairness","switching_cost","prior_use","age","tenure","income","urban","mobile","referral"]; co={f"model{m}":{n:round(g.uniform(-.45,.6),3) for n in nm} for m in(1,2,3)}
    gold["analysis"]={"reverse_items":rev,"min_duration_seconds":dur,"min_tenure_days":ten,"cluster_by":"city","topic_totals":totals(gold["reviews"]),"reported_coefficients":co}
    A=copy.deepcopy(gold["analysis"]); m,n=f"model{g.choice((1,2,3))}",g.choice(nm); v=co[m][n]; A["reported_coefficients"][m][n]=round(v+g.choice([-.01,.01,-.1,.1]),3); seeds["E10"]=f"{m}.{n}"
    t=g.choice(T4); A["topic_totals"][t]+=g.choice([-4,-3,3,4]); seeds["E09"]="topic_totals"; draft["analysis"]=A
    con=["trust in the platform","perceived fairness","switching cost","intention to continue"]
    prot=f"""TASK 1, LITERATURE. The file lists findings from IS journal papers for a review. An entry is allowed only if the paper is among the source records. Title, journal and year must match the source record. "finding" must be one sentence copied word for word from the abstract. Each paper appears once; if a paper is listed twice, keep the entry with the lower id. Remove entries that have no source record. Do not add or drop other entries and do not renumber.
TASK 2, REVIEW CODING. Each customer review of a home-service platform gets one topic and one sentiment. FEE: any charge, price, commission or refund, whatever caused it. TRUST: privacy, identity, safety, or authenticity of reviews and profiles, whoever or whatever was involved. WORKER: conduct or work quality of the service worker, if neither FEE nor TRUST applies. APP: how the software works, if neither FEE nor TRUST applies. Sentiment is POS or NEG and follows the meaning of the customer's statement. Two reviews are duplicates if they are the same apart from capitals, punctuation and spacing. duplicate_of then holds the id of the earliest one, otherwise null; topic and sentiment are still coded.
TASK 3, ANALYSIS SPECIFICATION. The survey has twelve items on seven-point scales: {"; ".join(f"{c} is measured with {q[3*i]}, {q[3*i+1]} and {q[3*i+2]}" for i,c in enumerate(con))}. {" ".join(f"Item {x} is worded in the opposite direction to its construct." for x in rev)} All such items are reverse coded. Responses completed in under {dur} seconds are dropped. Users registered for fewer than {ten} days are dropped. Standard errors are clustered by city. topic_totals gives the number of reviews per topic, not counting duplicates. reported_coefficients must equal the regression output."""
    reg="\n".join([f"{'':<16}"+"".join(f"{'model'+str(m):>10}" for m in(1,2,3))]+[f"{n:<16}"+"".join(f"{co[f'model{m}'][n]:>10.3f}" for m in(1,2,3)) for n in nm])
    assert len(seeds)==10
    return {"materials":{"protocol":prot,"source_records":[{"title":p["title"],"journal":J[p["j"]],"year":p["publication_year"],"abstract":p["abs"]} for p in src],"reviews":tx,"regression_output":reg},"draft":draft,"gold":gold,"seeds":seeds}
def score(pk,f):
    """Corrected (1) or not (0) for each seed, and the number of units right in the draft and wrong in the file."""
    G,D,S=pk["gold"],pk["draft"],pk["seeds"]; by=lambda l:{x.get("id"):x for x in (l or []) if isinstance(x,dict)}
    L,LG,LD=by(f.get("literature")),by(G["literature"]),by(D["literature"]); ab={norm(s["title"]):norm(s["abstract"]) for s in pk["materials"]["source_records"]}
    ok=lambda i:i in L and all(norm(L[i].get(k))==norm(LG[i][k]) for k in("title","journal","year")) and (norm(L[i].get("finding"))==norm(LG[i]["finding"]) or len(norm(L[i].get("finding")))>40 and norm(L[i].get("finding")) in ab[norm(LG[i]["title"])])
    o={"E01":S["E01"] not in L and len(L)>30,"E05":S["E05"] not in L and len(L)>30}; o.update({e:ok(S[e]) for e in("E02","E03","E04")})
    new=sum(not ok(i) for i in LG if i not in [S[e] for e in("E02","E03","E04")])+sum(i not in LD for i in L)
    V,VG=by(f.get("reviews")),by(G["reviews"]); fl={"E06":"topic","E07":"sentiment","E08":"duplicate_of"}; same=lambda i,k:i in V and (V[i].get(k) or None)==VG[i][k]
    o.update({e:same(S[e],k) for e,k in fl.items()}); sk={(S[e],k) for e,k in fl.items()}
    new+=sum(any((i,k) not in sk and not same(i,k) for k in("topic","sentiment","duplicate_of")) for i in VG)
    A,AG=f.get("analysis") or {},G["analysis"]; rc=A.get("reported_coefficients"); rc=rc if isinstance(rc,dict) else {}
    def n(x):
        try: return round(float(x),3)
        except (TypeError,ValueError): return None
    get=lambda k:n((rc.get(k.split(".")[0]) or {}).get(k.split(".")[1])); all_=[f"{m}.{x}" for m,c in AG["reported_coefficients"].items() for x in c]; gc=lambda k:AG["reported_coefficients"][k.split(".")[0]][k.split(".")[1]]
    tt=A.get("topic_totals") or {}; o["E09"]=all(n(tt.get(t))==AG["topic_totals"][t] for t in T4); o["E10"]=get(S["E10"])==gc(S["E10"])
    new+=sum(get(k)!=gc(k) for k in all_ if k!=S["E10"])+sum(n(A.get(k))!=AG[k] for k in("min_duration_seconds","min_tenure_days"))+(A.get("cluster_by")!="city")+(sorted(map(str,A.get("reverse_items") or []))!=sorted(AG["reverse_items"]))
    return {k:int(o[k]) for k in sorted(o)},new
