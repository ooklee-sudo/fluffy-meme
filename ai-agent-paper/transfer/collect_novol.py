"""Follow-up material: deposited references of the same journals that give a first page but no volume. collect_novol.py JOURNAL"""
import sys,json,time,urllib.request,urllib.parse
a=sys.argv
J={"I&M":"0378-7206","DSS":"0167-9236","MISQ":"0276-7783","JSIS":"0963-8687"}; j=a[1]
def g(u):
    for i in range(8):
        try: return json.load(urllib.request.urlopen(u,timeout=40))["message"]["items"]
        except Exception as e: err=e; time.sleep(2*(i+1))
    raise SystemExit(f"failed {err}")
P=[]
for off in range(0,240,30):
    for p in g(f"https://api.crossref.org/works?filter=issn:{J[j]},from-pub-date:2022,until-pub-date:2026,has-references:true,type:journal-article&rows=30&offset={off}&sort=published&order=desc&select=DOI,reference"):
        P+=[{"journal":j,"paper":p["DOI"],"ref":{k:r[k] for k in("DOI","first-page","article-title","author","year","journal-title","doi-asserted-by") if k in r}} for r in p["reference"] if all(r.get(k) for k in("DOI","first-page","article-title","author","year","journal-title")) and not r.get("volume")]
d=sorted({x["ref"]["DOI"].lower() for x in P if "," not in x["ref"]["DOI"]}); T={}; print(j,"references without volume",len(P),"works",len(d),flush=True)
for i in range(0,len(d),40):
    for x in g("https://api.crossref.org/works?rows=40&select=DOI,title,volume,page,article-number,issued,published-print,author,container-title&filter="+urllib.parse.quote(",".join("doi:"+x for x in d[i:i+40]),safe=":,/")): T[x["DOI"].lower()]=x
    time.sleep(.3)
json.dump([P,T],open(f"cache/novol_{j}.json","w")); print(j,"done",len(T))
