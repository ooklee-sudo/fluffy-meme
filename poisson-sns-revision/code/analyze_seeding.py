"""Summaries of the seeding experiments: paired concentrated-minus-distributed differences, Wilcoxon tests,
BCa bootstrap intervals (Holm-adjusted across the sensitivity configurations), descriptive statistics for
Fig. 3 (R3.5), a power statement (R2.4) and the S_max x kappa grid (R1.5).

writes results/seeding_summary.json
"""
import json, os, glob
from collections import defaultdict
import numpy as np
from scipy.stats import wilcoxon, bootstrap, norm as N

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, 'results', 'seeding')
METRICS = ('adopters', 'adoption_rate', 'exposed', 't10', 't50', 'eta')


def load():
    rows = []
    for f in glob.glob(os.path.join(RES, '*.jsonl')):
        rows += [json.loads(l) for l in open(f)]
    return rows


def describe(x):
    x = np.asarray([v for v in x if v == v], float)
    if len(x) == 0:
        return None
    q1, med, q3 = np.percentile(x, [25, 50, 75])
    return dict(mean=float(x.mean()), sd=float(x.std(ddof=1)) if len(x) > 1 else 0.0, median=float(med),
                q1=float(q1), q3=float(q3), min=float(x.min()), max=float(x.max()), n=len(x))


def paired(a, b, conf=.95):
    a, b = np.asarray(a, float), np.asarray(b, float)
    ok = ~(np.isnan(a) | np.isnan(b)); d = a[ok] - b[ok]
    if len(d) < 3:
        return None
    out = dict(mean=float(d.mean()), median=float(np.median(d)), sd=float(d.std(ddof=1)), n=len(d),
               share_positive=float((d > 0).mean()))
    out['p_wilcoxon'] = float(wilcoxon(d).pvalue) if np.any(d != 0) else 1.0
    if d.std() > 0:
        bs = bootstrap((d,), np.mean, confidence_level=conf, method='BCa', n_resamples=5000, random_state=0)
        out['ci'] = [float(bs.confidence_interval.low), float(bs.confidence_interval.high)]
    else:
        out['ci'] = [float(d.mean())] * 2
    out['d_z'] = float(d.mean() / d.std(ddof=1)) if d.std() > 0 else float('nan')
    return out


def compare(rows, conf=.95):
    by = defaultdict(dict)
    for r in rows:
        by[r['rule']][r['seed']] = r
    seeds = sorted(set(by.get('conc', {})) & set(by.get('dist', {})))
    out = dict(n_pairs=len(seeds))
    for rule, rr in by.items():
        out[rule] = {m: describe([rr[s][m] for s in sorted(rr)]) for m in METRICS + ('n_seeds', 'seed_links', 'seed_audience', 'seed_adopters', 'events')}
        out[rule]['truncated'] = int(sum(rr[s]['truncated'] for s in rr))
    if seeds:
        out['diff'] = {m: paired([by['conc'][s][m] for s in seeds], [by['dist'][s][m] for s in seeds], conf) for m in METRICS}
        c = np.array([by['conc'][s]['adopters'] for s in seeds]); dmean = np.mean([by['dist'][s]['adopters'] for s in seeds])
        out['conc_below_dist_mean'] = float((c < dmean).mean())
        if 'dist_unique' in by:
            su = sorted(set(seeds) & set(by['dist_unique']))
            out['diff_vs_unique'] = {m: paired([by['conc'][s][m] for s in su], [by['dist_unique'][s][m] for s in su], conf) for m in METRICS}
    return out


def holm(ps):
    order = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for k, i in enumerate(order):
        run = max(run, min(1, (m - k) * ps[i])); adj[i] = run
    return adj


def main():
    rows = load()
    groups = defaultdict(list)
    for r in rows:
        groups[(r['exp'], r['label'])].append(r)
    out = defaultdict(dict)
    for (exp, label), rr in sorted(groups.items()):
        if exp == 'grid':
            continue
        out[exp][label] = compare(rr)
    # base case (IPP, Study 2) is the reference row of the sensitivity table
    if ('study2', 'IPP') in groups:
        out['sensitivity']['Base case'] = out['study2']['IPP']
    # Holm adjustment over the sensitivity family (adopters and t50 separately), with simultaneous-level CIs
    sens = [k for k in out['sensitivity'] if out['sensitivity'][k].get('diff')]
    for m in ('adopters', 't50'):
        ps = np.array([out['sensitivity'][k]['diff'][m]['p_wilcoxon'] for k in sens])
        for k, pa in zip(sens, holm(ps)):
            out['sensitivity'][k]['diff'][m]['p_holm'] = float(pa)
        conf = 1 - .05 / len(sens)        # Bonferroni-level interval, conservative companion to Holm
        for k in sens:
            rr = groups[('study2', 'IPP')] if k == 'Base case' else groups[('sensitivity', k)]
            by = defaultdict(dict)
            for r in rr:
                by[r['rule']][r['seed']] = r
            seeds = sorted(set(by['conc']) & set(by['dist']))
            pr = paired([by['conc'][s][m] for s in seeds], [by['dist'][s][m] for s in seeds], conf)
            out['sensitivity'][k]['diff'][m]['ci_simultaneous'] = pr['ci']
            lo, hi = pr['ci']
            out['sensitivity'][k]['diff'][m]['verdict'] = 'supported' if (lo > 0 or hi < 0) else 'directional' if pr['mean'] != 0 else 'none'
    # power (R2.4): minimal detectable mean paired difference at 80 % power, alpha = .05, two-sided
    if out['study2'].get('IPP', {}).get('diff'):
        sd = out['study2']['IPP']['diff']['adopters']['sd']
        out['power'] = {f'n={n}': float((N.ppf(.975) + N.ppf(.8)) * sd / np.sqrt(n)) for n in (15, 40)}
        out['power']['sd_paired_adopters'] = sd
    # S_max x kappa grid (R1.5)
    grid = {}
    for (exp, label), rr in groups.items():
        if exp != 'grid':
            continue
        by = defaultdict(dict)
        for r in rr:
            by[r['rule']][r['seed']] = r
        seeds = sorted(set(by['conc']) & set(by['dist']))
        d = np.array([by['conc'][s]['adopters'] - by['dist'][s]['adopters'] for s in seeds], float)
        dt = np.array([by['conc'][s]['t50'] - by['dist'][s]['t50'] for s in seeds], float)
        ev = [r['events'] for r in rr]
        grid[label] = dict(events_mean=float(np.mean(ev)), truncated=int(sum(r['truncated'] for r in rr)), n=len(rr),
                           conc_adopters=float(np.mean([by['conc'][s]['adopters'] for s in seeds])),
                           dist_adopters=float(np.mean([by['dist'][s]['adopters'] for s in seeds])),
                           diff_adopters=float(d.mean()), diff_adopters_share_pos=float((d > 0).mean()),
                           diff_t50=float(np.nanmean(dt)), diff_t50_share_pos=float(np.nanmean(dt > 0)))
    out['grid'] = grid
    json.dump(out, open(os.path.join(HERE, 'results', 'seeding_summary.json'), 'w'), indent=1)
    return out


def fmt(out):
    for exp in ('study2', 'oracle', 'oracle_llm', 'sensitivity', 'extensions'):
        print('=====', exp)
        for label, o in out.get(exp, {}).items():
            if not o.get('diff'):
                continue
            c, d, df = o['conc'], o['dist'], o['diff']
            print('%-40s conc %6.1f (sd %5.1f) dist %6.1f (sd %5.1f) | dAdopt %+7.1f [%6.1f,%6.1f] p=%.3g %s | t50 %.2f vs %.2f d %+.2f [%.2f,%.2f] | eta %.3f/%.3f | seeds %.0f trunc %d/%d' % (
                label, c['adopters']['mean'], c['adopters']['sd'], d['adopters']['mean'], d['adopters']['sd'],
                df['adopters']['mean'], *df['adopters']['ci'], df['adopters']['p_wilcoxon'], df['adopters'].get('verdict', ''),
                c['t50']['mean'], d['t50']['mean'], df['t50']['mean'], *df['t50']['ci'],
                c['eta']['mean'] if c['eta'] else np.nan, d['eta']['mean'] if d['eta'] else np.nan, d['n_seeds']['mean'],
                c['truncated'], d['truncated']))
            if 'rand3' in o:
                print('      rand3 adopters %.1f exposed %.1f' % (o['rand3']['adopters']['mean'], o['rand3']['exposed']['mean']))
            if 'diff_vs_unique' in o:
                u = o['diff_vs_unique']
                print('      vs unique-audience dist (%.0f seeds, %.1f adopters): dAdopt %+.1f [%.1f,%.1f], dRate %+.4f, dt50 %+.2f' % (
                    o['dist_unique']['n_seeds']['mean'], o['dist_unique']['adopters']['mean'], u['adopters']['mean'], *u['adopters']['ci'],
                    u['adoption_rate']['mean'], u['t50']['mean']))
    print('power', out.get('power'))
    for k, g in sorted(out.get('grid', {}).items()):
        print(k, {a: round(b, 3) if isinstance(b, float) else b for a, b in g.items()})


if __name__ == '__main__':
    fmt(main())
