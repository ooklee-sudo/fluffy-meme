import sys,json,pandas as pd,numpy as np,statsmodels.formula.api as smf,pycountry,warnings; warnings.filterwarnings('ignore')
sp=sys.argv[1]; out=open(sp+'/out/lang_results.txt','w')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
cc=json.load(open(sp+'/ext/cc.json'))
lang={}
for l in open(sp+'/geonames.txt'):
    if l.startswith('#'): continue
    f=l.split('\t')
    if len(f)>15 and f[15]: lang[f[1]]=f[15].split(',')[0].split('-')[0].lower()
def a3(c):
    try: L=pycountry.languages.get(alpha_2=c); return L.alpha_3 if L else None
    except Exception: return None
MAP={'zho':'zho','msa':'msa','fas':'fas','ara':'ara'}
L=pd.DataFrame([{'iso':k,'lang2':v,'lang3':a3(v)} for k,v in lang.items()])
L['ccshare']=L.lang3.map(lambda x: cc.get(x, cc.get({'zho':'zho','msa':'msa'}.get(x,''),np.nan)) if x else np.nan)
L.loc[L.lang3=='msa','ccshare']=cc.get('msa',np.nan) if 'msa' in cc else cc.get('zsm',np.nan)
L['english']=(L.lang2=='en').astype(int)
L['lres']=np.log(L.ccshare)
D=pd.read_csv(sp+'/out/mech_panel.csv')
src=open(sp+'/mech2.py').read().split('# ---------- M1')[0].replace("out=open(sp+'/out/mech2_results.txt','w')","").replace("P('Coverage","pass #")
exec(src)
D=D.merge(L[['iso','lang2','ccshare','lres','english']],on='iso',how='left')
D['z_lres']=D.groupby('wave').lres.transform(lambda s:(s-s.mean())/s.std())
P('Language coverage (Nov wave):',int(D[D.wave=='2025-11'].lres.notna().sum()),'countries; examples:',L[L.iso.isin(['KOR','JPN','CHN','DEU','IND','NGA','PHL','BRA','VNM','IDN'])][['iso','lang2','ccshare']].to_dict('records'))
# ---- L1 adoption: Microsoft AI user share H2 2025 and Claude AUI (Aug 2025)
ms=pd.read_csv(sp+'/did_panel.csv'); gni=pd.DataFrame([{'iso':r['countryiso3code'],'gni':r['value']} for r in json.load(open(sp+'/gni.json'))[1] if r['value']])
net=pd.DataFrame([{'iso':r['countryiso3code'],'net':r['value']} for r in json.load(open(sp+'/net.json'))[1] if r['value']])
A=ms[~ms.imputed].drop(columns=[c for c in ['gni','lgni','net'] if c in ms.columns]).merge(gni,on='iso').merge(net,on='iso',how='left').merge(L,on='iso',how='left').merge(X[['iso','epi']],on='iso',how='left')
A['lgni']=np.log(A.gni); A['lai']=np.log(A.h2); A['lnet']=np.log(A.net)
for v in ['epi','lres']: A['z_'+v]=(A[v]-A[v].mean())/A[v].std()
P('\n'+'='*100); P('L1. ADOPTION: log Microsoft AI user share (H2 2025) on income, English proficiency and own-language web resources')
d=A.dropna(subset=['lai','lgni','lnet','z_lres'])
r=smf.ols('lai~lgni+lnet+z_lres+C(region)',d).fit(cov_type='HC1'); P(f'  N={len(d)}: own-language resources/SD {r.params.z_lres:+.3f} (p={r.pvalues.z_lres:.3f}); lgni {r.params.lgni:+.3f}')
d=A.dropna(subset=['lai','lgni','lnet','z_lres','z_epi'])
r=smf.ols('lai~lgni+lnet+z_epi*z_lres+C(region)',d).fit(cov_type='HC1')
P(f'  N={len(d)}: EPI/SD {r.params.z_epi:+.3f} (p={r.pvalues.z_epi:.3f}); own-language/SD {r.params.z_lres:+.3f} (p={r.pvalues.z_lres:.3f}); EPI x own-language {r.params["z_epi:z_lres"]:+.3f} (p={r.pvalues["z_epi:z_lres"]:.3f})')
dn=d[d.english==0]; r=smf.ols('lai~lgni+lnet+z_epi*z_lres+C(region)',dn).fit(cov_type='HC1')
P(f'  non-English-main-language countries N={len(dn)}: EPI {r.params.z_epi:+.3f} (p={r.pvalues.z_epi:.3f}); own-language {r.params.z_lres:+.3f} (p={r.pvalues.z_lres:.3f}); interaction {r.params["z_epi:z_lres"]:+.3f} (p={r.pvalues["z_epi:z_lres"]:.3f})')
# residual profile
r0=smf.ols('lai~lgni',A.dropna(subset=['lai','lgni'])).fit(); A['res_ms']=A.lai-r0.predict(A)
# ---- L2 mode of use
P('\n'+'='*100); P('L2. MODE OF USE: Y ~ log GNI + Claude penetration + z(AI user share) + region FE + EPI x own-language resources (per SD)')
base='lgni+pen+z_lai+C(region)'
for y in ['directive','augment','course','personal']:
    for w in ['2025-11','2026-02','2026-04','2026-05']:
        d=D[D.wave==w].dropna(subset=[y,'lgni','pen','z_lai','z_epi','z_lres'])
        r=smf.ols(f'{y}~{base}+z_epi*z_lres',d).fit(cov_type='HC1')
        P(f'  {y:9s} {w} N={len(d)}: EPI {r.params.z_epi:+.2f} ({r.pvalues.z_epi:.3f}); own-language {r.params.z_lres:+.2f} ({r.pvalues.z_lres:.3f}); EPI x own-language {r.params["z_epi:z_lres"]:+.2f} ({r.pvalues["z_epi:z_lres"]:.3f})')
# ---- L3 case profiles
P('\n'+'='*100); P('L3. EAST ASIAN CASES: actual vs. income-predicted values (residual from OLS on log GNI across all countries)')
rows=[]
for y,lab in [('directive','Directive %'),('augment','Augmentation %'),('course','Coursework %'),('personal','Personal %'),('lclaude','log Claude use pc')]:
    for w in ['2025-11','2026-05']:
        d=D[D.wave==w].dropna(subset=[y,'lgni']); r=smf.ols(f'{y}~lgni',d).fit()
        hi=d[d.gni>=14005][y].mean()
        for c in ['KOR','JPN','ISR','DEU','FRA','USA']:
            x=d[d.iso==c]
            if len(x): rows.append(dict(measure=lab,wave=w,iso=c,actual=x[y].iloc[0],predicted=r.predict(x).iloc[0],hi_mean=hi))
R=pd.DataFrame(rows); R['resid']=R.actual-R.predicted; R.to_csv(sp+'/out/lang_cases.csv',index=False)
for (m,w),g in R.groupby(['measure','wave'],sort=False):
    P(f'  {m:18s} {w}: high-income mean {g.hi_mean.iloc[0]:.1f}; '+'; '.join(f'{r.iso} {r.actual:.1f} (resid {r.resid:+.1f})' for r in g.itertuples()))
P('  Microsoft AI user share H2 2025 (residual in log points from income-only fit): '+'; '.join(f'{c} {A[A.iso==c].h2.iloc[0]:.1f}% ({A[A.iso==c].res_ms.iloc[0]*100:+.0f})' for c in ['KOR','JPN','CHN','ISR','USA','DEU','FRA','IND','VNM'] if c in set(A.iso)))
P('  EF EPI scores: '+', '.join(f'{c} {X[X.iso==c].epi.iloc[0]:.0f}' for c in ['KOR','JPN','CHN','DEU','FRA','ISR','VNM','IND'] if c in set(X.iso) and X[X.iso==c].epi.notna().any()))
P('  Common Crawl share of main language (%): '+', '.join(f'{c} {L[L.iso==c].ccshare.iloc[0]:.2f}' for c in ['KOR','JPN','CHN','DEU','FRA','ISR','VNM','IND']))
out.close()
