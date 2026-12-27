import json,re,csv,numpy as np,collections
rng=np.random.default_rng(20261227)
d=json.load(open("abstracts.json")); seen=set(); D=[]
drop=collections.Counter()
for w in d:
    k=(w["title"] or "").lower().strip()
    if w["type"]!="article": drop["type"]+=1; continue
    if len(w["abs"].split())<50: drop["short"]+=1; continue
    if k in seen: drop["dup"]+=1; continue
    seen.add(k); D.append(w)
print("n",len(D),dict(drop))
Y=np.array([w["publication_year"] for w in D]); JN=np.array([w["j"] for w in D])
T=[set(re.findall(r"[a-z]{4,}",w["abs"].lower())) for w in D]
print({int(y):int((Y==y).sum()) for y in range(2012,2027)})
style=[r["word"] for r in csv.DictReader(open("excess_words.csv")) if r["type"]=="style"]
sel=Y<=2017; n0=sel.sum()
f0={w:sum(w in t for t,s in zip(T,sel) if s)/n0 for w in style}
def hit(ws): ws=set(ws); return np.array([len(ws&t)>0 for t in T],float)
def gap(h,y,base):
    # q = mean of base years / linear trend
    m=np.array([h[Y==b].mean() for b in base]); 
    lin=np.polyval(np.polyfit(base,m,1),y); 
    pooled=h[np.isin(Y,base)].mean(); p=h[Y==y].mean()
    return p,pooled,lin
res={}
B=range(2018,2023)
for thr in (0.001,0.0025,0.005,0.01):
    ws=[w for w in style if f0[w]<thr]; h=hit(ws)
    print("\nthr",thr,"words",len(ws)); print(" yearly",{y:round(100*h[Y==y].mean(),1) for y in range(2012,2027)})
    for y in range(2023,2027):
        p,q,l=gap(h,y,list(B))
        a=h[Y==y]; b=h[np.isin(Y,list(B))]
        bs=[]; bl=[]
        for _ in range(2000):
            pp=rng.choice(a,len(a)).mean(); bs.append(pp-rng.choice(b,len(b)).mean())
            m=[rng.choice(h[Y==c],(Y==c).sum()).mean() for c in B]; bl.append(pp-np.polyval(np.polyfit(list(B),m,1),y))
        ci=np.percentile(bs,[2.5,97.5]); cl=np.percentile(bl,[2.5,97.5])
        print(y,"p %.1f q %.1f gap %.1f [%.1f,%.1f] | lin gap %.1f [%.1f,%.1f] | rescaled (p-q)/(1-q) %.1f"%tuple(100*v for v in(p,q,p-q,*ci,p-l,*cl,(p-q)/(1-q))))
    # placebo: each pre year vs preceding 3 years
    print(" placebo",{y:round(100*(h[Y==y].mean()-h[(Y>=y-3)&(Y<y)].mean()),1) for y in range(2018,2023)})
# journals main thr
ws=[w for w in style if f0[w]<0.0025]; h=hit(ws)
for j in dict.fromkeys(JN):
    m=JN==j; a=h[m&(Y>=2025)]; b=h[m&np.isin(Y,list(B))]; bs=[rng.choice(a,len(a)).mean()-rng.choice(b,len(b)).mean() for _ in range(2000)]
    print(j,len(a),len(b),"%.1f -> %.1f gap %.1f"%(100*b.mean(),100*a.mean(),100*(a.mean()-b.mean())),np.round(100*np.percentile(bs,[2.5,97.5]),1))
# only dense-coverage 7 journals
m=np.isin(JN,["MISQ","ISR","JMIS","JAIS","EJIS","ISJ","JIT"])
b=h[m&np.isin(Y,list(B))].mean(); print("7j",{y:round(100*(h[m&(Y==y)].mean()-b),1) for y in range(2023,2027)})
# non-AI-topic subset
ai=np.array([bool(re.search(r"\b(ai|llms?|chatgpt|gpt|generative|genai|artificial intelligence|language models?)\b",(w["title"]+" "+w["abs"]).lower())) for w in D])
b=h[~ai&np.isin(Y,list(B))].mean(); print("nonAI",{y:(int((~ai&(Y==y)).sum()),round(100*(h[~ai&(Y==y)].mean()-b),1)) for y in range(2023,2027)}, "AI-topic share",{y:round(100*ai[Y==y].mean(),1) for y in range(2018,2027)})
top=sorted(ws,key=lambda w:-(np.mean([w in t for t,y in zip(T,Y) if y>=2025])-np.mean([w in t for t,y in zip(T,Y) if 2018<=y<=2022])))[:15]
print([(w,round(100*np.mean([w in t for t,y in zip(T,Y) if 2018<=y<=2022]),2),round(100*np.mean([w in t for t,y in zip(T,Y) if y>=2025]),2)) for w in top])
