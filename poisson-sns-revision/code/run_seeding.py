"""Seeding experiments (Studies 2-3, sensitivity, extensions). Results go to results/seeding/<experiment>.jsonl.

Each job is one 66-hour run (18 h warm-up, campaign at 18:00, 48 h of outcomes) and is summarized in the worker.
Jobs already present in the output file are skipped, so the script can be resumed.

usage: python3 run_seeding.py <experiment> [<experiment> ...]   (see EXPERIMENTS below; 'all' runs every one)
"""
import json, os, sys, pickle
from multiprocessing import Pool
import numpy as np
from poisson_sns import simulate
from hawkes import fit_hawkes

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results', 'seeding')
BASE = dict(n=2000, m=3, hours=66.0, t_campaign=18.0, max_events=600_000)
REPS = 40
LLM_TABLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results', 'llm')


def tq(at, q):
    if len(at) == 0:
        return np.nan
    k = int(np.ceil(q * len(at))) - 1
    return float(at[max(k, 0)])


def job(spec):
    exp, label, kw = spec['exp'], spec['label'], dict(spec['kw'])
    if isinstance(kw.get('oracle'), str) and kw['oracle'].startswith('table:'):
        tab = json.load(open(os.path.join(LLM_TABLES, kw['oracle'][6:])))
        kw['oracle'] = {tuple(json.loads(k)): v for k, v in tab.items()}
    if kw.get('rates') == 'matched':
        kw['rates'] = matched_rates(kw['seed'], {k: v for k, v in kw.items() if k in ('n', 'm', 'network')})
    r = simulate(**{**BASE, **kw})
    c = r['campaign']
    at = c['adopt_times']
    hk = fit_hawkes(c['events'], 48.0) if spec.get('hawkes', True) else dict(eta=np.nan, beta=np.nan)
    return dict(exp=exp, label=label, seed=kw['seed'], rule=kw['seed_rule'], scheduler=kw.get('scheduler', 'ipp'),
                events=r['events'], truncated=r['truncated'], n_seeds=c['n_seeds'], seed_links=c['seed_links'],
                seed_audience=c['seed_audience'], adopters=c['adopters'], seed_adopters=c['seed_adopters'],
                adoption_rate=c['adoption_rate'], exposed=c['exposed'], t10=tq(at, .10), t50=tq(at, .50),
                eta=hk['eta'], beta=hk['beta'], camp_events=len(c['events']))


_rate_cache = {}


def matched_rates(seed, net):
    """Per-agent realized IPP rate in the no-campaign run with the same seed and network (organic volume)."""
    key = (seed, tuple(sorted(net.items())))
    f = os.path.join(OUT, f"rates_{seed}_{net.get('n', 2000)}_{net.get('m', 3)}_{net.get('network', 'pa')}.npy")
    if os.path.exists(f):
        return np.load(f)
    os.makedirs(OUT, exist_ok=True)
    r = simulate(**{**BASE, **net, 'seed': seed, 'seed_rule': 'none', 'scheduler': 'ipp'})
    rates = r['counts'] / BASE['hours']
    np.save(f, rates)
    return rates


def grid(exp, label, rules, reps=REPS, hawkes=True, **kw):
    return [dict(exp=exp, label=label, hawkes=hawkes, kw=dict(kw, seed=s, seed_rule=rule))
            for s in range(reps) for rule in rules]


CD = ('conc', 'dist')
EXPERIMENTS = {
    # Study 2 under every scheduler (R2.1, R2.2) + seed accounting / unique-audience matching (R2.3)
    'study2': (grid('study2', 'IPP', ('conc', 'dist', 'rand3', 'dist_unique', 'none'))
               + grid('study2', 'HPP', ('conc', 'dist', 'rand3'), scheduler='hpp')
               + grid('study2', 'Polling', ('conc', 'dist', 'rand3'), scheduler='poll')
               + grid('study2', 'HPP (rate-matched)', ('conc', 'dist', 'rand3'), scheduler='hpp', rates='matched')
               + grid('study2', 'Polling (rate-matched)', ('conc', 'dist', 'rand3'), scheduler='poll', rates='matched')),
    # Study 3: oracle (R1.1, R2.6)
    'oracle': grid('oracle', 'Surrogate, coarse states', CD, oracle='coarse'),
    'oracle_llm': [],   # filled in at run time from results/llm/table_*.json
    # One-at-a-time sensitivity, 40 paired replications (R1.4, R2.4)
    'sensitivity': (grid('sensitivity', 'kappa = 0.12', CD, kappa=.12) + grid('sensitivity', 'kappa = 0.20', CD, kappa=.20)
                    + grid('sensitivity', 'S_max = 2', CD, smax=2.0) + grid('sensitivity', 'S_max = 4', CD, smax=4.0)
                    + grid('sensitivity', 'p_view = 0.4', CD, pview=.4) + grid('sensitivity', 'p_view = 0.6', CD, pview=.6)
                    + grid('sensitivity', 'Random network', CD, network='random')
                    + grid('sensitivity', 'Community network', CD, network='community')
                    + grid('sensitivity', 'N = 800, m = 5', CD, n=800, m=5)),
    # Persistent emotional state (R2.6) and two-time-scale stimulus (R1.7)
    'extensions': (grid('extensions', 'Markov emotion, persistence 0.8/h', CD, emotion=('markov', .8))
                   + grid('extensions', 'Markov emotion, persistence 0.95/h', CD, emotion=('markov', .95))
                   + grid('extensions', 'Fast + slow stimulus kernel', CD, fast=(.5, 1 / 12, 30.0))),
    # S_max x kappa grid (R1.5): 10 paired replications per cell, no Hawkes fit
    'grid': [s for smax in (1.5, 2.0, 2.5, 3.0, 4.0, 5.0) for kappa in (.10, .12, .16, .20, .25)
             for s in grid('grid', f'S_max = {smax}, kappa = {kappa}', CD, reps=10, hawkes=False, smax=smax, kappa=kappa)],
}


def llm_jobs():
    jobs = []
    if os.path.isdir(LLM_TABLES):
        for f in sorted(os.listdir(LLM_TABLES)):
            if f.startswith('table_') and f.endswith('.json'):
                jobs += grid('oracle_llm', f[6:-5], CD, oracle='table:' + f)
    return jobs


def run(name, procs=4):
    jobs = llm_jobs() if name == 'oracle_llm' else EXPERIMENTS[name]
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name + '.jsonl')
    done = set()
    if os.path.exists(path):
        for line in open(path):
            d = json.loads(line); done.add((d['label'], d['seed'], d['rule']))
    todo = [j for j in jobs if (j['label'], j['kw']['seed'], j['kw']['seed_rule']) not in done]
    # matched rates first (serially cached per seed) so that workers do not race
    seeds_needing = sorted({(j['kw']['seed'], j['kw'].get('n', 2000), j['kw'].get('m', 3)) for j in todo if j['kw'].get('rates') == 'matched'})
    if seeds_needing:
        with Pool(procs) as p:
            p.starmap(matched_rates, [(s, {'n': n, 'm': m}) for s, n, m in seeds_needing])
    print(name, len(jobs), 'jobs,', len(todo), 'to run', flush=True)
    with Pool(procs) as p, open(path, 'a') as fh:
        for k, res in enumerate(p.imap_unordered(job, todo)):
            fh.write(json.dumps(res) + '\n'); fh.flush()
            if (k + 1) % 50 == 0:
                print(name, k + 1, '/', len(todo), flush=True)


if __name__ == '__main__':
    names = sys.argv[1:]
    if names == ['all']:
        names = ['study2', 'oracle', 'sensitivity', 'extensions', 'grid', 'oracle_llm']
    for nm in names:
        run(nm)
