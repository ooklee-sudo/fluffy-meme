import sys,json,pandas as pd,numpy as np,statsmodels.formula.api as smf,warnings; warnings.filterwarnings('ignore')
sp=sys.argv[1]; out=open(sp+'/out/mech3_results.txt','w')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
src=open(sp+'/mech2.py').read(); pre=src.split('# ---------- M1')[0].replace("out=open(sp+'/out/mech2_results.txt','w')","")
exec(pre.replace("P('Coverage","pass #"))
i23={r['iso2Code']:r['id'] for r in cj}
def wb2(ind,n): return pd.DataFrame([{'iso':r['countryiso3code'],n:r['value']} for r in json.load(open(f'{sp}/wbx/{ind}.json'))[1] if r['value'] is not None and r['countryiso3code']])
h=pd.read_csv(sp+'/ext/hdr.csv',encoding='latin1',usecols=['iso3','mys_2023','eys_2023']).rename(columns={'iso3':'iso','mys_2023':'mys','eys_2023':'eys'})
Ed=h.merge(wb2('SE.TER.CUAT.BA.ZS','ba'),on='iso',how='outer').merge(wb2('SE.TER.ENRR','ter'),on='iso',how='outer').merge(wb2('SE.SEC.CUAT.UP.ZS','upsec'),on='iso',how='outer')
D=D.merge(Ed,on='iso',how='left')
for v in ['mys','eys','ba','ter','upsec']: D['z_'+v]=D.groupby('wave')[v].transform(lambda s:(s-s.mean())/s.std())
D['z_eduidx']=D[['z_mys','z_ter','z_students']].mean(1,skipna=False)
D['z_eduidx']=D.groupby('wave').z_eduidx.transform(lambda s:(s-s.mean())/s.std())
EDU=[('z_mys','Mean years of schooling, adults (UNDP)'),('z_ba','Adults with bachelor\'s degree (%)'),('z_upsec','Adults with upper secondary (%)'),('z_ter','Tertiary enrollment ratio'),('z_students','Tertiary students per capita'),('z_eys','Expected years of schooling'),('z_hlo','Harmonized learning outcomes'),('z_hci','Human Capital Index'),('z_eduidx','Education index (MYS, tertiary ratio, students)')]
# within-task behaviour (reuse from mech2)
j=pd.read_csv(sp+'/dl/jun.csv'); DEN=['collaboration_directive_pct','collaboration_feedback_loop_pct','collaboration_learning_pct','collaboration_task_iteration_pct','collaboration_validation_pct']
BT=[]
for m in ['2026-04-01','2026-05-01']:
    q=j[(j.category_name=='request')&(j.hierarchy_level==2)&(j.date_start==m)]
    g=q[q.geo_level=='global'].pivot_table(index='node_name',columns='metric_id',values='value')
    c=q[q.geo_level=='country'].pivot_table(index=['geo_id','node_name'],columns='metric_id',values='value').reset_index()
    mg=g.collaboration_directive_pct/g[DEN].sum(1)*100
    cc=c.dropna(subset=DEN+['pct']).copy(); cc['m']=cc.collaboration_directive_pct/cc[DEN].sum(1)*100; cc['mg']=cc.node_name.map(mg)
    cov=cc.groupby('geo_id').pct.sum(); sub=cc[cc.node_name!='Education & Learning']
    w_=sub.pct/sub.groupby('geo_id').pct.transform('sum'); beh=(w_*(sub.m-sub.mg)).groupby(sub.geo_id).sum()
    BT.append(pd.DataFrame({'iso':beh.index,'beh':beh.values,'cov':cov.reindex(beh.index).values,'wave':m[:7]}))
BT=pd.concat(BT); BT=BT[BT['cov']>=70]; D=D.merge(BT[['iso','wave','beh']],on=['iso','wave'],how='left')
base='lgni+pen+z_lai+C(region)'
P('E1. EDUCATION AND THE MODE OF USE. Each row adds ONE education measure (per SD) to Y ~ log GNI + Claude penetration + z(AI user share) + region FE; HC1.')
P('    Cell: coefficient (p) [share of the income gradient it accounts for]. "Within-task" = delegation within the same request category, excluding Education & Learning.')
R=[]
OUT=[('directive','Directive share',['2025-11','2026-02','2026-04','2026-05']),('beh','Within-task delegation',['2026-04','2026-05']),('augment','Augmentation share',['2025-11','2026-02','2026-04','2026-05']),('course','Coursework share',['2025-11','2026-02','2026-04','2026-05']),('personal','Personal share',['2025-11','2026-02','2026-04','2026-05'])]
for y,yl,ws in OUT:
    P(f'\n  -- {yl}')
    for z,zl in EDU:
        cells=[]
        for w in ws:
            d=D[D.wave==w].dropna(subset=[y,'lgni','pen','z_lai',z])
            b0=smf.ols(f'{y}~{base}',d).fit(cov_type='HC1'); r=smf.ols(f'{y}~{base}+{z}',d).fit(cov_type='HC1'); r2=smf.ols(f'{y}~{base}+{z}+z_youth',d.dropna(subset=['z_youth'])).fit(cov_type='HC1')
            pi=smf.ols(f'{z}~{base}',d).fit().params.lgni; sh=r.params[z]*pi/b0.params.lgni if abs(b0.params.lgni)>1e-9 else np.nan
            cells.append(f'{w}: {r.params[z]:+.2f} ({r.pvalues[z]:.3f}) [{sh*100:+.0f}%]')
            R.append(dict(y=y,edu=z,w=w,N=len(d),b=r.params[z],p=r.pvalues[z],b_youthctrl=r2.params[z],p_youthctrl=r2.pvalues[z],youth=r2.params.z_youth,p_youth=r2.pvalues.z_youth,share=sh,lgni0=b0.params.lgni,p_lgni0=b0.pvalues.lgni,lgni1=r.params.lgni,p_lgni1=r.pvalues.lgni))
        P(f'    {zl:46s} N~{len(d):3d}  '+'  '.join(cells))
R=pd.DataFrame(R); R.to_csv(sp+'/out/mech3_edu.csv',index=False)
P('\nE2. Same, also controlling for youth share 0-14 (education coefficient (p); youth coefficient (p)) for directive and within-task delegation')
for y in ['directive','beh']:
    for z,zl in EDU:
        s=R[(R.y==y)&(R.edu==z)]
        P(f'  {y:9s} {zl:46s} '+'  '.join(f'{r.w}: edu {r.b_youthctrl:+.2f} ({r.p_youthctrl:.3f}), youth {r.youth:+.2f} ({r.p_youth:.3f})' for r in s.itertuples()))
# ---------- E3 education x income: is the income gradient in delegation an education gradient?
P('\nE3. Income vs education horse race for directive and within-task delegation (education index, MYS)')
for y,ws in [('directive',['2025-11','2026-02','2026-04','2026-05']),('beh',['2026-04','2026-05'])]:
    for z in ['z_eduidx','z_mys']:
        for w in ws:
            d=D[D.wave==w].dropna(subset=[y,'lgni','pen','z_lai',z,'z_youth'])
            r=smf.ols(f'{y}~{base}+{z}+z_youth',d).fit(cov_type='HC1'); r0=smf.ols(f'{y}~{base}',d).fit(cov_type='HC1')
            P(f'  {y:9s} {z:9s} {w} N={len(d)}: lgni alone {r0.params.lgni:+.2f} ({r0.pvalues.lgni:.3f}); with edu+youth: lgni {r.params.lgni:+.2f} ({r.pvalues.lgni:.3f}), edu {r.params[z]:+.2f} ({r.pvalues[z]:.3f}), youth {r.params.z_youth:+.2f} ({r.pvalues.z_youth:.3f}), R2 {r0.rsquared:.2f}->{r.rsquared:.2f}')
# ---------- E4 within-country coursework vs directive (fixed M6)
P('\nE4. WITHIN vs ACROSS: directive share on coursework share (student-centred user base)')
o=j[(j.category_name=='overall')&(j.geo_level.isin(['country','subregion']))]
for m in ['2026-04-01','2026-05-01']:
    p=o[o.date_start==m].pivot_table(index=['geo_level','geo_id'],columns='metric_id',values='value').reset_index()
    t=p.use_case_work_pct+p.use_case_coursework_pct+p.use_case_personal_pct
    p['directive']=p.collaboration_directive_pct/p[DEN].sum(1)*100; p['course']=p.use_case_coursework_pct/t*100; p['lupc']=np.log(p.usage_per_capita_index); p['lsize']=np.log(p.usage_pct)
    p=p.replace([np.inf,-np.inf],np.nan).dropna(subset=['directive','course'])
    cn=p[p.geo_level=='country'].rename(columns={'geo_id':'iso2'}); cn['iso']=cn.iso2; cn=cn.dropna(subset=['lupc']).merge(D[D.wave==m[:7]][['iso','lgni','region']],on='iso')
    rc=smf.ols('directive~course+lupc+lgni+C(region)',cn).fit(cov_type='HC1')
    rg=p[p.geo_level=='subregion'].copy(); rg['iso2']=rg.geo_id.str.split('-').str[0]; rg=rg[rg.groupby('iso2').geo_id.transform('count')>=3]
    rg=rg.dropna(subset=['lsize']); rr=smf.ols('directive~course+lsize+C(iso2)',rg).fit(cov_type='cluster',cov_kwds={'groups':rg.iso2.astype('category').cat.codes})
    P(f'  {m[:7]}: across {len(cn)} countries {rc.params.course:+.3f} (p={rc.pvalues.course:.3f}); within countries ({len(rg)} regions in {rg.iso2.nunique()} countries, country FE) {rr.params.course:+.3f} (p={rr.pvalues.course:.3f})')
out.close()
