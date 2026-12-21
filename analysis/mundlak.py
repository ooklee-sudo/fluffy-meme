import sys,pandas as pd,numpy as np,statsmodels.formula.api as smf,warnings; warnings.filterwarnings('ignore')
from scipy import stats
sp=sys.argv[1]; out=open(sp+'/out/mundlak_results.txt','w')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
# regional panel: Nov/Feb from subnat csv; Apr/May from June release (DOSE-matched) via regedu construction
src=open(sp+'/regedu.py').read().split('S=[]')[0].replace("out=open(sp+'/out/regedu_results.txt','w')","out=open('/dev/null','w')")
exec(src)
R=[]
for per,w in [('nov','2025-11'),('feb','2026-02')]:
    s=pd.read_csv(f'{sp}/out/subnat_{per}.csv'); s['wave']=w; R.append(s[['wave','code','iso3','augment','course','personal','lgrp','lupc']])
R.append(A[['wave','code','iso3','directive','augment','course','personal','lgrp','lupc']])
R=pd.concat(R).replace([np.inf,-np.inf],np.nan).dropna(subset=['lgrp','lupc'])
R=R[R.groupby(['wave','iso3']).code.transform('count')>=3].copy()
CP=pd.read_csv(sp+'/out/mech_panel.csv').rename(columns={'iso':'iso3'})
# ---------- stacked hybrid (Mundlak) model
# countries with >=3 regions enter as regions (weight 1/n_c); others enter as one country observation.
# between = national log GNI; within = regional log GRP minus country mean; controls: national log Claude use pc, regional log use pc deviation, world-region FE
def stack(y,w):
    c=CP[CP.wave==w].dropna(subset=[y,'lgni','lclaude'])
    r=R[(R.wave==w)].dropna(subset=[y]).merge(c[['iso3','lgni','lclaude','region']],on='iso3')
    r=r[r.groupby('iso3').code.transform('count')>=3].copy()
    r['dev']=r.lgrp-r.groupby('iso3').lgrp.transform('mean'); r['udev']=r.lupc-r.groupby('iso3').lupc.transform('mean')
    r['wt']=1/r.groupby('iso3').code.transform('count'); r['lvl']='region'
    cc=c[~c.iso3.isin(r.iso3)].copy(); cc['dev']=0.; cc['udev']=0.; cc['wt']=1.; cc['lvl']='country'
    d=pd.concat([r[['iso3',y,'lgni','lclaude','region','dev','udev','wt','lvl']],cc[['iso3',y,'lgni','lclaude','region','dev','udev','wt','lvl']]])
    return d
def fit(d,y,extra=''):
    return smf.wls(f'{y}~lgni+dev+lclaude+udev+C(region){extra}',d,weights=d.wt).fit(cov_type='cluster',cov_kwds={'groups':d.iso3})
rows=[]
P('M1. STACKED HYBRID (MUNDLAK) MODEL. y = b_B*logGNI + b_W*(log GRP - country mean) + controls; one model, SEs clustered by country.')
P('    Test of b_B = b_W uses the joint covariance (no independence assumption). TOST: H0 |b_W| >= 0.5*|b_B| (bound fixed at half the between estimate).')
for y,ws in [('augment',['2025-11','2026-02','2026-04','2026-05']),('course',['2025-11','2026-02','2026-04','2026-05']),('personal',['2025-11','2026-02','2026-04','2026-05']),('directive',['2026-04','2026-05'])]:
    for w in ws:
        d=stack(y,w); f=fit(d,y)
        bB,bW=f.params.lgni,f.params.dev; t=f.t_test('lgni - dev = 0'); pdiff=float(np.ravel(t.pvalue)[0]); diff=float(np.ravel(t.effect)[0])
        se=f.bse.dev; delta=0.5*abs(bB)
        p_tost=max(stats.norm.sf((bW+delta)/se), stats.norm.sf((delta-bW)/se))
        ci90=(bW-1.645*se,bW+1.645*se)
        nreg=(d.lvl=='region').sum(); nc=d.iso3.nunique(); ncr=d[d.lvl=='region'].iso3.nunique()
        rows.append(dict(y=y,w=w,bB=bB,pB=f.pvalues.lgni,bW=bW,seW=se,pW=f.pvalues.dev,diff=diff,p_diff=pdiff,p_tost50=p_tost,ci90_lo=ci90[0],ci90_hi=ci90[1],countries=nc,reg_countries=ncr,regions=nreg))
        P(f'  {y:9s} {w}: between {bB:+.2f} ({f.pvalues.lgni:.3f}) | within {bW:+.2f} (se {se:.2f}, p {f.pvalues.dev:.3f}; 90% CI {ci90[0]:+.2f},{ci90[1]:+.2f}) | diff {diff:+.2f} p={pdiff:.4f} | TOST(50%) p={p_tost:.3f} | {nc} countries, {nreg} regions in {ncr}')
T=pd.DataFrame(rows)
# ---------- pooled across waves (same classification blocks)
P('\nM2. POOLED ACROSS RELEASES (wave-specific intercepts and controls, common b_B, b_W; clustered by country)')
for y,blocks in [('augment',[['2025-11','2026-02'],['2026-04','2026-05'],['2025-11','2026-02','2026-04','2026-05']]),('course',[['2025-11','2026-02'],['2026-04','2026-05']]),('personal',[['2025-11','2026-02'],['2026-04','2026-05']]),('directive',[['2026-04','2026-05']])]:
    for ws in blocks:
        d=pd.concat([stack(y,w).assign(wave=w) for w in ws]); d['iso3w']=d.iso3
        f=smf.wls(f'{y}~lgni+dev+C(wave)*(lclaude+udev)+C(region)*C(wave)',d,weights=d.wt).fit(cov_type='cluster',cov_kwds={'groups':d.iso3})
        bB,bW,se=f.params.lgni,f.params.dev,f.bse.dev; t=f.t_test('lgni - dev = 0'); delta=0.5*abs(bB)
        p_tost=max(stats.norm.sf((bW+delta)/se), stats.norm.sf((delta-bW)/se))
        rows.append(dict(y=y,w='+'.join(ws),bB=bB,pB=f.pvalues.lgni,bW=bW,seW=se,pW=f.pvalues.dev,diff=float(np.ravel(t.effect)[0]),p_diff=float(np.ravel(t.pvalue)[0]),p_tost50=p_tost,ci90_lo=bW-1.645*se,ci90_hi=bW+1.645*se,countries=d.iso3.nunique(),regions=(d.lvl=='region').sum()))
        P(f'  {y:9s} {"+".join(ws):35s}: between {bB:+.2f} ({f.pvalues.lgni:.3f}) | within {bW:+.2f} (se {se:.2f}; 90% CI {bW-1.645*se:+.2f},{bW+1.645*se:+.2f}) | diff p={float(np.ravel(t.pvalue)[0]):.4f} | TOST(50%) p={p_tost:.3f}')
pd.DataFrame(rows).to_csv(sp+'/out/mundlak.csv',index=False)
# ---------- first level for contrast
P('\nM3. FIRST LEVEL in the same stacked design (log Claude use per capita on income; no use controls)')
for w in ['2025-11','2026-02']:
    c=CP[CP.wave==w].dropna(subset=['lgni','lclaude']); r=R[R.wave==w].merge(c[['iso3','region','lgni']],on='iso3')
    r['dev']=r.lgrp-r.groupby('iso3').lgrp.transform('mean'); r['wt']=1/r.groupby('iso3').code.transform('count'); r['y']=r.lupc-r.groupby('iso3').lupc.transform('mean')+r.iso3.map(c.set_index('iso3').lclaude)
    cc=c[~c.iso3.isin(r.iso3)].assign(dev=0.,wt=1.,y=lambda x:x.lclaude)
    d=pd.concat([r[['iso3','y','lgni','dev','wt','region']],cc[['iso3','y','lgni','dev','wt','region']]])
    f=smf.wls('y~lgni+dev+C(region)',d,weights=d.wt).fit(cov_type='cluster',cov_kwds={'groups':d.iso3}); t=f.t_test('lgni - dev = 0')
    P(f'  {w}: between {f.params.lgni:+.2f} ({f.pvalues.lgni:.3f}) | within {f.params.dev:+.2f} ({f.pvalues.dev:.3f}) | diff p={float(np.ravel(t.pvalue)[0]):.4f}')
