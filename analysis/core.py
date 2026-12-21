import sys,pandas as pd,numpy as np,statsmodels.formula.api as smf,warnings; warnings.filterwarnings('ignore')
from statsmodels.stats.multitest import multipletests
from scipy import stats
sp=sys.argv[1]; T=[]
# C1 within-task delegation: behaviour component of the directive-share income gradient
B=pd.read_csv(sp+'/out/mech_decomp.csv'); b=B[B.outcome=='directive']
for r in b.itertuples(): T.append(dict(family='P1 Same task, different use',test=f'Behavior component of delegation gradient, {r.classification}, {r.month}',est=r.behaviour,p=r.p_beh))
# C2 across vs within difference
D=pd.read_csv(sp+'/out/mech_panel.csv')
for f,w in [('nov','2025-11'),('feb','2026-02')]:
    s=pd.read_csv(f'{sp}/out/subnat_{f}.csv'); s=s[s.groupby('iso3').code.transform('count')>=3]; c=D[D.wave==w]
    for y,lab in [('augment','Augmentation'),('course','Coursework'),('personal','Personal use')]:
        a=smf.ols(f'{y}~lgni+lclaude+C(region)',c.dropna(subset=[y])).fit(cov_type='HC1'); z=s.dropna(subset=[y])
        r=smf.ols(f'{y}~lgrp+lupc+C(iso3)',z).fit(cov_type='cluster',cov_kwds={'groups':z.iso3})
        d=a.params.lgni-r.params.lgrp; se=np.sqrt(a.bse.lgni**2+r.bse.lgrp**2); p=2*stats.norm.sf(abs(d/se))
        T.append(dict(family='P2 National, not individual',test=f'{lab} gradient, across minus within countries, {w}',est=d,p=p,detail=f'across {a.params.lgni:+.2f}, within {r.params.lgrp:+.2f}'))
j=pd.read_csv(sp+'/dl/jun.csv'); o=j[(j.category_name=='overall')&(j.geo_level.isin(['country','subregion']))]
DEN=['collaboration_directive_pct','collaboration_feedback_loop_pct','collaboration_learning_pct','collaboration_task_iteration_pct','collaboration_validation_pct']
for m in ['2026-04-01','2026-05-01']:
    p_=o[o.date_start==m].pivot_table(index=['geo_level','geo_id'],columns='metric_id',values='value').reset_index()
    t=p_.use_case_work_pct+p_.use_case_coursework_pct+p_.use_case_personal_pct
    p_['directive']=p_.collaboration_directive_pct/p_[DEN].sum(1)*100; p_['course']=p_.use_case_coursework_pct/t*100; p_['lupc']=np.log(p_.usage_per_capita_index); p_['lsize']=np.log(p_.usage_pct)
    p_=p_.replace([np.inf,-np.inf],np.nan)
    cn=p_[p_.geo_level=='country'].rename(columns={'geo_id':'iso'}).dropna(subset=['directive','course','lupc']).merge(D[D.wave==m[:7]][['iso','lgni','region']],on='iso')
    a=smf.ols('directive~course+lupc+lgni+C(region)',cn).fit(cov_type='HC1')
    rg=p_[p_.geo_level=='subregion'].dropna(subset=['directive','course','lsize']).copy(); rg['iso2']=rg.geo_id.str.split('-').str[0]; rg=rg[rg.groupby('iso2').geo_id.transform('count')>=3]
    r=smf.ols('directive~course+lsize+C(iso2)',rg).fit(cov_type='cluster',cov_kwds={'groups':rg.iso2.astype('category').cat.codes})
    d=a.params.course-r.params.course; se=np.sqrt(a.bse.course**2+r.bse.course**2); p=2*stats.norm.sf(abs(d/se))
    T.append(dict(family='P2 National, not individual',test=f'Coursework share -> delegation, across minus within countries, {m[:7]}',est=d,p=p,detail=f'across {a.params.course:+.3f}, within {r.params.course:+.3f}'))
# C3 tertiary students
E=pd.read_csv(sp+'/out/mech3_edu.csv'); e=E[E.edu=='z_students']
for r in e[e.y=='beh'].itertuples(): T.append(dict(family='P3 Higher education',test=f'Tertiary students per capita -> within-task delegation, {r.w}',est=r.b,p=r.p))
for r in e[e.y=='directive'].itertuples(): T.append(dict(family='P3 Higher education',test=f'Tertiary students per capita -> delegation share, {r.w}',est=r.b,p=r.p))
T=pd.DataFrame(T); T['q_BH']=multipletests(T.p,method='fdr_bh')[1]; T['p_Holm']=multipletests(T.p,method='holm')[1]
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',90)
print(T[['family','test','est','p','q_BH','p_Holm']].to_string(float_format=lambda x:f'{x:.4f}')); print(T.get('detail').dropna().to_string())
T.to_csv(sp+'/out/core_tests.csv',index=False)
