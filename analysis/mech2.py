import sys,json,re,csv,pandas as pd,numpy as np,statsmodels.formula.api as smf,warnings; warnings.filterwarnings('ignore')
sp=sys.argv[1]; out=open(sp+'/out/mech2_results.txt','w')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
cj=json.load(open(sp+'/countries.json'))[1]
def sl(x): return re.sub(r'[^a-z]+','-',x.lower()).strip('-')
nm={sl(r['name']):r['id'] for r in cj if r['region']['value']!='Aggregates'}
nm.update({'slovakia':'SVK','czech-republic':'CZE','russia':'RUS','turkey':'TUR','egypt':'EGY','democratic-republic-of-congo':'COD','ivory-coast':'CIV','somalia':'SOM','hong-kong':'HKG','south-korea':'KOR','vietnam':'VNM','laos':'LAO','kyrgyzstan':'KGZ','venezuela':'VEN','iran':'IRN','palestine':'PSE','syria':'SYR','yemen':'YEM',
 'bosnia':'BIH','czech-rep':'CZE','dominican-rep':'DOM','great-britain':'GBR','korea-south':'KOR','kyrgyz-rep':'KGZ','macedonia-rep':'MKD','slovak-rep':'SVK','u-s-a':'USA','taiwan':'TWN','puerto-rico':'PRI'})
def wb(ind,n): return pd.DataFrame([{'iso':r['countryiso3code'],n:r['value']} for r in json.load(open(f'{sp}/wbx/{ind}.json'))[1] if r['value'] is not None and r['countryiso3code']])
E=wb('SE.TER.ENRL','tenrl').merge(wb('SP.POP.TOTL','pop'),on='iso')
E['students']=E.tenrl/E['pop']*100
y15=wb('SP.POP.1519.FE.5Y','a').merge(wb('SP.POP.1519.MA.5Y','b'),on='iso').merge(wb('SP.POP.2024.FE.5Y','c'),on='iso').merge(wb('SP.POP.2024.MA.5Y','d'),on='iso')
y15['youth1524']=(y15.a+y15.b+y15.c+y15.d)/2
epi=pd.DataFrame([{'iso':nm.get(k),'epi':v} for k,v in json.load(open(sp+'/ext/epi.json')).items() if nm.get(k)])
hof=[r for r in csv.DictReader(open(sp+'/ext/hof.csv'),delimiter=';')]
H=pd.DataFrame([{'iso':nm.get(sl(r['country'])),**{k:(float(r[k]) if r[k] not in ('#NULL!','') else np.nan) for k in ['pdi','idv','uai','ivr']}} for r in hof if nm.get(sl(r['country']))]).drop_duplicates('iso')
ai=json.load(open(sp+'/ext/aipi.json'))['values']['AI_PI']; AI=pd.DataFrame([{'iso':k,'aipi':v.get('2023')} for k,v in ai.items()])
X=E[['iso','students']].merge(y15[['iso','youth1524']],on='iso',how='outer').merge(epi,on='iso',how='outer').merge(H,on='iso',how='outer').merge(AI,on='iso',how='outer')
for ind,n in [('HD.HCI.HLOS','hlo'),('GOV_WGI_GE.EST','gov'),('GOV_WGI_RQ.EST','regq')]: X=X.merge(wb(ind,n),on='iso',how='left')
D=pd.read_csv(sp+'/out/mech_panel.csv').merge(X,on='iso',how='left')
for v in ['students','youth1524','youth','epi','hlo','aipi','gov','regq','pdi','idv','uai','ivr','hci','services','course']:
    D['z_'+v]=D.groupby('wave')[v].transform(lambda s:(s-s.mean())/s.std())
P('Coverage (countries, Nov 2025 wave):',{v:int(D[D.wave=='2025-11'][v].notna().sum()) for v in ['students','youth1524','epi','hlo','aipi','gov','pdi']})
Y={'directive':'Directive share','course':'Coursework share','personal':'Personal share'}
W=['2025-11','2026-02','2026-04','2026-05']
base='lgni+pen+z_lai+C(region)'
def gel(d,y,blocks):
    b0=smf.ols(f'{y}~{base}',d).fit(cov_type='HC1'); allz=[z for b in blocks.values() for z in b]
    f=smf.ols(f'{y}~{base}+'+'+'.join(allz),d).fit(cov_type='HC1')
    sh={k:sum(f.params[z]*smf.ols(f'{z}~{base}',d).fit().params['lgni'] for z in b)/b0.params['lgni'] for k,b in blocks.items()}
    return b0,f,sh
# ---------- M1 early-adopter demographics
P('\n'+'='*100); P('M1. EARLY-ADOPTER DEMOGRAPHICS. Y ~ log GNI + Claude penetration + z(AI user share) + region FE + demographics (per SD); HC1')
P(f'{"outcome":18s}{"wave":9s}{"N":>4s} {"youth 0-14":>15s} {"youth 15-24":>15s} {"students":>15s} | lgni before -> after, share explained by demography')
M1=[]
for y in Y:
    for w in W:
        d=D[D.wave==w].dropna(subset=[y,'lgni','pen','z_lai','z_youth','z_youth1524','z_students'])
        b0,f,sh=gel(d,y,{'demo':['z_youth','z_youth1524','z_students']})
        g=lambda k:f'{f.params[k]:+.2f} ({f.pvalues[k]:.3f})'
        P(f'{Y[y]:18s}{w:9s}{len(d):4d} {g("z_youth"):>15s} {g("z_youth1524"):>15s} {g("z_students"):>15s} | {b0.params.lgni:+.2f} ({b0.pvalues.lgni:.3f}) -> {f.params.lgni:+.2f} ({f.pvalues.lgni:.3f}), {sh["demo"]*100:.0f}%')
        M1.append(dict(y=y,w=w,N=len(d),b0=b0.params.lgni,p0=b0.pvalues.lgni,b1=f.params.lgni,p1=f.pvalues.lgni,share=sh['demo'],**{k:f.params[k] for k in ['z_youth','z_youth1524','z_students']},**{'p_'+k:f.pvalues[k] for k in ['z_youth','z_youth1524','z_students']}))
pd.DataFrame(M1).to_csv(sp+'/out/mech2_m1.csv',index=False)
# ---------- M2 within-task behaviour (excluding Education & Learning) on demographics
P('\n'+'='*100); P('M2. WITHIN-TASK DELEGATION GAP (behaviour term, request categories) regressed on demographics; all categories and excluding Education & Learning')
j=pd.read_csv(sp+'/dl/jun.csv'); gl=dict(zip(D.iso,D.lgni))
DEN=['collaboration_directive_pct','collaboration_feedback_loop_pct','collaboration_learning_pct','collaboration_task_iteration_pct','collaboration_validation_pct']
BT=[]
for m in ['2026-04-01','2026-05-01']:
    q=j[(j.category_name=='request')&(j.hierarchy_level==2)&(j.date_start==m)]
    g=q[q.geo_level=='global'].pivot_table(index='node_name',columns='metric_id',values='value')
    c=q[q.geo_level=='country'].pivot_table(index=['geo_id','node_name'],columns='metric_id',values='value').reset_index()
    mg=g.collaboration_directive_pct/g[DEN].sum(1)*100
    cc=c.dropna(subset=DEN+['pct']).copy(); cc['m']=cc.collaboration_directive_pct/cc[DEN].sum(1)*100; cc['mg']=cc.node_name.map(mg)
    cov=cc.groupby('geo_id').pct.sum()
    for lab,sub in [('all',cc),('noedu',cc[cc.node_name!='Education & Learning'])]:
        w_=sub.pct/sub.groupby('geo_id').pct.transform('sum'); beh=(w_*(sub.m-sub.mg)).groupby(sub.geo_id).sum()
        BT.append(pd.DataFrame({'iso':beh.index,'beh':beh.values,'cov':cov.reindex(beh.index).values,'set':lab,'wave':m[:7]}))
BT=pd.concat(BT); BT=BT[BT['cov']>=70].merge(D,on=['iso','wave'])
for (lab,w),d in BT.groupby(['set','wave']):
    d=d.dropna(subset=['beh','lgni','pen','z_youth','z_youth1524','z_students'])
    r0=smf.ols(f'beh~{base}',d).fit(cov_type='HC1'); r=smf.ols(f'beh~{base}+z_youth+z_youth1524+z_students',d).fit(cov_type='HC1')
    rc=smf.ols(f'beh~{base}+z_course',d).fit(cov_type='HC1')
    P(f'  {lab:6s} {w} N={len(d)}: lgni {r0.params.lgni:+.2f} ({r0.pvalues.lgni:.3f}) -> {r.params.lgni:+.2f} ({r.pvalues.lgni:.3f}); youth0-14 {r.params.z_youth:+.2f} ({r.pvalues.z_youth:.3f}) youth15-24 {r.params.z_youth1524:+.2f} ({r.pvalues.z_youth1524:.3f}) students {r.params.z_students:+.2f} ({r.pvalues.z_students:.3f}) | coursework share {rc.params.z_course:+.2f} ({rc.pvalues.z_course:.3f}), lgni then {rc.params.lgni:+.2f} ({rc.pvalues.lgni:.3f})')
# ---------- M3 imprinting: early coursework profile predicts later delegation
P('\n'+'='*100); P('M3. IMPRINTING: does the Nov 2025 coursework share (student-centred early user base) predict delegation in 2026, holding current coursework share fixed?')
nov=D[D.wave=='2025-11'][['iso','course','directive']].rename(columns={'course':'course_nov','directive':'dir_nov'})
for w in ['2026-04','2026-05']:
    d=D[D.wave==w].merge(nov,on='iso').dropna(subset=['directive','course','course_nov','lgni','pen','z_lai'])
    for v in ['course','course_nov']: d['s_'+v]=(d[v]-d[v].mean())/d[v].std()
    r=smf.ols(f'directive~{base}+s_course+s_course_nov',d).fit(cov_type='HC1')
    r2=smf.ols(f'directive~{base}+s_course+s_course_nov+dir_nov',d).fit(cov_type='HC1')
    b=d.merge(BT[(BT.set=='noedu')&(BT.wave==w)][['iso','beh']],on='iso'); r3=smf.ols(f'beh~{base}+s_course+s_course_nov',b).fit(cov_type='HC1')
    P(f'  {w} N={len(d)}: current coursework/SD {r.params.s_course:+.2f} ({r.pvalues.s_course:.3f}); Nov-2025 coursework/SD {r.params.s_course_nov:+.2f} ({r.pvalues.s_course_nov:.3f}); lgni {r.params.lgni:+.2f} ({r.pvalues.lgni:.3f})')
    P(f'        + Nov-2025 directive share: Nov coursework {r2.params.s_course_nov:+.2f} ({r2.pvalues.s_course_nov:.3f}) | within-task (non-education) delegation N={len(b)}: Nov coursework {r3.params.s_course_nov:+.2f} ({r3.pvalues.s_course_nov:.3f}), current {r3.params.s_course:+.2f} ({r3.pvalues.s_course:.3f})')
# ---------- M4 interactions
P('\n'+'='*100); P('M4. MODERATION: does the youth (0-14) effect on delegation, and the income gradient, depend on English proficiency, digital readiness, learning outcomes or student share?')
M4=[]
for w in W:
    for mo,lab in [('z_epi','English proficiency (EF EPI)'),('z_aipi','Digital/AI readiness (IMF AIPI)'),('z_hlo','Learning outcomes (HLO)'),('z_students','Tertiary students')]:
        d=D[D.wave==w].dropna(subset=['directive','lgni','pen','z_lai','z_youth',mo])
        r=smf.ols(f'directive~{base}+z_youth*{mo}',d).fit(cov_type='HC1'); r2=smf.ols(f'directive~pen+z_lai+C(region)+z_youth+lgni*{mo}',d).fit(cov_type='HC1')
        it=f'z_youth:{mo}'; i2=f'lgni:{mo}'
        P(f'  {w} {lab:32s} N={len(d):3d}: youth {r.params.z_youth:+.2f} ({r.pvalues.z_youth:.3f}); moderator {r.params[mo]:+.2f} ({r.pvalues[mo]:.3f}); youth x mod {r.params[it]:+.2f} ({r.pvalues[it]:.3f}) | lgni x mod {r2.params[i2]:+.2f} ({r2.pvalues[i2]:.3f})')
        M4.append(dict(w=w,mod=mo,N=len(d),youth=r.params.z_youth,p_youth=r.pvalues.z_youth,mod_b=r.params[mo],p_mod=r.pvalues[mo],inter=r.params[it],p_inter=r.pvalues[it],lgni_inter=r2.params[i2],p_lgni_inter=r2.pvalues[i2]))
pd.DataFrame(M4).to_csv(sp+'/out/mech2_m4.csv',index=False)
# ---------- M5 horse race by block
P('\n'+'='*100); P('M5. GELBACH BY BLOCK: share of the income gradient explained by demography, skills & language, digital readiness, institutions, culture')
BL1={'Demography':['z_youth','z_youth1524','z_students'],'Skills & language':['z_hlo','z_epi'],'Digital readiness':['z_aipi'],'Institutions':['z_gov']}
BL2={**BL1,'Culture (Hofstede)':['z_pdi','z_idv','z_uai']}
M5=[]
for tag,BL in [('A',BL1),('B',BL2)]:
    for y in Y:
        for w in W:
            zz=[z for b in BL.values() for z in b]; d=D[D.wave==w].dropna(subset=[y,'lgni','pen','z_lai']+zz)
            if len(d)<30: continue
            b0,f,sh=gel(d,y,BL)
            sig=', '.join(f'{z[2:]} {f.params[z]:+.2f}{"*" if f.pvalues[z]<0.05 else ""}' for z in zz)
            P(f'  [{tag}] {Y[y]:16s} {w} N={len(d):3d}: lgni {b0.params.lgni:+.2f} ({b0.pvalues.lgni:.3f}) -> {f.params.lgni:+.2f} ({f.pvalues.lgni:.3f}); shares '+', '.join(f'{k} {v*100:+.0f}%' for k,v in sh.items())+f' | {sig}')
            M5.append(dict(tag=tag,y=y,w=w,N=len(d),b0=b0.params.lgni,b1=f.params.lgni,p1=f.pvalues.lgni,**sh,**{z:f.params[z] for z in zz},**{'p_'+z:f.pvalues[z] for z in zz}))
pd.DataFrame(M5).to_csv(sp+'/out/mech2_m5.csv',index=False)
# ---------- M6 within-country: student-heavy regions
P('\n'+'='*100); P('M6. WITHIN vs ACROSS: do places with a more student-centred user base (higher coursework share) delegate more? Across countries vs. across regions of a country (Apr/May 2026)')
o=j[(j.category_name=='overall')&(j.geo_level.isin(['country','subregion']))]
for m in ['2026-04-01','2026-05-01']:
    p=o[o.date_start==m].pivot_table(index=['geo_level','geo_id'],columns='metric_id',values='value').reset_index()
    t=p.use_case_work_pct+p.use_case_coursework_pct+p.use_case_personal_pct
    p['directive']=p.collaboration_directive_pct/p[DEN].sum(1)*100; p['course']=p.use_case_coursework_pct/t*100; p['lupc']=np.log(p.usage_per_capita_index)
    p=p.replace([np.inf,-np.inf],np.nan).dropna(subset=['directive','course','lupc'])
    cn=p[p.geo_level=='country'].rename(columns={'geo_id':'iso'}).merge(D[D.wave==m[:7]][['iso','lgni','region']],on='iso')
    rc=smf.ols('directive~course+lupc+lgni+C(region)',cn).fit(cov_type='HC1')
    rg=p[p.geo_level=='subregion'].copy(); rg['iso2']=rg.geo_id.str[:2]; rg=rg[rg.groupby('iso2').geo_id.transform('count')>=3]
    rr=smf.ols('directive~course+lupc+C(iso2)',rg).fit(cov_type='cluster',cov_kwds={'groups':rg.iso2})
    P(f'  {m[:7]}: across {len(cn)} countries, directive on coursework share {rc.params.course:+.3f} (p={rc.pvalues.course:.3f}); within countries ({len(rg)} regions, {rg.iso2.nunique()} countries, country FE) {rr.params.course:+.3f} (p={rr.pvalues.course:.3f})')
out.close()
