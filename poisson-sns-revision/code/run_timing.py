"""Studies 1 and 4: scheduler comparison (72 h, no campaign) against the assumed reference and public data.

Schedulers: IPP (proposed); HPP and polling at the persona base rates (as in the first submission); HPP and polling
rate-matched to the realized per-agent IPP rate of the same seed (R2.2); IPP ablations without stimuli
(circadian only) and with a flat baseline (stimuli only); IPP with persistent emotions (R2.6) and with a fast
stimulus component (R1.7). Main network N = 2,000, m = 3; robustness network N = 800, m = 5 (R2.4, R3.6).

usage: DATA_DIR=... python3 run_timing.py      writes results/timing.json
"""
import json, os, pickle
from multiprocessing import Pool
import numpy as np, pandas as pd
from scipy.stats import ks_2samp
from poisson_sns import simulate

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get('DATA_DIR', 'data') + '/'
REPS, HOURS = 5, 72
NETS = {'N = 2,000, m = 3': dict(n=2000, m=3), 'N = 800, m = 5': dict(n=800, m=5)}
SCHED = {
    'IPP (proposed)': dict(scheduler='ipp'),
    'HPP': dict(scheduler='hpp'),
    'Polling': dict(scheduler='poll'),
    'HPP (rate-matched)': dict(scheduler='hpp', rates='matched'),
    'Polling (rate-matched)': dict(scheduler='poll', rates='matched'),
    'IPP, circadian only (no stimuli)': dict(scheduler='ipp', stimuli=False),
    'IPP, flat baseline + stimuli': dict(scheduler='ipp', circadian_on=False),
    'IPP, persistent emotion (0.95/h)': dict(scheduler='ipp', emotion=('markov', .95)),
    'IPP, fast + slow stimulus kernel': dict(scheduler='ipp', fast=(.5, 1 / 12, 30.0)),
}

# ---- assumed references of Study 1 (stated explicitly in Appendix A of the revision)
H = np.arange(24) + .5
CDF_GRID = np.logspace(np.log10(1 / 60), np.log10(48), 60)


def cdf(d):
    d = np.sort(d); return (np.searchsorted(d, CDF_GRID, side='right') / len(d)).tolist()


def _wrapped(h, mu, sd):
    d = np.abs(h - mu); d = np.minimum(d, 24 - d)
    return np.exp(-.5 * (d / sd) ** 2)


REF_PROFILE = .15 + 1.0 * _wrapped(H, 13.0, 1.6) + 1.6 * _wrapped(H, 21.5, 2.0)
REF_PROFILE = REF_PROFILE / REF_PROFILE.sum()
_rng = np.random.default_rng(12345)
REF_DELAY = np.exp(np.log(.5) + 1.6 * _rng.standard_normal(400000))
REF_DELAY = REF_DELAY[REF_DELAY <= 48][:200000]


def job(args):
    net, name, seed = args
    kw = dict(SCHED[name]); kw.update(NETS[net])
    if kw.get('rates') == 'matched':
        base = simulate('ipp', hours=HOURS, seed=seed, max_events=2_000_000, **NETS[net])
        kw['rates'] = base['counts'] / HOURS
    r = simulate(hours=HOURS, seed=seed, max_events=2_000_000, **kw)
    d = r['comments'][:, 1] - r['comments'][:, 0]
    return net, name, seed, dict(events=r['events'], posts=r['posts'], delays=d[(d >= 0) & (d <= 48)])


def norm(p):
    p = np.asarray(p, float); return p / p.sum()


def amp(p):
    p = norm(p) * 24; f = np.fft.rfft(p) / 24; return float(2 * abs(f[1]) / abs(f[0]))


def rmax(a, b):
    return max(float(np.corrcoef(np.roll(a, k), b)[0, 1]) for k in range(24))


def real_refs():
    D = pd.read_parquet(DATA + 'bsky_tid.parquet'); D = D[D.ts.notna()]
    full = D[D.ts.dt.floor('D').isin(pd.to_datetime(['2024-11-28', '2024-11-29', '2024-12-03', '2024-12-04']))]
    prof = np.histogram(full.ts.dt.hour + full.ts.dt.minute / 60, bins=np.arange(25))[0]
    rep = D[D.is_reply & (D.pt > 0)]; d = ((rep.t - rep.pt) / 3.6e9).values
    real = {'Bluesky (UTC)': dict(prof=prof, delay=d[(d >= 0) & (d <= 48)], n=len(full))}
    for s, lab in (('money', 'Money.SE (US Eastern)'), ('law', 'Law.SE (US Eastern)'), ('workplace', 'Workplace.SE (US Eastern)')):
        z = np.load(DATA + f'{s}_ref.npz'); d = z['com']
        real[lab] = dict(prof=z['prof_et'], delay=d[(d >= 0) & (d <= 48)], n=int(z['prof_et'].sum()))
    return real


def summarize(runs, real):
    hp = [np.histogram(r['posts'], bins=np.arange(HOURS + 1))[0] for r in runs]
    prof = np.sum([h.reshape(-1, 24).sum(0) for h in hp], 0)
    vmr_raw = np.mean([h.var() / h.mean() for h in hp])
    vmr_det = np.mean([(h - np.tile(h.reshape(-1, 24).mean(0), HOURS // 24)).var() / h.mean() for h in hp])
    vmr_folded = np.mean([h.reshape(-1, 24).sum(0).var() / h.reshape(-1, 24).sum(0).mean() for h in hp])
    d = np.concatenate([r['delays'] for r in runs])
    row = dict(events=float(np.mean([r['events'] for r in runs])), posting_events=float(np.mean([len(r['posts']) for r in runs])),
               r_ref=float(np.corrcoef(norm(prof), REF_PROFILE)[0, 1]), tv_ref=float(.5 * np.abs(norm(prof) - REF_PROFILE).sum()),
               ks_ref=float(ks_2samp(d, REF_DELAY).statistic), median_delay=float(np.median(d)),
               within5=float((d <= 5 / 60).mean()), vmr_hourly=float(vmr_raw), vmr_detrended=float(vmr_det),
               vmr_folded_archive=float(vmr_folded), amp=amp(prof), ptr=float(norm(prof).max() / norm(prof).min()),
               hourly=norm(prof).tolist(), n_delay=len(d), cdf=cdf(d))
    for lab, rl in real.items():
        row[lab] = dict(r_star=rmax(norm(prof), norm(rl['prof'])), r_aligned=float(np.corrcoef(norm(prof), norm(rl['prof']))[0, 1]),
                        ks=float(ks_2samp(d, rl['delay']).statistic))
    return row


def main():
    real = real_refs()
    jobs = [(net, name, s) for net in NETS for name in SCHED for s in range(REPS)]
    with Pool(4) as p:
        res = p.map(job, jobs)
    out = dict(reference=dict(profile=REF_PROFILE.tolist(), delay_median=float(np.median(REF_DELAY)),
                              delay_within5=float((REF_DELAY <= 5 / 60).mean()), cdf=cdf(REF_DELAY)),
               real={lab: dict(amp=amp(v['prof']), ptr=float(norm(v['prof']).max() / norm(v['prof']).min()),
                               median_delay=float(np.median(v['delay'])), within5=float((v['delay'] <= 5 / 60).mean()),
                               n=int(v['n']), hourly=norm(v['prof']).tolist(), cdf=cdf(v['delay'])) for lab, v in real.items()},
               cdf_grid=CDF_GRID.tolist())
    for net in NETS:
        out[net] = {name: summarize([r for (nt, nm, s, r) in res if nt == net and nm == name], real) for name in SCHED}
    json.dump(out, open(os.path.join(HERE, 'results', 'timing.json'), 'w'), indent=1)
    for net in NETS:
        print('==', net)
        for name, o in out[net].items():
            print('%-36s ev %7.0f post %7.0f r %.2f TV %.2f D %.2f med %.2f 5min %.3f VMR %.1f/%.1f amp %.2f | BS r* %.2f D %.2f' % (
                name, o['events'], o['posting_events'], o['r_ref'], o['tv_ref'], o['ks_ref'], o['median_delay'], o['within5'],
                o['vmr_hourly'], o['vmr_detrended'], o['amp'], o['Bluesky (UTC)']['r_star'], o['Bluesky (UTC)']['ks']))
    for lab, v in out['real'].items():
        print(lab, {k: round(x, 3) for k, x in v.items() if k != 'hourly'})


if __name__ == '__main__':
    main()
