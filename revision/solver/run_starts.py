"""RUN-1: simultaneous-pricing equilibria from 51 starting points (uniform + 50 random) per scenario of Table 6
(demand-process scenarios excluded: their transition matrices are not stated in the manuscript)."""
import json, sys, itertools
from multiprocessing import Pool
from sim_mpe import params, grid_n, solve

SCEN = {
 "base": {}, "beta=0.98": {"beta": 0.98}, "beta=0.9": {"beta": 0.9},
 "FC equal (13.5,13.5)": {"FC": (13.5, 13.5)}, "FC x0.5": {"FC": (6.0, 7.5)}, "FC x2": {"FC": (24.0, 30.0)},
 "grid 8": {"grid": grid_n(8)}, "grid 16": {"grid": grid_n(16)}, "grid 8, floor 0.465": {"grid": grid_n(8, 0.465)},
 "c=0.1": {"c": 0.1}, "c=0.2": {"c": 0.2}, "c=0.4": {"c": 0.4},
 "rho=0.5": {"rho": 0.5}, "rho=2": {"rho": 2.0}, "rho=4": {"rho": 4.0},
 "psi=0": {"psi": 0.0}, "psi=0.6": {"psi": 0.6},
}
SEEDS = [None] + list(range(1, 21))

class Timeout(Exception):
    pass

def _alarm(signum, frame):
    raise Timeout()

TIME_LIMIT = 300  # seconds per solve; runs that hit it are recorded as not converged

def job(a):
    import signal
    name, seed = a
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(TIME_LIMIT)
    try:
        r = solve(params(**SCEN[name]), seed=seed, maxit=12000)
    except Timeout:
        return dict(scenario=name, seed=seed, converged=False, timed_out=True)
    finally:
        signal.alarm(0)
    return dict(scenario=name, seed=seed, pricing_fallback_states=r["pricing_fallback_states"], **{k: float(r[k]) for k in ("cap", "avg_price", "profit", "cs", "total")},
                nodes=[float(x) for x in r["nodes"]], converged=r["converged"])

if __name__ == "__main__":
    jobs = list(itertools.product(SCEN, SEEDS))
    AFFECTED = {"grid 8", "grid 8, floor 0.465", "c=0.1", "c=0.2", "rho=0.5"}  # pricing QRE needed the Newton fallback
    done = set()
    import os
    if os.path.exists("../starts_run_part1.log"):
        for l in open("../starts_run_part1.log"):
            if l.startswith("{"):
                r = json.loads(l)
                if r["scenario"] not in AFFECTED or "pricing_fallback_states" in r:
                    done.add((r["scenario"], r["seed"]))
    jobs = [j for j in jobs if j not in done]
    print("remaining", len(jobs), flush=True)
    out = []
    with Pool(int(sys.argv[1])) as pool:
        for r in pool.imap_unordered(job, jobs):
            out.append(r); print(json.dumps(r), flush=True)
    json.dump(out, open("../results_starts_part2.json", "w"), indent=1)
    print("ALLDONE", len(out), flush=True)
