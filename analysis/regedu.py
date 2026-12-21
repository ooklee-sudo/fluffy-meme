import sys,csv,collections,unicodedata,re,difflib,pandas as pd,numpy as np,pycountry,statsmodels.formula.api as smf,warnings; warnings.filterwarnings('ignore')
sp=sys.argv[1]; out=open(sp+'/out/regedu_results.txt','w')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
src=open(sp+'/subnat.py').read().split('out=[]')[0]; exec(src)   # defines norm, load, M (DOSE matched to ISO 3166-2)
# ---- OECD regional education
def oecd(f,filt):
    a=pd.read_csv(f'{sp}/reg/{f}.csv',usecols=['TERRITORIAL_LEVEL','REF_AREA','Reference area','AGE','SEX','EDUCATION_LEV','TIME_PERIOD','OBS_VALUE','COUNTRY'],low_memory=False).dropna(subset=['OBS_VALUE'])
    for k,v in filt.items(): a=a[a[k]==v]
    a=a[a.TIME_PERIOD>=2018].sort_values('TIME_PERIOD').groupby(['TERRITORIAL_LEVEL','REF_AREA']).last().reset_index()
    return a
T=oecd('DF_ATTAIN',{'AGE':'Y25T64','SEX':'_T','EDUCATION_LEV':'ISCED11_5T8'}).rename(columns={'OBS_VALUE':'tert'})
E=oecd('DF_ENROL',{'AGE':'Y20T29','SEX':'_T'}).rename(columns={'OBS_VALUE':'enrol'})
nat=T[T.TERRITORIAL_LEVEL=='CTRY'][['COUNTRY','tert']].rename(columns={'COUNTRY':'iso3','tert':'tert_nat'})
R=T[T.TERRITORIAL_LEVEL.isin(['TL2','TL3'])][['TERRITORIAL_LEVEL','REF_AREA','Reference area','COUNTRY','tert','TIME_PERIOD']].merge(E[['REF_AREA','enrol']],on='REF_AREA',how='left')
rows=[]
for iso3,g in R.groupby('COUNTRY'):
    try: c2=pycountry.countries.get(alpha_3=iso3).alpha_2
    except Exception: continue
    subs=list(pycountry.subdivisions.get(country_code=c2) or [])
    cand={}
    for s in subs:
        for alt in str(s.name).split('/'): cand.setdefault(norm(alt),s.code)
    best=None
    for lvl,gg in g.groupby('TERRITORIAL_LEVEL'):
        m=[]
        for r in gg.itertuples():
            nm=str(getattr(r,'_3')).split(',')[0]; k=norm(nm); code=cand.get(k)
            if not code and k:
                mm=difflib.get_close_matches(k,list(cand),n=1,cutoff=0.85); code=cand[mm[0]] if mm else None
            if code: m.append(dict(code=code,iso3=iso3,tert=r.tert,enrol=r.enrol,oecd_name=nm,level=lvl,year=r.TIME_PERIOD))
        if best is None or len(m)>len(best): best=m
    rows+=best or []
O=pd.DataFrame(rows).drop_duplicates('code')
P(f'OECD regional education matched to ISO 3166-2: {len(O)} regions in {O.iso3.nunique()} countries')
# ---- regional outcomes
V=collections.defaultdict(dict)
for r in csv.reader(open(sp+'/dl/jun.csv')):
    if len(r)<8 or r[4]!='overall' or r[3]!='subregion': continue
    V[(r[0],r[2])][r[6]]=float(r[7])
A=[]
for (m,g),v in V.items():
    den=sum(v.get('collaboration_'+k+'_pct',0) for k in ['directive','feedback_loop','learning','task_iteration','validation']); uc=sum(v.get('use_case_'+k+'_pct',0) for k in ['work','coursework','personal'])
    if den<=0 or uc<=0: continue
    A.append(dict(wave=m[:7],code=g,directive=v.get('collaboration_directive_pct',0)/den*100,augment=sum(v.get('collaboration_'+k+'_pct',0) for k in ['learning','task_iteration','validation'])/den*100,
                  course=v.get('use_case_coursework_pct',0)/uc*100,personal=v.get('use_case_personal_pct',0)/uc*100,upct=v.get('usage_pct')))
A=pd.DataFrame(A).merge(M[['code','iso3','grp','pop']],on='code'); A['lgrp']=np.log(A.grp); A['lupc']=np.log(A.upct/A['pop'])
S=[]
for per,w in [('nov','2025-11'),('feb','2026-02')]:
    s=pd.read_csv(f'{sp}/out/subnat_{per}.csv'); s['wave']=w; S.append(s[['wave','code','iso3','augment','course','personal','lgrp','lupc']])
S.append(A[['wave','code','iso3','directive','augment','course','personal','lgrp','lupc']])
S=pd.concat(S).merge(O[['code','tert','enrol']],on='code',how='inner').replace([np.inf,-np.inf],np.nan)
S=S.dropna(subset=['lgrp','lupc','tert'])
S=S[S.groupby(['wave','iso3']).code.transform('count')>=3].copy()
# within-country variation
for v in ['tert','enrol']:
    S['z_'+v]=(S[v]-S[v].mean())/S[v].std()
    dm=S[v]-S.groupby(['wave','iso3'])[v].transform('mean')
    P(f'  {v}: overall SD {S[v].std():.1f} points; within-country SD {dm.std():.1f} points (share of variance within countries {dm.var()/S[v].var()*100:.0f}%)')
P('  countries:',' '.join(sorted(S.iso3.unique())))
P('\nR1. WITHIN COUNTRIES, does regional education predict the mode of use? Country FE, SE clustered by country; education per SD of the pooled regional distribution')
res=[]
for y in ['directive','augment','course','personal','lupc']:
    for w in ['2025-11','2026-02','2026-04','2026-05']:
        d=S[S.wave==w].dropna(subset=[y])
        if y=='directive' and w<'2026-04': continue
        if len(d)<20: continue
        ctl='' if y=='lupc' else '+lupc'
        cl={'cov_type':'cluster','cov_kwds':{'groups':d.iso3}}
        r0=smf.ols(f'{y}~lgrp{ctl}+C(iso3)',d).fit(**cl); r1=smf.ols(f'{y}~lgrp{ctl}+z_tert+C(iso3)',d).fit(**cl)
        de=d.dropna(subset=['z_enrol']); r2=smf.ols(f'{y}~lgrp{ctl}+z_enrol+C(iso3)',de).fit(cov_type='cluster',cov_kwds={'groups':de.iso3})
        P(f'  {y:9s} {w} regions={len(d)} countries={d.iso3.nunique()}: lgrp {r0.params.lgrp:+.2f} ({r0.pvalues.lgrp:.3f}) | +tertiary attainment: tert {r1.params.z_tert:+.2f} ({r1.pvalues.z_tert:.3f}), lgrp {r1.params.lgrp:+.2f} ({r1.pvalues.lgrp:.3f}) | +enrolment 20-29 (N={len(de)}): {r2.params.z_enrol:+.2f} ({r2.pvalues.z_enrol:.3f})')
        res.append(dict(y=y,w=w,N=len(d),countries=d.iso3.nunique(),lgrp0=r0.params.lgrp,p_lgrp0=r0.pvalues.lgrp,tert=r1.params.z_tert,p_tert=r1.pvalues.z_tert,lgrp1=r1.params.lgrp,p_lgrp1=r1.pvalues.lgrp,enrol=r2.params.z_enrol,p_enrol=r2.pvalues.z_enrol,N_enrol=len(de)))
pd.DataFrame(res).to_csv(sp+'/out/regedu.csv',index=False)
# ---- across countries, same OECD countries, national tertiary attainment
P('\nR2. ACROSS the same countries: national tertiary attainment (OECD, per SD of the regional distribution) on country-level usage, controlling log Claude use per capita')
D=pd.read_csv(sp+'/out/mech_panel.csv').merge(nat,left_on='iso',right_on='iso3')
sd=S.tert.std()
for y in ['directive','augment','course','personal']:
    for w in ['2025-11','2026-02','2026-04','2026-05']:
        d=D[(D.wave==w)&(D.iso.isin(S.iso3.unique()))].dropna(subset=[y,'tert_nat','lclaude'])
        d['z']=(d.tert_nat-S.tert.mean())/sd
        r=smf.ols(f'{y}~z+lclaude',d).fit(cov_type='HC1')
        P(f'  {y:9s} {w} N={len(d)}: national tertiary attainment {r.params.z:+.2f} ({r.pvalues.z:.3f})')
out.close()
