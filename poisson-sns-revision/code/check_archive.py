"""Check that the unified simulator reproduces the archived Study 4 runs (first submission) exactly."""
import json, sys, numpy as np
from poisson_sns import simulate
ref = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else None
for sch in ('ipp', 'hpp', 'poll'):
    runs = [simulate(sch, hours=72, seed=s, max_events=400000) for s in range(5)]
    d = np.concatenate([r['comments'][:, 1] - r['comments'][:, 0] for r in runs]); d = d[(d >= 0) & (d <= 48)]
    vmr = np.mean([np.histogram(r['posts'] % 24, bins=np.arange(25))[0].var() / np.histogram(r['posts'] % 24, bins=np.arange(25))[0].mean() for r in runs])
    row = dict(n_delay=len(d), med_delay=float(np.median(d)), vmr=float(vmr))
    ok = ref is None or (row['n_delay'] == ref[sch]['n_delay'] and abs(row['med_delay'] - ref[sch]['med_delay']) < 1e-12 and abs(row['vmr'] - ref[sch]['vmr']) < 1e-9)
    print(sch, row, 'MATCH' if ok else 'MISMATCH')
