"""Tables (markdown, results/RESULTS.md) and figures (results/figures/*.png) for the revised manuscript."""
import json, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, 'results')
FIG = os.path.join(RES, 'figures')
C = dict(blue='#257de0', orange='#f47230', aqua='#00b894', yellow='#f2a600', ink='#1a1a1a', grid='#e6e6e6', muted='#6b6b6b')
plt.rcParams.update({'font.family': 'serif', 'font.size': 8, 'axes.edgecolor': C['muted'], 'axes.linewidth': .6,
                     'xtick.color': C['muted'], 'ytick.color': C['muted'], 'axes.labelcolor': C['ink'],
                     'legend.frameon': False, 'axes.spines.top': False, 'axes.spines.right': False})
L = []


def md(*rows):
    L.extend(rows)


def table(head, rows):
    md('| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head))
    for r in rows:
        md('| ' + ' | '.join(str(x) for x in r) + ' |')
    md('')


def f(x, d=2):
    return '–' if x is None or (isinstance(x, float) and np.isnan(x)) else f'{x:.{d}f}'


def sgn(x, d=1):
    return '–' if x is None or (isinstance(x, float) and np.isnan(x)) else f'{x:+.{d}f}'.replace('-', '−')


def ci(c, d=1):
    return '[' + ', '.join(f'{v:.{d}f}'.replace('-', '−') for v in c) + ']'


def p(x):
    return '< .001' if x < .001 else f'{x:.3f}'.lstrip('0')


def timing_tables(T):
    for net in ('N = 2,000, m = 3', 'N = 800, m = 5'):
        if net not in T:
            continue
        md(f'### Study 1 — scheduler comparison against the assumed references ({net}; 72 h; 5 replications)', '')
        rows = []
        for name, o in T[net].items():
            rows.append([name, f"{o['posting_events'] / 1000:.1f} k", f(o['r_ref']), f(o['tv_ref']), f(o['ks_ref']), f(o['median_delay']),
                         f(100 * o['within5'], 1), f(o['vmr_hourly'], 1), f(o['vmr_detrended'], 1)])
        rows.append(['Reference (assumed)', '–', '–', '–', '–', f(T['reference']['delay_median']), f(100 * T['reference']['delay_within5'], 1), '–', '–'])
        table(['Scheduler', 'Posting events / run', 'Pearson r', 'TV', 'KS D', 'Median delay (h)', '≤ 5 min (%)', 'VMR hourly', 'VMR detrended'], rows)
        md(f'### Study 4 — public data ({net})', '')
        rows = []
        for lab, o in T['real'].items():
            rows.append([lab, f"{o['n'] / 1000:.0f} k", f(o['amp']), f(o['ptr'], 1), f(o['median_delay']), f(100 * o['within5'], 1), '', '', ''])
        for name, o in T[net].items():
            rr = [o[k] for k in T['real']]
            rows.append([name, f"{o['posting_events'] / 1000:.1f} k", f(o['amp']), f(o['ptr'], 1), f(o['median_delay']), f(100 * o['within5'], 1),
                         ' / '.join(f(x['r_star']) for x in rr), ' / '.join(f(x['ks']) for x in rr), ''])
        table(['Source', 'Posting events', 'Diurnal amplitude', 'Busiest/quietest', 'Median delay (h)', '≤ 5 min (%)',
               'r* (BS / Money / Law / Workplace)', 'KS D (BS / Money / Law / Workplace)', ''], rows)


def seeding_tables(S):
    md('### Study 2 — seeding outcomes under each scheduler (40 paired replications, N = 2,000, m = 3)', '')
    rows = []
    for lab, o in S.get('study2', {}).items():
        c, d, df = o['conc'], o['dist'], o['diff']
        rows.append([lab, f"{c['adopters']['mean']:.1f} ({c['adopters']['sd']:.1f})", f"{d['adopters']['mean']:.1f} ({d['adopters']['sd']:.1f})",
                     f"{sgn(df['adopters']['mean'])} {ci(df['adopters']['ci'])}", p(df['adopters']['p_wilcoxon']),
                     f"{f(c['t50']['mean'])} / {f(d['t50']['mean'])}", f"{sgn(df['t50']['mean'], 2)} {ci(df['t50']['ci'], 2)}",
                     f"{f(c['t10']['mean'])} / {f(d['t10']['mean'])}", f"{f(c['eta']['mean'], 3)} / {f(d['eta']['mean'], 3)}",
                     f"{o['rand3']['adopters']['mean']:.1f}" if 'rand3' in o else '–'])
    table(['Scheduler', 'Concentrated adopters (SD)', 'Distributed adopters (SD)', 'Difference [95% CI]', 'Wilcoxon p',
           't50 conc / dist (h)', 't50 difference [95% CI]', 't10 conc / dist (h)', 'Hawkes η conc / dist', 'Random-three adopters'], rows)
    o = S['study2'].get('IPP')
    if o:
        md('### Seed accounting and audience overlap (IPP)', '')
        rows = []
        for rule, name in (('conc', 'Concentrated (3 influencers)'), ('dist', 'Distributed, matched on follower links'),
                           ('dist_unique', 'Distributed, matched on unique audience'), ('rand3', 'Random three')):
            r = o[rule]
            rows.append([name, f(r['n_seeds']['mean'], 0), f(r['seed_links']['mean'], 0), f(r['seed_audience']['mean'], 0),
                         f(r['adopters']['mean'], 1), f(100 * r['adoption_rate']['mean'], 2), f(r['seed_adopters']['mean'], 1),
                         f(r['exposed']['mean'], 0), f(r['t50']['mean'])])
        table(['Condition', 'Seeds', 'Follower links', 'Unique audience', 'Non-seed adopters', 'Adoption rate (%)',
               'Seeds that also reshared', 'Non-seed agents exposed', 't50 (h)'], rows)
        u = o['diff_vs_unique']
        md(f"Concentrated minus unique-audience distributed: adopters {sgn(u['adopters']['mean'])} {ci(u['adopters']['ci'])}, "
           f"adoption rate {sgn(100 * u['adoption_rate']['mean'], 2)} pp, t50 {sgn(u['t50']['mean'], 2)} h {ci(u['t50']['ci'], 2)}.", '')
        md('### Fig. 3 statistics (IPP, 40 replications)', '')
        rows = []
        for rule, name in (('conc', 'Concentrated'), ('dist', 'Distributed')):
            for m, mname in (('adopters', 'Adopters within 48 h'), ('t10', 't10 (h)'), ('t50', 't50 (h)')):
                x = o[rule][m]
                dd = 1 if m == 'adopters' else 2
                rows.append([name, mname, f(x['mean'], dd), f(x['sd'], dd), f(x['median'], dd), f'{f(x["q1"], dd)}–{f(x["q3"], dd)}', f(x['min'], dd), f(x['max'], dd)])
        table(['Condition', 'Outcome', 'Mean', 'SD', 'Median', 'IQR', 'Min', 'Max'], rows)
        md(f"Share of concentrated replications below the distributed mean: {100 * o['conc_below_dist_mean']:.1f}%. "
           f"Paired effect size d_z (adopters) = {o['diff']['adopters']['d_z']:.2f}; concentrated larger in {100 * o['diff']['adopters']['share_positive']:.0f}% of pairs.", '')
    md('### Study 3 — oracle comparison (40 paired replications)', '')
    rows = []
    base = S['study2'].get('IPP')
    allo = ([('Surrogate, continuous states', base)] if base else []) + list(S.get('oracle', {}).items()) + list(S.get('oracle_llm', {}).items())
    for lab, o in allo:
        df = o['diff']
        rows.append([lab, f(o['conc']['adopters']['mean'], 1), f(o['dist']['adopters']['mean'], 1), f"{sgn(df['adopters']['mean'])} {ci(df['adopters']['ci'])}",
                     p(df['adopters']['p_wilcoxon']), f"{100 * df['adopters']['share_positive']:.0f}%", f"{sgn(df['t50']['mean'], 2)} {ci(df['t50']['ci'], 2)}"])
    table(['Oracle', 'Concentrated adopters', 'Distributed adopters', 'Difference [95% CI]', 'p', 'Concentrated larger', 't50 difference (h) [95% CI]'], rows)
    md('### Sensitivity — one setting at a time (40 paired replications; Holm-adjusted p; simultaneous 95% intervals)', '')
    rows = []
    for lab, o in S.get('sensitivity', {}).items():
        a, t = o['diff']['adopters'], o['diff']['t50']
        rows.append([lab, f(o['conc']['adopters']['mean'], 1), f(o['dist']['adopters']['mean'], 1), f"{sgn(a['mean'])} {ci(a.get('ci_simultaneous', a['ci']))}",
                     sgn(a['median']), p(a.get('p_holm', a['p_wilcoxon'])), a.get('verdict', ''), f"{100 * a['share_positive']:.0f}%",
                     f"{sgn(t['mean'], 2)} {ci(t.get('ci_simultaneous', t['ci']), 2)}", t.get('verdict', ''),
                     f"{f(o['conc']['eta']['mean'], 3)} / {f(o['dist']['eta']['mean'], 3)}"])
    table(['Configuration', 'Conc. adopters', 'Dist. adopters', 'Difference [simult. 95% CI]', 'Median diff.', 'p (Holm)', 'Adopters verdict',
           'Conc. larger', 't50 difference (h)', 't50 verdict', 'Hawkes η conc / dist'], rows)
    if 'power' in S:
        pw = S['power']
        md(f"Power: SD of paired adopter differences = {pw['sd_paired_adopters']:.1f}; minimal detectable mean difference "
           f"(80% power, two-sided α = .05) = {pw['n=15']:.0f} adopters with 15 pairs and {pw['n=40']:.0f} with 40 pairs.", '')
    md('### Extensions (40 paired replications)', '')
    rows = []
    for lab, o in S.get('extensions', {}).items():
        df = o['diff']
        rows.append([lab, f"{f(o['conc']['adopters']['mean'], 1)} ({f(o['conc']['adopters']['sd'], 1)})", f"{f(o['dist']['adopters']['mean'], 1)} ({f(o['dist']['adopters']['sd'], 1)})",
                     f"{sgn(df['adopters']['mean'])} {ci(df['adopters']['ci'])}", f"{sgn(df['t50']['mean'], 2)} {ci(df['t50']['ci'], 2)}"])
    table(['Variant', 'Concentrated (SD)', 'Distributed (SD)', 'Adopter difference [95% CI]', 't50 difference (h) [95% CI]'], rows)
    if S.get('grid'):
        md('### S_max × κ grid (10 paired replications per cell)', '')
        smaxes = sorted({float(k.split(',')[0].split('=')[1]) for k in S['grid']})
        kappas = sorted({float(k.split(',')[1].split('=')[1]) for k in S['grid']})
        rows = []
        for sm in smaxes:
            row = [f'S_max = {sm:g}']
            for ka in kappas:
                g = S['grid'].get(f'S_max = {sm}, kappa = {ka}')
                row.append('–' if g is None else f"{g['events_mean'] / 1000:.0f} k ev; Δ {sgn(g['diff_adopters'], 0)} ({100 * g['diff_adopters_share_pos']:.0f}%); Δt50 {sgn(g['diff_t50'], 2)}"
                           + (f"; trunc {g['truncated']}" if g['truncated'] else ''))
            rows.append(row)
        table(['', *[f'κ = {k:g}' for k in kappas]], rows)


def fig_profiles(T):
    net = 'N = 2,000, m = 3'
    fig, ax = plt.subplots(figsize=(3.5, 2.3))
    h = np.arange(24) + .5
    ax.plot(h, 100 * np.array(T['reference']['profile']), color=C['ink'], lw=1.6, label='Reference (assumed)')
    for name, col, ls in (('IPP (proposed)', C['blue'], '-'), ('HPP (rate-matched)', C['orange'], '--'), ('Polling (rate-matched)', C['aqua'], ':')):
        ax.plot(h, 100 * np.array(T[net][name]['hourly']), color=col, lw=1.4, ls=ls, label=name)
    ax.set_xlim(0, 24); ax.set_xticks(range(0, 25, 3)); ax.set_ylim(0, None)
    ax.set_xlabel('Hour of day'); ax.set_ylabel('Share of posting events (%)'); ax.grid(axis='y', color=C['grid'], lw=.5)
    ax.legend(fontsize=6.5, loc='upper left')
    fig.tight_layout(); fig.savefig(os.path.join(FIG, 'fig2_hourly_profile.png'), dpi=300); plt.close(fig)


def fig_seeding(rows):
    ipp = [r for r in rows if r['exp'] == 'study2' and r['label'] == 'IPP' and r['rule'] in ('conc', 'dist')]
    fig, axes = plt.subplots(1, 2, figsize=(3.6, 2.2))
    rng = np.random.default_rng(0)
    for ax, m, yl in ((axes[0], 'adopters', 'Adopters within 48 h'), (axes[1], 't50', 'Time to 50% of adopters (h)')):
        for k, (rule, col, mk, nm) in enumerate((('conc', C['blue'], 'o', 'Concentrated\n(3 influencers)'), ('dist', C['orange'], 's', 'Distributed\n(ordinary users)'))):
            y = np.array([r[m] for r in ipp if r['rule'] == rule], float)
            ax.scatter(k + rng.uniform(-.15, .15, len(y)), y, s=8, color=col, marker=mk, alpha=.75, lw=0)
            ax.hlines(np.nanmean(y), k - .25, k + .25, color=C['ink'], lw=1.5)
        ax.set_xticks([0, 1]); ax.set_xticklabels(['Concentrated', 'Distributed'], fontsize=6)
        ax.set_xlim(-.45, 1.45); ax.set_ylim(0, None); ax.set_ylabel(yl); ax.grid(axis='y', color=C['grid'], lw=.5)
    axes[1].text(1.55, axes[1].get_ylim()[1] * .97, 'bar = mean', ha='right', va='top', fontsize=6, color=C['muted'])
    fig.tight_layout(); fig.savefig(os.path.join(FIG, 'fig3_seeding.png'), dpi=300); plt.close(fig)


def fig_public(T):
    net = 'N = 2,000, m = 3'
    fig, axes = plt.subplots(2, 1, figsize=(3.5, 4.4))
    h = np.arange(24) + .5
    ax = axes[0]
    ax.plot(h, 100 * np.array(T[net]['IPP (proposed)']['hourly']), color=C['blue'], lw=1.5, label='IPP (simulated, local clock)')
    ax.plot(h, 100 * np.array(T[net]['HPP (rate-matched)']['hourly']), color=C['muted'], lw=1, ls=':', label='HPP / polling (simulated)')
    ax.plot(h, 100 * np.array(T['real']['Bluesky (UTC)']['hourly']), color=C['orange'], lw=1.4, ls='--', label='Bluesky (UTC)')
    ax.plot(h, 100 * np.array(T['real']['Money.SE (US Eastern)']['hourly']), color=C['aqua'], lw=1.4, ls='-.', label='Money.SE (US Eastern)')
    ax.set_xlim(0, 24); ax.set_xticks(range(0, 25, 3)); ax.set_ylim(0, None); ax.set_xlabel('Hour of day')
    ax.set_ylabel('Share of posting events (%)'); ax.legend(fontsize=6); ax.grid(axis='y', color=C['grid'], lw=.5)
    ax.text(.99, .02, '(a)', transform=ax.transAxes, ha='right', va='bottom')
    ax = axes[1]; g = np.array(T['cdf_grid'])
    ax.plot(g, T[net]['IPP (proposed)']['cdf'], color=C['blue'], lw=1.5, label='IPP (simulated)')
    ax.plot(g, T[net]['HPP (rate-matched)']['cdf'], color=C['muted'], lw=1, ls=':', label='HPP, rate-matched (simulated)')
    ax.plot(g, T[net]['IPP, fast + slow stimulus kernel']['cdf'], color=C['yellow'], lw=1.3, ls=(0, (5, 1, 1, 1)), label='IPP, fast + slow kernel')
    ax.plot(g, T['real']['Bluesky (UTC)']['cdf'], color=C['orange'], lw=1.4, ls='--', label='Bluesky replies')
    ax.plot(g, T['real']['Money.SE (US Eastern)']['cdf'], color=C['aqua'], lw=1.4, ls='-.', label='Money.SE comments')
    ax.set_xscale('log'); ax.set_xticks([1 / 60, .25, 1, 4, 16, 48]); ax.set_xticklabels(['1 min', '15 min', '1 h', '4 h', '16 h', '48 h'])
    ax.set_ylim(0, 1); ax.set_xlabel('Reply delay'); ax.set_ylabel('Cumulative share'); ax.legend(fontsize=6); ax.grid(color=C['grid'], lw=.5)
    ax.text(.99, .02, '(b)', transform=ax.transAxes, ha='right', va='bottom')
    fig.tight_layout(); fig.savefig(os.path.join(FIG, 'fig4_public_data.png'), dpi=300); plt.close(fig)


def fig_grid(S):
    g = S['grid']
    smaxes = sorted({float(k.split(',')[0].split('=')[1]) for k in g}); kappas = sorted({float(k.split(',')[1].split('=')[1]) for k in g})
    ev = np.array([[g[f'S_max = {s}, kappa = {k}']['events_mean'] / 1000 for k in kappas] for s in smaxes])
    da = np.array([[g[f'S_max = {s}, kappa = {k}']['diff_adopters'] for k in kappas] for s in smaxes])
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.6))
    for ax, M, title, cmap, fmtc in ((axes[0], ev, 'Events per run (thousands)', 'Blues', '{:.0f}'),
                                     (axes[1], da, 'Adopters: concentrated − distributed', 'Blues', '{:+.0f}')):
        im = ax.imshow(M, cmap=cmap, aspect='auto', origin='lower')
        for i in range(M.shape[0]):
            for j in range(M.shape[1]):
                v = M[i, j]; dark = v > (np.nanmin(M) + .6 * (np.nanmax(M) - np.nanmin(M)))
                ax.text(j, i, fmtc.format(v).replace('-', '−'), ha='center', va='center', fontsize=6.5, color='white' if dark else C['ink'])
        ax.set_xticks(range(len(kappas))); ax.set_xticklabels([f'{k:g}' for k in kappas]); ax.set_xlabel('κ')
        ax.set_yticks(range(len(smaxes))); ax.set_yticklabels([f'{s:g}' for s in smaxes]); ax.set_ylabel('S_max')
        ax.set_title(title, fontsize=8); ax.spines[:].set_visible(False)
        cb = fig.colorbar(im, ax=ax, shrink=.85); cb.outline.set_visible(False); cb.ax.tick_params(labelsize=6)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, 'fig5_smax_kappa_grid.png'), dpi=300); plt.close(fig)


def main():
    os.makedirs(FIG, exist_ok=True)
    md('# Regenerated results (single codebase)', '',
       'All numbers below come from `poisson-sns-revision/code` (see `make_all.sh`). Seeding runs: N = 2,000, m = 3, 18 h warm-up, campaign at 18:00, outcomes over 48 h; differences are concentrated minus distributed, paired by seed.', '')
    T = json.load(open(os.path.join(RES, 'timing.json'))) if os.path.exists(os.path.join(RES, 'timing.json')) else None
    S = json.load(open(os.path.join(RES, 'seeding_summary.json')))
    rows = []
    for fn in os.listdir(os.path.join(RES, 'seeding')):
        if fn.endswith('.jsonl'):
            rows += [json.loads(l) for l in open(os.path.join(RES, 'seeding', fn))]
    if T:
        timing_tables(T); fig_profiles(T); fig_public(T)
    seeding_tables(S); fig_seeding(rows)
    if S.get('grid'):
        fig_grid(S)
    LJ = os.path.join(RES, 'llm_reliability.json')
    if os.path.exists(LJ):
        R = json.load(open(LJ))
        sm, cm = R['same_model'], R['cross_model']
        md('### LLM oracle reliability', '', f"Same model ({len(R['runs'])} independent full ratings of the 1,600 states, reshuffled batches): "
           f"ICC(2,1) = {sm['icc_2_1']:.3f}, ICC(2,k) = {sm['icc_2_k']:.3f}; pairwise Spearman {sm['spearman_min']:.3f}–; within-state SD {sm['within_state_sd']:.2f} "
           f"vs between-state SD {sm['between_state_sd']:.2f}; batch membership explains {100 * sm['batch_share']:.1f}% of within-state variance (permutation p {p(max(sm['batch_perm_p'], .002))}). "
           f"Across models ({', '.join(cm['models'])}): ICC(2,1) = {cm['icc_2_1']:.3f}, ICC(2,k) = {cm['icc_2_k']:.3f}; means {', '.join(f'{x:.2f}' for x in cm['means'])}; "
           f"Spearman {', '.join(f'{v:.2f}' for v in cm['spearman'].values())}. Spearman with the coarse surrogate: "
           + ', '.join(f'{k} {v:.2f}' for k, v in R['vs_surrogate'].items()) + '.', '')
        rows2 = []
        for var, levels in R['descriptive'].items():
            if var == 'overall':
                continue
            for lab, o in levels.items():
                rows2.append([var, lab, o['n'], f(o['llm']), f(o['llm_sd']), f(o['surrogate'])])
        md('### LLM ratings by state variable (primary table; R3.3)', '')
        table(['Variable', 'Level', 'States', 'LLM mean', 'LLM SD', 'Surrogate mean'], rows2)
    open(os.path.join(RES, 'RESULTS.md'), 'w').write('\n'.join(L))
    print('\n'.join(L))


if __name__ == '__main__':
    main()
