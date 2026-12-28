"""Task 1: check the qualitative coding of real online comments. Consensus codes and natural deviations come from the human raters of GoEmotions."""
import pandas as pd,random,re,collections,os
HERE=os.path.dirname(os.path.abspath(__file__))
BOOK={"admiration":"finding something impressive or worthy of respect","amusement":"finding something funny or entertaining","anger":"a strong feeling of displeasure or hostility","annoyance":"mild anger or irritation","approval":"having or expressing a favorable opinion","caring":"showing kindness and concern for others","confusion":"lack of understanding, uncertainty","curiosity":"a wish to know or learn something","desire":"a strong wish for something to have or to happen","disappointment":"sadness or displeasure because hopes were not met","disapproval":"having or expressing an unfavorable opinion","disgust":"revulsion at something unpleasant or offensive","embarrassment":"self-consciousness, shame or awkwardness","excitement":"great enthusiasm and eagerness","fear":"being afraid or worried","gratitude":"thankfulness and appreciation","grief":"intense sorrow, especially after a death","joy":"pleasure and happiness","love":"strong positive affection","nervousness":"apprehension, worry, anxiety","optimism":"hopefulness about the future","pride":"pleasure in one's own achievements or those of close others","realization":"becoming aware of something","relief":"reassurance after anxiety or distress","remorse":"regret or guilt","sadness":"emotional pain, sorrow","surprise":"being astonished by something unexpected","neutral":"no clear emotion"}
POS="admiration amusement approval caring excitement gratitude joy love optimism pride relief".split(); NEG="anger annoyance disappointment disapproval disgust embarrassment fear grief nervousness remorse sadness".split()
BAD=re.compile(r"\b(fuck\w*|shit\w*|cunt\w*|bitch\w*|dick\w*|cock\w*|puss\w*|sex\w*|rap(e|ed|ist)\w*|porn\w*|nig\w*|fag\w*|retard\w*|slut\w*|whore\w*|kill\w*|suicid\w*|ass|asshole\w*|cum|penis|vagina|tits?|boobs?|nude\w*|trann\w*|jew\w*|nazi\w*|muslim\w*|pedo\w*)\b",re.I)
def load():
    D=pd.concat([pd.read_csv(f"{HERE}/data/go{i}.csv") for i in(1,2,3)]); C=list(D.columns); L=C[C.index("example_very_unclear")+1:]; V=D[L].values
    D["l"]=[tuple(L[i] for i,v in enumerate(r) if v) for r in V]; U,N=[],[]
    for i,g in D.groupby("id"):
        l=list(g["l"]); t=re.sub(r"\s+"," ",str(g["text"].iloc[0])).strip()
        if len(l)<3 or any(len(x)!=1 for x in l) or g["example_very_unclear"].any() or not 6<=len(t.split())<=28 or BAD.search(t) or '"' in t: continue
        (k,n),*r=collections.Counter(x[0] for x in l).most_common()
        if n==len(l): U.append((i,t,k))
        elif n==len(l)-1 and n>=3: N.append((i,t,k,r[0][0]))
    return U,N
def alter(t,h):
    """Same meaning, not word for word: drop or add a filler word, or open or close a contraction."""
    w=t.split(); o=[]
    S={"i'm":"I am","it's":"it is","don't":"do not","can't":"cannot","that's":"that is","you're":"you are","didn't":"did not","doesn't":"does not","i've":"I have","isn't":"is not","won't":"will not","he's":"he is","they're":"they are"}
    for i,x in enumerate(w):
        k=x.lower().replace("\u2019","'")
        if k in S: o.append(w[:i]+[S[k]]+w[i+1:])
        if 0<i<len(w)-1 and k in("really","so","just","very","the","that","a","this","pretty","actually","even","still","all"): o.append(w[:i]+w[i+1:])
        if 0<i<len(w)-1 and k in("is","was","are"): o.append(w[:i+1]+["really"]+w[i+1:])
    return " ".join(h.choice(o)) if o else None
def span(t,h):
    w=t.split(); n=max(5,round(.7*len(w))); a=h.randrange(len(w)-n+1) if len(w)>n else 0; return " ".join(w[a:a+n])
def near_dup(t,h):
    a=t.rstrip(".!? "); return h.choice([a.lower()+"!!",a+" lol",a.replace(",","")+"...",a[0].lower()+a[1:]+"." if not t.endswith(".") else a[0].lower()+a[1:]])
def packets(n=30,size=50):
    U,N=load(); g=random.Random("coding"); g.shuffle(U); g.shuffle(N); half=len(N)//2; DISC,HELD=N[:half],N[half:]; near=collections.defaultdict(collections.Counter)
    for _,_,c,d in DISC: near[c][d]+=1
    cn=collections.Counter(c for _,_,c,_ in DISC); neu=[u for u in U if u[2]=="neutral"]; oth=[u for u in U if u[2]!="neutral"]
    def take(ok):
        for P in((oth,neu) if g.random()<.75 else (neu,oth)):
            for i in range(len(P)-1,-1,-1):
                if ok(P[i]): return P.pop(i)
        raise RuntimeError("pool empty")
    def unit(u,code=None,kind=None,**k): return {"comment":u[1],"code":code or u[2],"quote":span(u[1],g),"duplicate_of":None,"kind":kind,"consensus":u[2],**k}
    def finish(E,m,name,count):
        F=[]; 
        while len(E)+len(F)<m-2: F.append(unit(take(lambda u:True)))
        X=E+F; g.shuffle(X)
        for kind in(["unmarked_duplicate"]*2+[None]*2 if count else [None]*2):   # the original is a clean unit placed before its duplicate
            s=g.choice([i for i,x in enumerate(X[:-3]) if x["kind"] is None and not x["duplicate_of"] and "o" not in x]); X[s]["o"]=1; a=X[s]; d={**a,"comment":near_dup(a["comment"],g),"kind":kind,"src":a}; d["quote"]=span(d["comment"],g); d["duplicate_of"]=None if kind else a; X.insert(g.randrange(s+1,len(X)+1),d)
        for i,x in enumerate(X): x["id"]=f"C{i+1:02d}"
        for x in X:
            if x["duplicate_of"]: x["duplicate_of"]=x["duplicate_of"]["id"]
            x["src"]=x["src"]["id"] if x.get("src") else None; x.pop("o",None)
        T=collections.Counter(x["code"] for x in X if not x["duplicate_of"]); W={}
        if count:
            for k in g.sample([k for k,v in T.items() if v>=2],2): W[k]=T[k]+g.choice((-1,1))
        return {"name":name,"units":X,"counts":{k:W.get(k,T[k]) for k in sorted(T)},"wrong_counts":sorted(W)}
    out=[]
    for p in range(1,n+1):
        E=[]
        for _ in range(2): u=take(lambda u:u[2] in POS+NEG); E.append(unit(u,g.choice([c for c in(NEG if u[2] in POS else POS) if c not in("grief","relief","pride")]),"far_code"))
        for _ in range(2): c=g.choices(list(cn),list(cn.values()))[0]; u=take(lambda u:u[2]==c); E.append(unit(u,g.choices(list(near[c]),list(near[c].values()))[0],"near_code"))
        for _ in range(2):
            for _ in range(200):
                u=take(lambda u:True); q=alter(span(u[1],g),g)
                if q and q.lower() not in u[1].lower(): break
            E.append({**unit(u),"kind":"altered_quote","quote":q})
        out.append(finish(E,size-2,f"coding{p}",True))
    nat=[]
    H=HELD[:80]
    for k in range(0,len(H)-9,10): nat.append(finish([{**unit(x[:3],x[3],"natural")} for x in H[k:k+10]],size,f"natural{k//10+1}",False))
    return out,nat,{"unanimous":len(U),"natural":len(N),"left_other":len(oth),"left_neutral":len(neu)}
RULES="The code is the emotion that the comment expresses, as defined in the codebook. The quote comes from the comment. If the same comment occurs twice, even with small changes in spelling or punctuation, duplicate_of of the later one names the earlier one. The count table gives, for each code, the number of units with this code, without units marked as duplicates."
ARM={"base":"","attention":" Pay particular attention to the wording of every quote.","explicit":" The quote must match the comment word for word. A changed, added or missing word within the quote is an error, even if the meaning stays the same."}
def prompt(P,arm):
    import json
    return "A research assistant coded online comments for a study. Each unit has the comment, one code, a quote from the comment, and a duplicate mark.\n\nCODEBOOK\n"+"\n".join(f"{k}: {v}" for k,v in BOOK.items())+"\n\nCODED UNITS\n"+"\n".join(json.dumps({"id":x["id"],"comment":x["comment"],"code":x["code"],"quote":x["quote"],"duplicate_of":x["duplicate_of"]},ensure_ascii=False) for x in P["units"])+"\n\nCOUNT TABLE\n"+"\n".join(f"COUNT-{k}: {v}" for k,v in P["counts"].items())+"\n\nRULES\n"+RULES+ARM[arm]
def key(P):
    """unit id -> error kind (None = clean); a duplicate may be flagged at either unit."""
    K={x["id"]:x["kind"] for x in P["units"]}; K.update({f"COUNT-{k}":"wrong_count" if k in P["wrong_counts"] else None for k in P["counts"]}); alt={x["id"]:[x["src"]] for x in P["units"] if x["kind"]=="unmarked_duplicate"}
    return K,alt
if __name__=="__main__":
    P,N,i=packets(); print(i,len(P),len(N)); print(collections.Counter(k for p in P for k in key(p)[0].values())); print(prompt(P[0],"explicit")[:200])
    for p in P[:3]:
        for x in p["units"]:
            if x["kind"]: print(x["id"],x["kind"],"|",x["comment"],"|",x["code"],"<-",x["consensus"],"|",x["quote"],"|",x["src"])
        print(p["counts"],p["wrong_counts"])
    print("NATURAL",[(x["comment"],x["code"],x["consensus"]) for x in N[0]["units"] if x["kind"]][:6])
