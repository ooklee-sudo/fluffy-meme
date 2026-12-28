"""Supplement for the four Elsevier journals: abstracts from Semantic Scholar for articles without an abstract in OpenAlex.
Same words, threshold, filters and baseline as marker_analysis.py; nothing is chosen from the new data.  elsevier_supplement.py fetch | analyze"""
import json,sys,re,csv,time,urllib.request,numpy as np
J={"JSIS":"0963-8687","DSS":"0167-9236","I&M":"0378-7206","I&O":"1471-7727"}
def g(u,data=None):
    for t in range(12):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,data=data,headers={"User-Agent":"python-client","Content-Type":"application/json"}),timeout=60))
        except Exception as e: err=e; print(err,flush=True); time.sleep(3+2*t)
    raise SystemExit(f"failed {err}")
if sys.argv[1]=="fetch":
    W=[]
    for j in J:                                             # cursor paging was throttled, so one page per half year
        for y in range(2012,2027):
            for d in (f"{y}-01-01,to_publication_date:{y}-06-30",f"{y}-07-01,to_publication_date:{y}-12-31"):
                r=g(f"https://api.openalex.org/works?per-page=200&filter=primary_location.source.issn:{J[j]},from_publication_date:{d},has_abstract:false&select=id,doi,title,type,publication_year"); W+=[{**w,"j":j} for w in r["results"] if w["doi"]]
                if r["meta"]["count"]>200: print("TRUNC",j,d)
        print(j,len(W),flush=True)
    print("works without abstract in OpenAlex",len(W),flush=True); B=[W[i:i+400] for i in range(0,len(W),400)]; n=0
    for b in B:
        for w,x in zip(b,g("https://api.semanticscholar.org/graph/v1/paper/batch?fields=abstract",json.dumps({"ids":["DOI:"+w["doi"].split("org/",1)[1] for w in b]}).encode())): w["abs"]=(x or {}).get("abstract") or ""; n+=bool(w["abs"])
        print(n,flush=True); time.sleep(1.5)
    json.dump(W,open("elsevier_supplement.json","w"))
else:
    A=json.load(open("abstracts.json")); S=json.load(open("elsevier_supplement.json")); g_=np.random.default_rng(20261229)
    def clean(L):
        s=set(); o=[]
        for w in L:
            k=(w["title"] or "").lower().strip()
            if w["type"]!="article" or len(w["abs"].split())<50 or k in s: continue
            s.add(k); o.append(w)
        return o
    D0=clean(A); tok=lambda w:set(re.findall(r"[a-z]{4,}",w["abs"].lower())); sel=[tok(w) for w in D0 if w["publication_year"]<=2017]
    M={r["word"] for r in csv.DictReader(open("excess_words.csv")) if r["type"]=="style"}; M={w for w in M if sum(w in t for t in sel)/len(sel)<.0025}; print("words",len(M))
    D1=clean(A+S); print("sample",len(D0),"->",len(D1))
    def rep(n,D):
        h=np.array([bool(tok(w)&M) for w in D],float); y=np.array([w["publication_year"] for w in D]); b=h[(y>=2018)&(y<=2022)]
        print(f"\n{n}: n={len(D)} baseline {100*b.mean():.1f}% (n={len(b)})")
        for lab,m in[(str(k),y==k) for k in range(2023,2027)]+[("2025-26",y>=2025)]:
            a=h[m]; q=[g_.choice(a,len(a)).mean()-g_.choice(b,len(b)).mean() for _ in range(2000)]; B=list(range(2018,2023)); l=""
            if lab!="2025-26":
                q2=[g_.choice(a,len(a)).mean()-np.polyval(np.polyfit(B,[g_.choice(h[y==c],(y==c).sum()).mean() for c in B],1),int(lab)) for _ in range(2000)]; l=f"| against trend {100*(a.mean()-np.polyval(np.polyfit(B,[h[y==c].mean() for c in B],1),int(lab))):.1f} [{100*np.percentile(q2,2.5):.1f}, {100*np.percentile(q2,97.5):.1f}]"
            print(f"  {lab}: {100*a.mean():.1f}% (n={len(a)}) gap {100*(a.mean()-b.mean()):.1f} [{100*np.percentile(q,2.5):.1f}, {100*np.percentile(q,97.5):.1f}] {l}")
    rep("all 11, original",D0); rep("all 11, extended",D1); E=[w for w in D1 if w["j"] in J]; rep("four Elsevier journals, original",[w for w in D0 if w["j"] in J]); rep("four Elsevier journals, extended",E)
    for j in J: rep(j,[w for w in E if w["j"]==j])
