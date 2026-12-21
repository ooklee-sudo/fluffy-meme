import sys,pandas as pd,numpy as np,statsmodels.formula.api as smf,warnings; warnings.filterwarnings('ignore')
sp=sys.argv[1]
src=open(sp+'/mundlak.py').read().split('CP=pd.read_csv')[0]; exec(src)
out=open(sp+'/out/dirwithin_results.txt','w')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
CP=pd.read_csv(sp+'/out/mech_panel.csv').rename(columns={'iso':'iso3'})
P('Within-country regression of the regional DIRECTIVE share on log GRP (country FE, clustered by country), April/May 2026')
for w in ['2026-04','2026-05']:
    r=R[(R.wave==w)].dropna(subset=['directive']).copy()
    up=A[A.wave==w].set_index('code').upct; r['upct']=r.code.map(up)
    def go(d,f,lab):
        d=d[d.groupby('iso3').code.transform('count')>=3]
        m=smf.ols(f,d).fit(cov_type='cluster',cov_kwds={'groups':d.iso3})
        P(f'  {w} {lab:55s}: lgrp {m.params.lgrp:+.2f} (se {m.bse.lgrp:.2f}, p {m.pvalues.lgrp:.3f})  N={len(d)} regions, {d.iso3.nunique()} countries')
    go(r,'directive~lgrp+lupc+C(iso3)','baseline (unweighted, + log use pc)')
    go(r,'directive~lgrp+C(iso3)','no use control')
    go(r[r.upct>=r.upct.quantile(.25)],'directive~lgrp+lupc+C(iso3)','drop smallest quarter of regions by usage')
    go(r[r.upct>=r.upct.quantile(.5)],'directive~lgrp+lupc+C(iso3)','drop smallest half of regions by usage')
    go(r[r.iso3!='USA'],'directive~lgrp+lupc+C(iso3)','excluding United States')
    go(r[r.iso3.isin(CP[CP.wave==w].query('lgni<9.542').iso3)],'directive~lgrp+lupc+C(iso3)','developing countries only (GNI < $13,935)')
    go(r[r.iso3.isin(CP[CP.wave==w].query('lgni>=9.542').iso3)],'directive~lgrp+lupc+C(iso3)','high-income countries only')
    r2=r.merge(R[(R.wave==w)][['code']],on='code')
    go(r,'directive~lgrp+lupc+course+C(iso3)','+ regional coursework share')
    for y in ['augment','course','personal']:
        go(R[(R.wave==w)].dropna(subset=[y]),f'{y}~lgrp+lupc+C(iso3)',f'[{y}] baseline')
