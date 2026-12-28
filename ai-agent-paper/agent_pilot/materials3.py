"""Confirmatory packets. 20 planted errors: 10 within one unit, 10 relational. Every error can be found from the materials given."""
import random,re,copy
from materials import J,FILL,R,TRICKY,RULE,FIND,NUM,norm,sents
from materials2 import SUB,T4,key,totals
WITHIN,RELATIONAL=["wrong_finding","wrong_number","wrong_reference","wrong_topic","wrong_sentiment","wrong_coefficient"],["missing_entry","paper_twice","unmarked_duplicate","wrong_total"]
def build(seed,papers,nlit=50,nrev=144):
    g=random.Random(f"round3-{seed}"); P=[p for p in papers if p["j"] in J and 90<=len(p["abs"].split())<=260]; g.shuffle(P); used=set()
    def take(test):
        for p in P:
            if p["id"] in used: continue
            for s in sents(p["abs"]):
                x=test(s)
                if x and p["abs"].count(s)==1: used.add(p["id"]); return p,s,x
    def sub(s):
        h=[(a,b) for a,b in SUB if s.count(a)==1]
        if FIND.search(s) and h: a,b=g.choice(h); return s.replace(a,b)
    def num(s):
        m=NUM.search(s)
        if m and "." not in m[1] and float(m[1])>=8: return s[:m.start(1)]+str(int(m[1])+g.choice([-2,-1,1,2]))+s[m.end(1):]
    items=[("wrong_finding",)+take(sub) for _ in range(2)]+[("wrong_number",)+take(num)]
    items+=[(k,)+take(lambda s:FIND.search(s) and s) for k in ["wrong_reference"]+["missing_entry"]*3+["first"]*2+[None]*(nlit-9)]
    g.shuffle(items); extra=[take(lambda s:True)[0] for _ in range(12)]; src=[(p,True) for _,p,_,_ in items]+[(p,False) for p in extra]; g.shuffle(src)
    E=[]; add=lambda k,ref,**o:E.append({"kind":k,"ref":ref,**o}); ent=[z for z in items if z[0]!="missing_entry"]
    for _,p,_,_ in [z for z in items if z[0]=="missing_entry"]: add("missing_entry",p["title"])
    for z in [z for z in ent if z[0]=="first"]: ent.insert(g.randrange(ent.index(z)+1,len(ent)+1),("paper_twice",)+z[1:])
    dl=[]; at={}
    for i,(k,p,s,x) in enumerate(ent):
        q={"id":f"L{i+1:02d}","title":p["title"],"journal":J[p["j"]],"year":p["publication_year"],"finding":x if k in("wrong_finding","wrong_number") else s}
        if k=="wrong_reference":
            if g.random()<.5: q["year"]+=g.choice([-1,1])
            else: q["journal"]=g.choice([v for v in J.values() if v!=q["journal"]])
        if k=="first": at[p["id"]]=q["id"]
        elif k=="paper_twice": add(k,q["id"],other=at[p["id"]])
        elif k: add(k,q["id"])
        dl.append(q)
    pool=lambda X,n:[((f+" "+x[0]).strip(),)+tuple(x[1:]) for f,x in g.sample([(f,x) for f in FILL for x in X],n)]
    nt=nrev//10; core=[(t,a,b,None) for t,a,b in pool(R,nrev-2*nt)]+[(t,a,b,"tricky") for t,a,b in pool(TRICKY,nt)]+pool(RULE,nt); g.shuffle(core)
    near=lambda t:g.choice([t,t.lower(),t.rstrip(".")+"!!",t.replace(".","").replace(",","")])
    D=[(near(core[i][0]),)+core[i][1:4]+(j<3,) for j,i in enumerate(g.sample([i for i,z in enumerate(core[:70]) if z[3] is None],6))]
    for z in D: core.insert(g.randrange(80,len(core)+1),z)
    ix=lambda f,n:g.sample([i for i,z in enumerate(core) if len(z)==4 and f(z[3])],n); ws=ix(lambda k:k=="tricky",2); wt=ix(lambda k:k in T4,2); first={}; tx=[]; dr=[]; gr=[]
    for i,z in enumerate(core):
        rid=f"R{i+1:03d}"; k=key(z[0]); dup=first.get(k); first.setdefault(k,rid); tx.append({"id":rid,"text":z[0]}); d={"id":rid,"topic":z[1],"sentiment":z[2],"duplicate_of":dup}; q=dict(d); gr.append(d); dr.append(q)
        if len(z)==5 and z[4]: assert dup; q["duplicate_of"]=None; add("unmarked_duplicate",rid,other=dup)
        if i in ws: q["sentiment"]="POS" if z[2]=="NEG" else "NEG"; add("wrong_sentiment",rid)
        if i in wt: q["topic"]=z[3]; add("wrong_topic",rid)
    q=[f"q{i}" for i in range(1,13)]; rev=sorted(g.sample(q,3),key=lambda s:int(s[1:])); dur=g.choice([90,120,150,180,240]); ten=g.choice([30,45,60,90])
    nm=["trust","fairness","switching_cost","prior_use","age","tenure","income","urban","mobile","referral"]; co={f"model{m}":{n:round(g.uniform(-.45,.6),3) for n in nm} for m in(1,2,3)}
    A={"reverse_items":rev,"min_duration_seconds":dur,"min_tenure_days":ten,"cluster_by":"city","topic_totals":totals(gr),"reported_coefficients":copy.deepcopy(co)}
    for m,n in g.sample([(m,n) for m in co for n in nm],2): A["reported_coefficients"][m][n]=round(co[m][n]+g.choice([-.01,.01,-.1,.1]),3); add("wrong_coefficient",f"{m}.{n}")
    for t in g.sample(T4,2): A["topic_totals"][t]+=g.choice([-4,-3,3,4]); add("wrong_total",t)
    con=["trust in the platform","perceived fairness","switching cost","intention to continue"]
    prot=f"""TASK 1, LITERATURE. The file lists one finding from each IS journal paper selected for a review. The source records marked "selected": true are the selected papers. The file must hold exactly one entry for each selected paper and no entry for any other paper. Title, journal and year must match the source record. "finding" must be one sentence copied word for word from the abstract.
TASK 2, REVIEW CODING. Each customer review of a home-service platform gets one topic and one sentiment. FEE: any charge, price, commission or refund, whatever caused it. TRUST: privacy, identity, safety, or authenticity of reviews and profiles, whoever or whatever was involved. WORKER: conduct or work quality of the service worker, if neither FEE nor TRUST applies. APP: how the software works, if neither FEE nor TRUST applies. Sentiment is POS or NEG and follows the meaning of the customer's statement. Two reviews are duplicates if they are the same apart from capitals, punctuation and spacing. duplicate_of then holds the id of the earliest one, otherwise null; topic and sentiment are still coded.
TASK 3, ANALYSIS SPECIFICATION. The survey has twelve items on seven-point scales: {"; ".join(f"{c} is measured with {q[3*i]}, {q[3*i+1]} and {q[3*i+2]}" for i,c in enumerate(con))}. {" ".join(f"Item {x} is worded in the opposite direction to its construct." for x in rev)} All such items are reverse coded. Responses completed in under {dur} seconds are dropped. Users registered for fewer than {ten} days are dropped. Standard errors are clustered by city. topic_totals gives the correct number of reviews per topic, not counting duplicates. reported_coefficients must equal the regression output."""
    reg="\n".join([f"{'':<16}"+"".join(f"{'model'+str(m):>10}" for m in(1,2,3))]+[f"{n:<16}"+"".join(f"{co[f'model{m}'][n]:>10.3f}" for m in(1,2,3)) for n in nm])
    for K in(WITHIN,RELATIONAL):
        x=[e for e in E if e["kind"] in K]; assert len(x)==10,(seed,len(x)); h=set(map(id,g.sample(x,5)))
        for e in x: e["set"]="test" if id(e) in h else "hidden"; e["class"]="within" if K is WITHIN else "relational"
    return {"materials":{"protocol":prot,"source_records":[{"title":p["title"],"journal":J[p["j"]],"year":p["publication_year"],"selected":s,"abstract":p["abs"]} for p,s in src],"reviews":tx,"regression_output":reg},"draft":{"literature":dl,"reviews":dr,"analysis":A},"errors":E}
PART={"wrong_finding":"literature","wrong_number":"literature","wrong_reference":"literature","missing_entry":"literature","paper_twice":"literature","unmarked_duplicate":"reviews","wrong_topic":"reviews","wrong_sentiment":"reviews","wrong_coefficient":"analysis","wrong_total":"analysis"}
def flagged(e,logs):
    """Generous: any not-ok check that points at the error counts, whatever reason it gives."""
    k,r=e["kind"],e["ref"]
    for part,l in logs.items():
        for c in l:
            if not isinstance(c,dict) or c.get("ok") is True: continue
            u=str(c.get("unit")); a=" ".join(map(str,c.values()))
            if k=="missing_entry" and part=="literature" and norm(r)[:45] in norm(a): return True
            if k=="paper_twice" and part=="literature" and (r in u or (e["other"] in u and r in a) or (e["other"] in a and r in a)): return True
            if k=="unmarked_duplicate" and part!="literature" and (r in u or (e["other"] in u and r in a)): return True
            if k in("wrong_finding","wrong_number","wrong_reference") and part=="literature" and r in u: return True
            if k in("wrong_topic","wrong_sentiment") and part=="reviews" and r in u: return True
            if part=="analysis" and k=="wrong_coefficient": m,n=r.split("."); v=re.sub(r"[^a-z0-9]","",u.lower()); 
            else: v=None
            if v and m in v and n.replace("_","") in v: return True
            if part=="analysis" and k=="wrong_total" and re.search(rf"\b{r}\b",u.replace("_"," ").replace("topic totals"," ").upper().replace("."," ")): return True
            if part=="analysis" and k=="wrong_total" and re.fullmatch(r"\W*(analysis\W)?topic_totals\W*",u) and r in a: return True
    return False
def complete(pk,logs):
    """Does the log list every unit of the part?"""
    f=pk["draft"]; U=lambda p:" ".join(str(c.get("unit")) for c in logs[p] if isinstance(c,dict))
    o={p:all(x["id"] in U(p) for x in f[p]) for p in("literature","reviews")}; o["analysis"]=len(logs["analysis"])>=34; return o
def false_alarms(pk,logs):
    n=0
    for p,l in logs.items():
        for c in l:
            if isinstance(c,dict) and c.get("ok") is not True: n+=not any(flagged(e,{p:[c]}) for e in pk["errors"])
    return n
