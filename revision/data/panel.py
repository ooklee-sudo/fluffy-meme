"""Build a host x model-family x month panel of per-token list prices from LiteLLM snapshots."""
import json,re,sys,glob,os,collections,statistics as st
D=sys.argv[1]; OUT=sys.argv[2]
pats={'Llama 3.1 70B':r'llama[-_ ]?3[._-]1[-_ ]?70b','Llama 3.3 70B':r'llama[-_ ]?3[._-]3[-_ ]?70b',
      'Llama 3.1 8B':r'llama[-_ ]?3[._-]1[-_ ]?8b','Llama 3.1 405B':r'llama[-_ ]?3[._-]1[-_ ]?405b',
      'DeepSeek V3':r'deepseek[-_ ]?v3(?![._-]?[12])','DeepSeek R1':r'deepseek[-_ ]?r1(?!-distill)'}
EXCL={'vercel_ai_gateway','openrouter'}
rows=[]
for f in sorted(glob.glob(D+'/*.json')):
    m=os.path.basename(f)[:7]
    try: d=json.load(open(f))
    except Exception: continue
    best={}
    for k,v in d.items():
        if not isinstance(v,dict): continue
        kl=k.lower()
        if any(x in kl for x in ('distill','vision','embed')): continue
        prov=v.get('litellm_provider'); i=v.get('input_cost_per_token'); o=v.get('output_cost_per_token')
        if not prov or prov in EXCL or not isinstance(i,(int,float)) or not isinstance(o,(int,float)) or i<=0 or o<=0: continue
        for fam,p in pats.items():
            if re.search(p,kl):
                blend=(3*i+o)/4*1e6
                key=(fam,prov)
                if key not in best or blend<best[key][0]: best[key]=(blend,i*1e6,o*1e6)
    for (fam,prov),(b,i,o) in best.items(): rows.append(dict(month=m,family=fam,host=prov,blended=b,input=i,output=o))
json.dump(rows,open(OUT,'w'))
P=collections.defaultdict(dict)
for r in rows: P[(r['family'],r['host'])][r['month']]=r['blended']
months=sorted({r['month'] for r in rows})
def q(v,p):
    v=sorted(v); k=(len(v)-1)*p; f=int(k); c=min(f+1,len(v)-1); return v[f]+(v[c]-v[f])*(k-f)
print("family | first month | hosts | median | IQR | max/min || last month | hosts | median | IQR | max/min | host-months with change (%)")
tot_ch=tot=0
for fam in pats:
    ms=[m for m in months if any(m in P[k] for k in P if k[0]==fam)]
    if not ms: continue
    def snap(m):
        v=[P[k][m] for k in P if k[0]==fam and m in P[k]]
        return len(v),st.median(v),q(v,.25),q(v,.75),max(v)/min(v)
    ch=n=0
    for k in P:
        if k[0]!=fam: continue
        for a,b in zip(months,months[1:]):
            if a in P[k] and b in P[k]:
                n+=1; ch+= abs(P[k][b]-P[k][a])>1e-9*max(1,P[k][a])
    tot_ch+=ch; tot+=n
    a=snap(ms[0]); z=snap(ms[-1])
    print(f"{fam} | {ms[0]} | {a[0]} | {a[1]:.3f} | {a[2]:.3f}-{a[3]:.3f} | {a[4]:.1f} || {ms[-1]} | {z[0]} | {z[1]:.3f} | {z[2]:.3f}-{z[3]:.3f} | {z[4]:.1f} | {100*ch/max(n,1):.1f} ({n})")
print(f"ALL families: host-months with a recorded price change {100*tot_ch/tot:.1f}% of {tot}")
hosts=collections.Counter(); 
for k,v in P.items(): hosts[k[1]]+=0
print("distinct hosts:",len({k[1] for k in P}))
