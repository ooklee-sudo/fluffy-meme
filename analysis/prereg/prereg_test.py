"""Confirmatory test of Propositions 2a and 2b (OSF registration osf.io/sf2na).

Standalone script. Given one Anthropic Economic Index release file (long format with columns
date_start, geo_id, geo_level, category_name, metric_id, value), it
  1. computes country- and region-level outcomes and controls,
  2. matches regions (ISO 3166-2) to DOSE regional output and population,
  3. fits the registered stacked hybrid (between-within) model,
  4. tests H1-H4 and applies the registered decision rules.

Usage
  python prereg_test.py --release RELEASE.csv --dose dose.csv \
      --wb-countries countries.json --wb-gni gni.json --out OUTDIR

  --wb-countries : World Bank API country list   (api.worldbank.org/v2/country?format=json&per_page=400)
  --wb-gni       : World Bank API GNI per capita (api.worldbank.org/v2/country/all/indicator/NY.GNP.PCAP.CD?format=json&per_page=20000&date=2015:2030)
  --dose         : DOSE v2 csv (Wenz et al. 2023), columns country, region, GID_0, GID_1, year, pop, grp_pc_usd
  --restrict-countries FILE : VALIDATION ONLY. Restricts the country sample to the ISO3 codes in FILE
                              (one per line). Not used in the confirmatory test.

Requirements: python >= 3.10, pandas, numpy, statsmodels, scipy, pycountry.
"""
import argparse, json, re, difflib, unicodedata, sys
import numpy as np, pandas as pd, pycountry
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.multitest import multipletests

COLLAB = ['directive', 'feedback_loop', 'learning', 'task_iteration', 'validation']
USE = ['work', 'coursework', 'personal']
OUTCOMES = {'course': 'Coursework share', 'personal': 'Personal share', 'directive': 'Directive share'}


# ---------------------------------------------------------------- 1. release
def load_release(path):
    keep = {'collaboration_' + k + '_pct' for k in COLLAB} | {'use_case_' + k + '_pct' for k in USE} | {'usage_pct', 'usage_per_capita_index'}
    parts = []
    for ch in pd.read_csv(path, usecols=['date_start', 'geo_id', 'geo_level', 'category_name', 'metric_id', 'value'], chunksize=2_000_000):
        ch = ch[(ch.category_name == 'overall') & ch.geo_level.isin(['country', 'subregion']) & ch.metric_id.isin(keep)]
        parts.append(ch)
    d = pd.concat(parts)
    w = d.pivot_table(index=['date_start', 'geo_level', 'geo_id'], columns='metric_id', values='value', aggfunc='first').reset_index()
    for c in keep:
        if c not in w: w[c] = np.nan
    uc = w[['use_case_' + k + '_pct' for k in USE]].sum(axis=1, min_count=3)
    cd = w[['collaboration_' + k + '_pct' for k in COLLAB]].sum(axis=1, min_count=5)
    w['course'] = np.where(uc > 0, w.use_case_coursework_pct / uc * 100, np.nan)
    w['personal'] = np.where(uc > 0, w.use_case_personal_pct / uc * 100, np.nan)
    w['directive'] = np.where(cd > 0, w.collaboration_directive_pct / cd * 100, np.nan)
    w['month'] = w.date_start.astype(str).str[:7]
    return w


# ---------------------------------------------------------------- 2. DOSE matching (same procedure as in the paper)
def norm(s):
    s = unicodedata.normalize('NFKD', str(s)).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r"\b(state|province|region|prefecture|department|departamento|oblast|voivodeship|governorate|county|district|of|the|capital|autonomous|community|comunidad|land|federal|territory|metropolitan|city|wilayah|provincia|estado|do|de|del|la|el|d')\b", ' ', s)
    return re.sub(r'[^a-z]', '', s)


def match_dose(path):
    d = pd.read_csv(path, usecols=['country', 'region', 'GID_0', 'GID_1', 'year', 'pop', 'grp_pc_usd'])
    d = d.dropna(subset=['grp_pc_usd', 'pop']); d = d[d.year >= 2012]
    yr = d.groupby('GID_0').year.max(); d = d[d.year == d.GID_0.map(yr)]
    match = []
    for iso3, grp in d.groupby('GID_0'):
        try: c2 = pycountry.countries.get(alpha_3=iso3).alpha_2
        except Exception: continue
        subs = [s for s in pycountry.subdivisions.get(country_code=c2) or [] if s.parent_code is None] or list(pycountry.subdivisions.get(country_code=c2) or [])
        cand = {norm(s.name): s.code for s in subs}
        for s in subs:
            for alt in str(getattr(s, 'name', '')).split('/'): cand.setdefault(norm(alt), s.code)
        for r in grp.itertuples():
            k = norm(r.region); code = cand.get(k)
            if not code and k:
                m = difflib.get_close_matches(k, list(cand), n=1, cutoff=0.85); code = cand[m[0]] if m else None
            if code: match.append(dict(code=code, iso3=iso3, grp=r.grp_pc_usd, pop=r.pop))
    return pd.DataFrame(match).drop_duplicates('code')


# ---------------------------------------------------------------- 3. World Bank
def load_wb(countries_path, gni_path):
    cj = json.load(open(countries_path))[1]
    reg = pd.DataFrame([{'iso3': r['id'], 'wbregion': r['region']['value'].strip()} for r in cj if r['region']['value'] != 'Aggregates'])
    g = pd.DataFrame([{'iso3': r['countryiso3code'], 'year': int(r['date']), 'gni': r['value']} for r in json.load(open(gni_path))[1] if r['value'] is not None and r['countryiso3code']])
    g = g.sort_values('year').groupby('iso3').last().reset_index()[['iso3', 'gni']]
    return reg.merge(g, on='iso3')


# ---------------------------------------------------------------- 4. stacked sample for one outcome and month
def stack(W, M, WB, y, month, restrict=None):
    c = W[(W.month == month) & (W.geo_level == 'country')].rename(columns={'geo_id': 'iso3'}).merge(WB, on='iso3')
    c['lgni'] = np.log(c.gni); c['lclaude'] = np.log(c.usage_per_capita_index)
    c = c.replace([np.inf, -np.inf], np.nan).dropna(subset=[y, 'lgni', 'lclaude', 'wbregion'])
    if restrict is not None: c = c[c.iso3.isin(restrict)]
    r = W[(W.month == month) & (W.geo_level == 'subregion')].rename(columns={'geo_id': 'code'}).merge(M, on='code')
    r['lgrp'] = np.log(r.grp); r['lupc'] = np.log(r.usage_pct / r['pop'])
    r = r.replace([np.inf, -np.inf], np.nan).dropna(subset=['lgrp', 'lupc'])
    r = r[r.groupby('iso3').code.transform('count') >= 3]
    r = r.dropna(subset=[y]).merge(c[['iso3', 'lgni', 'lclaude', 'wbregion']], on='iso3')
    r = r[r.groupby('iso3').code.transform('count') >= 3].copy()
    r['dev'] = r.lgrp - r.groupby('iso3').lgrp.transform('mean')
    r['udev'] = r.lupc - r.groupby('iso3').lupc.transform('mean')
    r['wt'] = 1 / r.groupby('iso3').code.transform('count'); r['level'] = 'region'
    cc = c[~c.iso3.isin(r.iso3)].copy(); cc['dev'] = 0.; cc['udev'] = 0.; cc['wt'] = 1.; cc['level'] = 'country'
    cols = ['iso3', y, 'lgni', 'lclaude', 'wbregion', 'dev', 'udev', 'wt', 'level']
    d = pd.concat([r[cols], cc[cols]], ignore_index=True); d['month'] = month
    return d


def fit(d, y, pooled):
    f = (f'{y} ~ lgni + dev + C(month)*(lclaude + udev) + C(wbregion)*C(month)' if pooled
         else f'{y} ~ lgni + dev + lclaude + udev + C(wbregion)')
    m = smf.wls(f, d, weights=d.wt).fit(cov_type='cluster', cov_kwds={'groups': pd.factorize(d.iso3)[0]})
    t = m.t_test('lgni - dev = 0')
    bB, bW, seB, seW = m.params.lgni, m.params.dev, m.bse.lgni, m.bse.dev
    return dict(b_between=bB, se_between=seB, p_between=m.pvalues.lgni, b_within=bW, se_within=seW, p_within=m.pvalues.dev,
                diff=float(np.ravel(t.effect)[0]), se_diff=float(np.ravel(t.sd)[0]), p_diff=float(np.ravel(t.pvalue)[0]),
                countries=d.iso3.nunique(), countries_via_regions=d[d.level == 'region'].iso3.nunique(),
                regions=int((d.level == 'region').sum()), obs=len(d))


# ---------------------------------------------------------------- 5. hypotheses
def tests(res):
    c, p, dl = res['course'], res['personal'], res['directive']
    H1_p, H2_p = c['p_diff'], p['p_diff']
    z3 = dl['b_within'] / dl['se_within']; H3_p = stats.norm.cdf(z3)              # one-sided, H_a: b_W < 0
    H = {
        'H1': dict(estimate=c['diff'], p=H1_p, supported=bool(c['diff'] < 0 and H1_p < 0.05), rule='b_B - b_W < 0, two-sided p < 0.05 (coursework share)'),
        'H2': dict(estimate=p['diff'], p=H2_p, supported=bool(p['diff'] > 0 and H2_p < 0.05), rule='b_B - b_W > 0, two-sided p < 0.05 (personal share)'),
        'H3': dict(estimate=dl['b_within'], p=H3_p, ci90=[dl['b_within'] - 1.645 * dl['se_within'], dl['b_within'] + 1.645 * dl['se_within']],
                   supported=bool(H3_p < 0.05), rule='b_W < 0, one-sided p < 0.05 (directive share)'),
        'H4': dict(estimate=dl['b_between'], p=dl['p_between'], ci95=[dl['b_between'] - 1.96 * dl['se_between'], dl['b_between'] + 1.96 * dl['se_between']],
                   consistent=bool(not (dl['b_between'] < 0 and dl['p_between'] < 0.05)), rule='b_B not significantly negative, two-sided p >= 0.05 (secondary)'),
    }
    holm = multipletests([H1_p, H2_p, H3_p], method='holm')[1]
    for k, v in zip(['H1', 'H2', 'H3'], holm): H[k]['p_holm'] = v
    H['P2a_supported'] = H['H1']['supported'] and H['H2']['supported']
    H['P2b_supported'] = H['H3']['supported']
    return H


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--release', required=True); ap.add_argument('--dose', required=True)
    ap.add_argument('--wb-countries', required=True); ap.add_argument('--wb-gni', required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--restrict-countries')
    a = ap.parse_args()
    restrict = set(open(a.restrict_countries).read().split()) if a.restrict_countries else None
    W = load_release(a.release); M = match_dose(a.dose); WB = load_wb(a.wb_countries, a.wb_gni)
    months = sorted(W.month.unique())
    pooled = len(months) > 1
    lines = [f'Release file: {a.release}', f'Months in release: {", ".join(months)}', f'DOSE regions matched to ISO 3166-2: {len(M)}',
             f'Country sample restricted (validation only): {"yes" if restrict else "no"}', '']
    primary = {}
    for y in OUTCOMES:
        d = pd.concat([stack(W, M, WB, y, m, restrict) for m in months])
        primary[y] = fit(d, y, pooled)
    H = tests(primary)
    out = {'months': months, 'pooled': pooled, 'restricted_sample': bool(restrict), 'primary': primary, 'hypotheses': H, 'by_month': {}}
    lines.append(f'PRIMARY TEST ({"all months pooled" if pooled else "single month"})')
    for y, lab in OUTCOMES.items():
        r = primary[y]
        lines.append(f'  {lab:16s} between {r["b_between"]:+.2f} (p {r["p_between"]:.3f}) | within {r["b_within"]:+.2f} (se {r["se_within"]:.2f}, p {r["p_within"]:.3f}) | '
                     f'difference {r["diff"]:+.2f} (p {r["p_diff"]:.4f}) | {r["countries"]} countries, {r["regions"]} regions in {r["countries_via_regions"]}')
    lines.append('')
    for k in ['H1', 'H2', 'H3', 'H4']:
        h = H[k]; verdict = ('SUPPORTED' if h['supported'] else 'NOT SUPPORTED') if 'supported' in h else ('CONSISTENT' if h['consistent'] else 'NOT CONSISTENT')
        extra = f', Holm p {h["p_holm"]:.4f}' if 'p_holm' in h else ''
        lines.append(f'  {k}: estimate {h["estimate"]:+.3f}, p {h["p"]:.4f}{extra} -> {verdict}   [{h["rule"]}]')
    lines.append(f'  P2a (H1 and H2): {"SUPPORTED" if H["P2a_supported"] else "NOT SUPPORTED"}')
    lines.append(f'  P2b (H3):        {"SUPPORTED" if H["P2b_supported"] else "NOT SUPPORTED"}')
    if pooled:
        lines += ['', 'SECONDARY: month by month']
        for m in months:
            res = {y: fit(stack(W, M, WB, y, m, restrict), y, False) for y in OUTCOMES}
            out['by_month'][m] = {'estimates': res, 'hypotheses': tests(res)}
            for y, lab in OUTCOMES.items():
                r = res[y]
                lines.append(f'  {m} {lab:16s} between {r["b_between"]:+.2f} (p {r["p_between"]:.3f}) | within {r["b_within"]:+.2f} (se {r["se_within"]:.2f}) | difference {r["diff"]:+.2f} (p {r["p_diff"]:.4f})')
    import os; os.makedirs(a.out, exist_ok=True)
    json.dump(out, open(os.path.join(a.out, 'prereg_results.json'), 'w'), indent=2, default=float)
    open(os.path.join(a.out, 'prereg_results.txt'), 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
