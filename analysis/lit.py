import sys,json,pandas as pd,numpy as np,statsmodels.formula.api as smf,warnings; warnings.filterwarnings('ignore')
sp=sys.argv[1]; out=open(sp+'/out/lit_results.txt','w')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
src=open(sp+'/lang.py').read().split('# ---- L1')[0].replace("out=open(sp+'/out/lang_results.txt','w')","").replace("P('Language coverage","pass #")
exec(src)
def wb2(ind,n): return pd.DataFrame([{'iso':r['countryiso3code'],n:r['value'],'yr_'+n:r['date']} for r in json.load(open(f'{sp}/wbx/{ind}.json'))[1] if r['value'] is not None and r['countryiso3code']])
lit=wb2('SE.ADT.LITR.ZS','lit'); h=pd.read_csv(sp+'/ext/hdr.csv',encoding='latin1',usecols=['iso3','mys_2023']).rename(columns={'iso3':'iso','mys_2023':'mys'})
ms=pd.read_csv(sp+'/did_panel.csv'); net=pd.DataFrame([{'iso':r['countryiso3code'],'net':r['value']} for r in json.load(open(sp+'/net.json'))[1] if r['value']])
A=ms[~ms.imputed].merge(net,on='iso',how='left').merge(X[['iso','epi','students']],on='iso',how='left').merge(lit,on='iso',how='left').merge(h,on='iso',how='left')
# literacy: World Bank reports adult literacy mostly for developing countries; high-income countries without a value are set to 99%
A['lit_f']=A.lit.where(A.lit.notna(), np.where(A.inc=='High income',99.0,np.nan)) if 'inc' in A else A.lit
A['lgni']=np.log(A.gni); A['lai']=np.log(A.h2); A['lnet']=np.log(A.net)
for v in ['epi','lit_f','mys','students']: A['z_'+v]=(A[v]-A[v].mean())/A[v].std()
P('LIT1. ADOPTION (log Microsoft AI user share, H2 2025): literacy and schooling vs English proficiency, all entered together; region FE; HC1')
P('  income groups in data:',A.inc.value_counts().to_dict(),'| literacy observed for',int(A.lit.notna().sum()),'countries')
for f,lab in [('lgni+lnet+z_lit_f+z_mys+z_epi+C(region)','literacy + schooling + English, with income & internet'),('lnet+z_lit_f+z_mys+z_epi+C(region)','same, without income'),('lgni+lnet+z_lit_f+z_mys+C(region)','literacy + schooling, with income (larger N)')]:
    d=A.dropna(subset=['lai']+[t for t in ['lgni','lnet','z_lit_f','z_mys','z_epi'] if t in f]); r=smf.ols('lai~'+f,d).fit(cov_type='HC1')
    P(f'  {lab:55s} N={len(d)}: '+', '.join(f'{k} {r.params[k]:+.3f} (p={r.pvalues[k]:.3f})' for k in ['lgni','z_lit_f','z_mys','z_epi'] if k in r.params)+f'; R2 {r.rsquared:.2f}')
d=A[A.inc!='High income'].dropna(subset=['lai','lgni','lnet','lit','mys','epi']).copy()
for v in ['lit','mys','epi']: d['s_'+v]=(d[v]-d[v].mean())/d[v].std()
r=smf.ols('lai~lgni+lnet+s_lit+s_mys+s_epi+C(region)',d).fit(cov_type='HC1')
P(f'  developing countries only, observed literacy N={len(d)}: '+', '.join(f'{k} {r.params[k]:+.3f} (p={r.pvalues[k]:.3f})' for k in ['lgni','s_lit','s_mys','s_epi']))
# standardized coefficients of univariate fits for comparison
for v in ['z_lit_f','z_mys','z_epi','z_students']:
    d=A.dropna(subset=['lai',v]); r=smf.ols(f'lai~{v}',d).fit(); P(f'  bivariate {v:10s} N={len(d)}: {r.params[v]:+.3f}, R2 {r.rsquared:.2f}')
# ---- mode of use
D2=D.merge(lit[['iso','lit']],on='iso',how='left').merge(h,on='iso',how='left')
D2['lit_f']=D2.lit.where(D2.lit.notna(), np.where(D2.gni>=14005,99.0,np.nan))
for v in ['lit_f','mys']: D2['z_'+v]=D2.groupby('wave')[v].transform(lambda s:(s-s.mean())/s.std())
P('\nLIT2. MODE OF USE: literacy, schooling, tertiary students and English entered together; Y ~ log GNI + penetration + z(AI user share) + region FE')
base='lgni+pen+z_lai+C(region)'
for y in ['directive','augment','course','personal']:
    for w in ['2025-11','2026-02','2026-04','2026-05']:
        d=D2[D2.wave==w].dropna(subset=[y,'lgni','pen','z_lai','z_lit_f','z_mys','z_epi','z_students'])
        r=smf.ols(f'{y}~{base}+z_lit_f+z_mys+z_students+z_epi',d).fit(cov_type='HC1')
        P(f'  {y:9s} {w} N={len(d)}: '+', '.join(f'{k[2:]} {r.params[k]:+.2f} ({r.pvalues[k]:.3f})' for k in ['z_lit_f','z_mys','z_students','z_epi']))
out.close()
