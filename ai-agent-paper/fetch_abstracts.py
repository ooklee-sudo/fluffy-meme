import json,subprocess,time
J={"MISQ":"0276-7783","ISR":"1047-7047","JMIS":"0742-1222","JAIS":"1536-9323","EJIS":"0960-085X","ISJ":"1350-1917","JIT":"0268-3962","JSIS":"0963-8687","DSS":"0167-9236","I&M":"0378-7206","I&O":"1471-7727"}
out=[]
for j,i in J.items():
  for y in range(2012,2027):
    u=f"https://api.openalex.org/works?filter=primary_location.source.issn:{i},publication_year:{y},has_abstract:true&select=id,doi,title,type,publication_year,publication_date,abstract_inverted_index&per-page=200"
    for t in range(6):
      r=subprocess.run(["curl","-s","-m","60",u],capture_output=True,text=True).stdout
      try: d=json.loads(r); d["results"]; break
      except Exception: time.sleep(4*(t+1))
    else: raise SystemExit(f"fail {j}{y} "+r[:300])
    if d["meta"]["count"]>200: print("TRUNC",j,y,d["meta"]["count"])
    for w in d["results"]:
      a=w.pop("abstract_inverted_index") or {}
      w["abs"]=" ".join(k for _,k in sorted((x,k) for k,v in a.items() for x in v)); w["j"]=j; out.append(w)
  print(j,sum(x["j"]==j for x in out),flush=True)
json.dump(out,open("abstracts.json","w"))
