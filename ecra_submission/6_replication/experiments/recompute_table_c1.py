"""Recompute R_C and R_A in Table C.1 directly from the per-seed files, without the aggregation script."""
import glob, json, os, collections, numpy as np
from scipy.stats import t
H=os.path.dirname(os.path.abspath(__file__)); c=collections.defaultdict(list)
for f in sorted(glob.glob(H+"/results/*/*_s?.json")):
    x=json.load(open(f)); L=lambda k: x[k]["nll"]; g=L("none")-L("retrain"); a=x["args"]
    c[(a["pair_name"].split(" [")[0],a["dataset"].split("/")[-1])].append((g,(L("none")-L("copy"))/g,(L("none")-L("act"))/g))
for k,v in c.items():
    v=np.array(v); v=v[v[:,0]>=.5*np.median(v[:,0])]; n=len(v); o=[]
    for j in (1,2):
        m=v[:,j].mean(); h=t.ppf(.975,n-1)*v[:,j].std(ddof=1)/n**.5; o.append(f"{m:.2f} [{m-h:.2f}, {m+h:.2f}]")
    print(f"{k[0]:20s} {k[1]:20s} {n} {o[0]:22s} {o[1]}")
print(len(c),"cells")
