import sys,json,pandas as pd,numpy as np,statsmodels.formula.api as smf,warnings; warnings.filterwarnings('ignore')
sp=sys.argv[1]
src=open(sp+'/mech3.py').read().split("base='lgni+pen+z_lai+C(region)'")[0].replace("out=open(sp+'/out/mech3_results.txt','w')","out=open('/dev/null','w')")
exec(src)
out=open(sp+'/out/p3comp_results.txt','w')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
o=pd.read_csv(sp+'/ilo/occ.csv'); s=o[o.classif1.isin(['OCU_SKILL_L34','OCU_SKILL_TOTAL'])]
last=s.groupby('ref_area').time.max(); s=s[s.time==s.ref_area.map(last)].groupby(['ref_area','classif1']).obs_value.mean().unstack()
hs=(s.OCU_SKILL_L34/s.OCU_SKILL_TOTAL*100).rename('hiskill').rename_axis('iso').reset_index()
ex=pd.read_csv(sp+'/out/proj_inputs.csv')[['iso','expo']]
D=D.merge(hs,on='iso',how='left').merge(ex,on='iso',how='left').merge(wb2('SP.URB.TOTL.IN.ZS','urban'),on='iso',how='left').merge(wb2('NY.GDP.MKTP.CD','gdp'),on='iso',how='left')
for v in ['hiskill','expo','urban']: D['z_'+v]=D.groupby('wave')[v].transform(lambda x:(x-x.mean())/x.std())
base='lgni+pen+z_lai+C(region)'
SETS=[('baseline',''),('+ services employment','+z_services'),('+ high-skill occupations','+z_hiskill'),('+ AI exposure of jobs','+z_expo'),('+ urban share','+z_urban'),('+ all four','+z_services+z_hiskill+z_expo+z_urban'),('+ all four + log Claude use pc','+z_services+z_hiskill+z_expo+z_urban+lclaude')]
rows=[]
P('P3 ROBUSTNESS: tertiary students per capita (per SD) with workforce-composition controls; base = log GNI + Claude penetration + AI user share + region FE; HC1')
for y,ws in [('beh',['2026-04','2026-05']),('directive',['2025-11','2026-02','2026-04','2026-05'])]:
    for w in ws:
        cells=[]
        for lab,ex_ in SETS:
            need=[y,'lgni','pen','z_lai','z_students','z_services','z_hiskill','z_expo','z_urban']
            d=D[D.wave==w].dropna(subset=need)
            r=smf.ols(f'{y}~{base}+z_students{ex_}',d).fit(cov_type='HC1')
            cells.append(f'{r.params.z_students:+.2f} ({r.pvalues.z_students:.3f})')
            rows.append(dict(y=y,w=w,spec=lab,b=r.params.z_students,p=r.pvalues.z_students,N=len(d)))
        P(f'  {y:9s} {w} N={len(d)}: '+' | '.join(f'{l}: {c}' for (l,_),c in zip(SETS,cells)))
pd.DataFrame(rows).to_csv(sp+'/out/p3comp.csv',index=False)
P('\nCorrelations of tertiary students with composition controls (Apr 2026):')
d=D[D.wave=='2026-04']; P(d[['z_students','z_services','z_hiskill','z_expo','z_urban','lgni']].corr().round(2).to_string())
