"""Compares deposited references with the record of the cited work and sorts the differences by form."""
import json,glob,re,unicodedata,random
from collections import Counter,defaultdict
A=lambda s:re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFKD",str(s).replace("ø","o").replace("ł","l").replace("ß","ss").replace("Ø","O").replace("Ł","L").replace("æ","ae").replace("ı","i").replace("đ","d")).encode("ascii","ignore").decode().lower())
W=lambda s:set(re.findall(r"[a-z0-9]+",unicodedata.normalize("NFKD",re.sub(r"<[^>]+>|&\w+;"," ",str(s))).encode("ascii","ignore").decode().lower()))
def roman(s):
    s=s.upper(); v=dict(I=1,V=5,X=10,L=50,C=100,D=500,M=1000)
    if not s or set(s)-set(v): return None
    t=0
    for a,b in zip(s,s[1:]+" "): t+=-v[a] if b!=" " and v[a]<v[b] else v[a]
    return str(t)
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def typo(a,b): return a!=b and (ed(a,b)==1 or (len(a)==len(b) and sorted(a)==sorted(b) and sum(x!=y for x,y in zip(a,b))==2))
def fam(a): return A(a)
def truth(t):
    if not t.get("volume") or not (t.get("page") or t.get("article-number")) or not (t.get("title") or [""])[0] or not (t.get("author") or [{}])[0].get("family"): return None
    ys={(t.get(k) or {}).get("date-parts",[[None]])[0][0] for k in("published-print","issued")}-{None}
    if not ys: return None
    return {"title":re.sub(r"\s+"," ",re.sub(r"<[^>]+>","",t["title"][0])).strip(),"first_author":t["author"][0]["family"],"years":sorted(ys),"volume":t["volume"],"first_page":re.split(r"[-–]",t.get("page") or t["article-number"])[0].strip(),"article_number":t.get("article-number"),"authors":[a.get("family","") for a in t["author"]],"given":t["author"][0].get("given","")}
def forms(r,t):
    o=[]; ti=W(r["article-title"]); tt=W(t["title"]); sim=len(ti&tt)/max(1,min(len(ti),len(tt)))
    au,ta=fam(re.sub(r",.*","",r["author"])),fam(t["first_author"]); same=au in("jr","sr","ii","iii") or bool(au) and (au in ta or ta in au or au in fam(t["given"]) or bool(W(r["author"])&W(t["first_author"]+" "+t["given"])))
    if not same and ed(au,ta)>2: o.append( "author_coauthor_first" if any(fam(x) and (fam(x) in au or au in fam(x)) for x in t["authors"][1:]) else "author_other")
    y=int((re.findall(r"\d{4}",r["year"]) or [0])[0])
    if y and all(abs(y-z)>2 for z in t["years"]): o.append("year")
    v,tv=A(re.split(r"[(:,]",r["volume"])[0]),A(re.split(r"[(:,]",t["volume"])[0])
    if v.lstrip("0")!=tv.lstrip("0") and roman(r["volume"])!=tv and v!=(roman(t["volume"]) or "-") and re.sub(r"\D","",v)!=(re.sub(r"\D","",tv) or "-"):
        o.append("volume_typo" if typo(v,tv) else "volume_year_or_number" if len(v)==4 or len(tv)==4 else "volume_other")
    p,tp=A(re.split(r"[-–]",r["first-page"])[0]),A(t["first_page"]); an=A(t["article_number"] or "")
    if p.lstrip("0e")!=tp.lstrip("0e") and p!=an and re.sub(r"\D","",p)!=re.sub(r"\D","",tp):
        o.append("page_one_for_article_number" if p=="1" and len(tp)>=4 else "page_typo" if typo(p,tp) else "page_one" if p=="1" else "article_number_or_id" if len(tp)>=6 or len(p)>=6 else "page_other")
    if sim<.5: return ["other_work"] if o else ["title_changed"]
    return o
def load():
    P=[x for f in sorted(glob.glob("cache/refs_*.json")) for x in json.load(open(f))]; T={}
    for f in glob.glob("cache/records*.json"): T.update(json.load(open(f)))
    out=[]; seen=set()
    for x in P:
        d=x["ref"]["DOI"].lower(); t=truth(T[d]) if d in T else None
        if not t or (x["paper"],d) in seen: continue
        f=forms(x["ref"],t); seen.add((x["paper"],d))
        if f==["title_changed"]: continue
        out.append({**x,"record":t,"forms":f})
    return out
if __name__=="__main__":
    X=load(); I=[x for x in X if x["forms"]]; print("comparable",len(X),"papers",len({x["paper"] for x in X}),"irregular",len(I),Counter(x["journal"] for x in I)); print(Counter(x["ref"].get("doi-asserted-by") for x in I)); C=Counter("+".join(x["forms"]) for x in I); print(C)
    g=random.Random(3)
    for k in C:
        L=[x for x in I if "+".join(x["forms"])==k]; print("##",k,len(L))
        for x in g.sample(L,min(5,len(L))): r,t=x["ref"],x["record"]; print("  ",r["author"],r["year"],r["volume"],r["first-page"],r["article-title"][:45],"||",t["first_author"],t["years"],t["volume"],t["first_page"],t["article_number"],t["title"][:45])
