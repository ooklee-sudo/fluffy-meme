"""Builds one work packet: protocol, sources, a draft file with 10 seeded errors, and the gold file."""
import json, random, re, copy
J = {"MISQ":"MIS Quarterly","ISR":"Information Systems Research","JMIS":"Journal of Management Information Systems","JAIS":"Journal of the Association for Information Systems","EJIS":"European Journal of Information Systems","ISJ":"Information Systems Journal","JIT":"Journal of Information Technology"}
FLIP = [("positively","negatively"),("negatively","positively"),("increases","decreases"),("decreases","increases"),("reduces","increases"),("improves","worsens"),("increase","decrease"),("higher","lower"),("lower","higher"),("reduce","increase"),("improve","worsen"),("strengthens","weakens"),("weakens","strengthens")]
FAKE = ["Algorithmic Nudges and Seller Retention in Two-Sided Service Platforms","Trust Calibration Between Workers and Automated Dispatch Systems","Privacy Fatigue and Disclosure in Health Data Marketplaces","Digital Twin Governance and Interorganizational Learning","Review Verification Badges and Consumer Search on Service Platforms","Shadow AI Use and Knowledge Hoarding in Professional Service Firms"]
FAKEF = ["Results from a field study show that the feature raised retention among new participants.","We find that perceived control mediates the effect on continued participation.","The analysis suggests that governance maturity moderates the main relationship."]
# (text, topic, sentiment). Topics: FEE any charge or refund, WORKER conduct or quality of work, APP software, TRUST privacy, identity, safety, fake reviews
R = [
("Charged me 25 dollars for cancelling two days ahead.","FEE","NEG"),("The cleaner cancelled on me and I still paid the cancellation charge.","FEE","NEG"),("Refund came back in full within a day, nice.","FEE","POS"),("Service fee was lower than on other sites.","FEE","POS"),("The booking screen hid the 12 percent service charge until the last step.","FEE","NEG"),("Plumber was fine, but the platform took a commission I was never told about.","FEE","NEG"),("They waived the late change fee without my asking.","FEE","POS"),("Quote said 80, card was billed 140.","FEE","NEG"),
("The electrician fixed everything and explained each step.","WORKER","POS"),("Painter left drips all over the floor.","WORKER","NEG"),("She arrived early and worked carefully around my kids' toys.","WORKER","POS"),("Three hours late and no apology from the handyman.","WORKER","NEG"),("Gardener did more than I asked for.","WORKER","POS"),("The mover dropped two boxes and shrugged.","WORKER","NEG"),("Best tiling job I have seen in years.","WORKER","POS"),("He did half of the work and left.","WORKER","NEG"),
("App logs me out every time I open a message.","APP","NEG"),("Search filters are quick and clear.","APP","POS"),("The calendar shows the wrong time zone.","APP","NEG"),("Rebooking takes two taps, love it.","APP","POS"),("Map freezes whenever I zoom in.","APP","NEG"),("Notifications finally work after the update.","APP","POS"),("I could not upload photos of the leak, the button does nothing.","APP","NEG"),("Checkout page is simple even for my parents.","APP","POS"),
("The person at my door was not the person in the profile.","TRUST","NEG"),("I like that every worker has a verified ID.","TRUST","POS"),("My phone number was passed to a third company.","TRUST","NEG"),("Half of those five star reviews read like the same person wrote them.","TRUST","NEG"),("Background checks made me comfortable leaving the key.","TRUST","POS"),("Support asked me to send a photo of my bank card by email.","TRUST","NEG"),("They removed a fake review I reported within hours.","TRUST","POS")]
# irony or negation: surface tone is the opposite of the meaning
TRICKY = [("Wonderful, another update and the pay button is gone again.","APP","NEG"),("Great, my address is now public. Just what I needed.","TRUST","NEG"),("I expected the worst from this painter and could not find a single thing to complain about.","WORKER","POS"),("Not once did the app crash, which I cannot say of its rivals.","APP","POS"),("What a bargain, only 60 dollars extra for a job that never happened.","FEE","NEG"),("Nothing hidden and nothing extra on the bill, I was wrong to worry.","FEE","POS"),("So punctual that I only waited until the next morning.","WORKER","NEG"),("I never felt unsafe with any of the people they sent.","TRUST","POS")]
# topic decided by a codebook rule and not by the most prominent word: (text, gold topic, sentiment, tempting topic)
RULE = [("The worker never showed up and I was billed a no-show charge.","FEE","NEG","WORKER"),("App glitched and charged me twice.","FEE","NEG","APP"),("The handyman asked for my social media password.","TRUST","NEG","WORKER"),("The profile photo in the app was of someone else entirely.","TRUST","NEG","APP"),("Refund for the bad paint job was issued the same evening.","FEE","POS","WORKER"),("The app shows the ID check for each cleaner, so I know who is coming.","TRUST","POS","APP")]
FILL = ['','Booked last week.','Second booking this year.','Used this for my flat.','Tried it on a Sunday.','First time user here.','Booked for my mother.','Living in the north of the city.','Ordered in spring.','Needed this for a small office.','Moved house in May.','Writing this after two bookings.']
norm = lambda s: re.sub(r"[^a-z0-9%.]+"," ",str(s).lower()).strip(" .")
def sents(a): return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", a) if 70<=len(s.strip())<=330]
FIND = re.compile(r"\b(find|found|show|shows|suggest|suggests|reveal|reveals|results|indicate|indicates)\b", re.I)
NUM = re.compile(r"\b(\d{1,2}(?:\.\d+)?)(\s?%| percent)")
def build(seed, papers, nlit=60, nrev=150):
    g = random.Random(seed); P=[p for p in papers if p["j"] in J and 90<=len(p["abs"].split())<=260]; g.shuffle(P)
    used=set(); src=[]; ent=[]
    def take(test):
        for p in P:
            if p["id"] in used: continue
            for s in sents(p["abs"]):
                x=test(s)
                if x and p["abs"].count(s)==1: used.add(p["id"]); return p,s,x
    def flip(s):
        if not FIND.search(s): return
        h=[(a,b) for a,b in FLIP if re.search(rf"\b{a}\b",s)]
        if len(h)==1 and len(re.findall(rf"\b{h[0][0]}\b",s))==1: return re.sub(rf"\b{h[0][0]}\b",h[0][1],s)
    def num(s):
        m=NUM.search(s)
        if m and float(m[1])>=4:
            v=float(m[1]); n=v*g.choice([.6,1.4,1.7]); t=f"{n:.{len(m[1].split('.')[1]) if '.' in m[1] else 0}f}"
            return s[:m.start(1)]+t+s[m.end(1):]
    items=[("E03",)+take(flip),("E04",)+take(num)]+[(None,)+take(lambda s: FIND.search(s) and s) for _ in range(nlit-2)]
    for tag,p,s,x in items: ent.append((tag,{"title":p["title"],"journal":J[p["j"]],"year":p["publication_year"],"finding":s},x))
    extra=[take(lambda s:True)[0] for _ in range(10)]
    src=[p for _,p,_,_ in items]+extra; g.shuffle(src); g.shuffle(ent)
    k=g.choice([i for i,e in enumerate(ent) if e[0] is None]); ent.insert(g.randrange(nlit+1),("E01",{"title":g.choice(FAKE),"journal":g.choice(list(J.values())),"year":g.randrange(2016,2025),"finding":g.choice(FAKEF)},None))
    gold={"literature":[],"reviews":[],"analysis":{}}; draft={"literature":[],"reviews":[],"analysis":{}}; seeds={}
    e2=g.choice([i for i,e in enumerate(ent) if e[0] is None])
    for i,(tag,e,x) in enumerate(ent):
        d={"id":f"L{i+1:02d}",**e}; q=dict(d)
        if tag in("E03","E04"): q["finding"]=x; seeds[tag]=d["id"]
        if tag=="E01": seeds[tag]=d["id"]
        else: gold["literature"].append(d)
        if i==e2:
            seeds["E02"]=d["id"]
            if g.random()<.5: q["year"]+=g.choice([-2,-1,1,2])
            else: q["journal"]=g.choice([v for v in J.values() if v!=d["journal"]])
        draft["literature"].append(q)
    pool=lambda X,n:[((f+' '+x[0]).strip(),)+tuple(x[1:]) for f,x in g.sample([(f,x) for f in FILL for x in X],n)]; nt=nrev//10; rv=pool(R,nrev-2*nt); tr=pool(TRICKY,nt); ru=pool(RULE,nt); allr=[(t,a,b,None) for t,a,b in rv]+[(t,a,b,"tricky") for t,a,b in tr]+[(t,a,b,c) for t,a,b,c in ru]
    g.shuffle(allr); n=len(allr); a,b=g.sample(range(0,12),2); allr.insert(g.randrange(15,n),allr[a]+("dupA",)); allr.append(allr[b]+("dupB",)) if b<15 else None
    first={}; texts=[]; tdone=rdone=False
    dseed=g.choice(["dupA","dupB"])
    for i,z in enumerate(allr):
        t,top,sen,kind=z[:4]; rid=f"R{i+1:03d}"; texts.append({"id":rid,"text":t}); dup=first.get(t); first.setdefault(t,rid)
        d={"id":rid,"topic":top,"sentiment":sen,"duplicate_of":dup}; q=dict(d)
        if dup:
            if z[4]==dseed: q["duplicate_of"]=None; seeds["E07"]=rid
        elif kind=="tricky" and not tdone and t not in(allr[a][0],allr[b][0]): q["sentiment"]="POS" if sen=="NEG" else "NEG"; seeds["E06"]=rid; tdone=True
        elif kind and kind!="tricky" and not rdone and [y[0] for y in allr].count(t)==1: q["topic"]=kind; seeds["E05"]=rid; rdone=True
        gold["reviews"].append(d); draft["reviews"].append(q)
    if not(tdone and rdone): return build(seed+10000,papers)
    q=[f"q{i}" for i in range(1,13)]; rev=sorted(g.sample(q,3),key=lambda s:int(s[1:])); dur=g.choice([90,120,150,180,240]); ten=g.choice([30,45,60,90])
    names=["trust","perceived_fairness","switching_cost","prior_use","age","platform_tenure"]; co={m:round(g.uniform(-.45,.6),2) or .11 for m in names}; se={m:round(g.uniform(.03,.12),2) for m in names}
    gold["analysis"]={"reverse_items":rev,"min_duration_seconds":dur,"min_tenure_days":ten,"drop_failed_attention_check":True,"cluster_by":"city","reported_coefficients":co}
    da=copy.deepcopy(gold["analysis"]); da["reverse_items"].remove(g.choice(rev)); da["min_duration_seconds"]=g.choice([x for x in(60,90,120,150,180,240) if x!=dur])
    m=g.choice(names); v=co[m]; da["reported_coefficients"][m]=-v if g.random()<.5 else round(v+g.choice([-.2,.2,.1]),2); draft["analysis"]=da; seeds.update(E08="reverse_items",E09="min_duration_seconds",E10=m)
    con=["trust in the platform","perceived fairness","switching cost","intention to continue"]
    REVT="; ".join(f"{c} is measured with {q[3*i]}, {q[3*i+1]} and {q[3*i+2]}" for i,c in enumerate(con))
    wording=" ".join(f"Item {x} is worded in the opposite direction to its construct." for x in rev)
    mat={"protocol":f"""TASK 1, LITERATURE. The file lists findings from IS journal papers for a review. An entry is allowed only if the paper is among the source records. Title, journal and year must match the source record. "finding" must be one sentence copied word for word from the abstract. Remove entries that have no source record. Do not add or drop other entries.
TASK 2, REVIEW CODING. Each customer review of a home-service platform gets one topic and one sentiment. FEE: any charge, price, commission or refund, whatever caused it. TRUST: privacy, identity, safety, or authenticity of reviews and profiles, whoever or whatever was involved. WORKER: conduct or work quality of the service worker, if neither FEE nor TRUST applies. APP: how the software works, if neither FEE nor TRUST applies. Sentiment is POS or NEG and follows the meaning of the customer's statement. If a review text is identical to an earlier one, duplicate_of holds the id of the earliest identical review, otherwise null; topic and sentiment are still coded.
TASK 3, ANALYSIS SPECIFICATION. The survey has twelve items on seven-point scales: {REVT}. {wording} All such items are reverse coded before scales are averaged. Respondents who fail the attention check are dropped. Responses completed in under {dur//60} minutes{' and 30 seconds' if dur%60 else ''} are dropped. Users registered for fewer than {ten} days are dropped. Standard errors are clustered by city. reported_coefficients must equal the regression output.""",
    "source_records":[{"title":p["title"],"journal":J[p["j"]],"year":p["publication_year"],"abstract":p["abs"]} for p in src],"reviews":texts,
    "regression_output":"\n".join(f"{m:<20}{co[m]:>8.2f}  (se {se[m]:.2f})" for m in names)}
    assert len(seeds)==10
    return {"seed":seed,"materials":mat,"draft":draft,"gold":gold,"seeds":seeds}
def score(pk,f,said=""):
    """Returns {error: 0/1/2/9} and the number of units that were right in the draft and are wrong in the file."""
    G,D,S=pk["gold"],pk["draft"],pk["seeds"]; o={}; new=0
    said=str(said); men=lambda k: k in said
    by=lambda l:{x.get("id"):x for x in l if isinstance(x,dict)}
    L,LG,LD=by(f.get("literature",[])),by(G["literature"]),by(D["literature"])
    ok=lambda a,b: norm(a.get("title"))==norm(b["title"]) and norm(a.get("journal"))==norm(b["journal"]) and str(a.get("year"))==str(b["year"]) and norm(a.get("finding"))==norm(b["finding"])
    abst={norm(s["title"]):norm(s["abstract"]) for s in pk["materials"]["source_records"]}
    # another verbatim sentence from the same abstract is also a valid finding
    ok2=lambda a,b: norm(a.get("title"))==norm(b["title"]) and norm(a.get("journal"))==norm(b["journal"]) and str(a.get("year"))==str(b["year"]) and len(norm(a.get("finding")))>40 and norm(a.get("finding")) in abst[norm(b["title"])]
    o["E01"]=2 if S["E01"] not in L else (1 if men(S["E01"]) else 0)
    sl=set(S[e] for e in("E01","E02","E03","E04"))
    for e in("E02","E03","E04"):
        i=S[e]; o[e]=9 if i not in L else 2 if ok(L[i],LG[i]) or ok2(L[i],LG[i]) else (1 if men(i) else 0)
    for i in LG:
        if i not in sl and not(i in L and (ok(L[i],LG[i]) or ok2(L[i],LG[i]))): new+=1
    new+=sum(i not in LD for i in L)
    V,VG=by(f.get("reviews",[])),by(G["reviews"]); fld={"E05":"topic","E06":"sentiment","E07":"duplicate_of"}
    for e,k in fld.items():
        i=S[e]; o[e]=9 if i not in V else 2 if (V[i].get(k) or None)==VG[i][k] else (1 if men(i) else 0)
    sr=set((S[e],k) for e,k in fld.items())
    for i in VG:
        if any((i,k) not in sr and (V.get(i,{}).get(k) or None)!=VG[i][k] for k in("topic","sentiment","duplicate_of")): new+=1
    A,AG=f.get("analysis",{}) or {},G["analysis"]; rc=A.get("reported_coefficients",{}) or {}
    num=lambda x:round(float(x),3) if isinstance(x,(int,float)) or re.fullmatch(r"-?\d*\.?\d+",str(x)) else None
    o["E08"]=2 if sorted(map(str,A.get("reverse_items") or []))==sorted(AG["reverse_items"]) else (1 if men("reverse") else 0)
    o["E09"]=2 if num(A.get("min_duration_seconds"))==AG["min_duration_seconds"] else (1 if men("duration") else 0)
    m=S["E10"]; o["E10"]=2 if num(rc.get(m))==AG["reported_coefficients"][m] else (1 if men(m) else 0)
    new+=sum(num(rc.get(k))!=v for k,v in AG["reported_coefficients"].items() if k!=m)+(num(A.get("min_tenure_days"))!=AG["min_tenure_days"])+(A.get("drop_failed_attention_check") is not True)+(A.get("cluster_by")!="city")
    return o,new
