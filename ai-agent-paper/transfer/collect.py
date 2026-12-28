"""Draws reference lists deposited in Crossref by four IS journals and the Crossref record of each cited work. Usage: collect.py refs JOURNAL | collect.py records PART OF"""
import json,urllib.request,urllib.parse,time,sys,random,os,glob
def g(u):
    for i in range(7):
        try: return json.load(urllib.request.urlopen(u,timeout=40))["message"]
        except Exception as e: err=e; time.sleep(2*(i+1))
    raise SystemExit(f"failed {err}")
J={"I&M":"0378-7206","DSS":"0167-9236","MISQ":"0276-7783","JSIS":"0963-8687"}
if sys.argv[1]=="refs":
    for j,i in J.items():
        if j!=sys.argv[2]: continue
        P=[]; n=0
        for off in range(0,120,30):
            m=g(f"https://api.crossref.org/works?filter=issn:{i},from-pub-date:2022,until-pub-date:2026,has-references:true,type:journal-article&rows=30&offset={off}&sort=published&order=desc&select=DOI,reference")["items"]
            for p in m:
                for r in p["reference"]:
                    if r.get("DOI") and r.get("volume") and r.get("first-page") and r.get("article-title") and r.get("author") and r.get("year"): P.append({"journal":j,"paper":p["DOI"],"ref":{k:r[k] for k in("DOI","volume","first-page","article-title","author","year","journal-title","doi-asserted-by") if k in r}})
            n+=len(m); time.sleep(.5)
        print(j,n,"papers",sum(x["journal"]==j for x in P),"usable references",flush=True)
    json.dump(P,open(f"cache/refs_{sys.argv[2]}.json","w"))
else:
    P=[x for j in J for x in json.load(open(f"cache/refs_{j}.json"))]; d=sorted({x["ref"]["DOI"].lower() for x in P}); random.Random(5).shuffle(d); d=d[:9000][int(sys.argv[2])::int(sys.argv[3])]; T={}
    for i in range(0,len(d),40):
        b=[x for x in d[i:i+40] if "," not in x]
        for x in g("https://api.crossref.org/works?rows=40&select=DOI,title,volume,page,article-number,issued,published-print,author,container-title&filter="+urllib.parse.quote(",".join("doi:"+x for x in b),safe=":,/"))["items"]: T[x["DOI"].lower()]=x
        time.sleep(.3)
        if i%200==0: print(i,len(T),flush=True); json.dump(T,open(f"cache/records{sys.argv[2]}.json","w"))
    json.dump(T,open(f"cache/records{sys.argv[2]}.json","w")); print("done",len(T))
