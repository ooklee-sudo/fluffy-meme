"""Closed-loop evaluation of the scheduling policy, calibrated to the measured case study
(Section 8.5; reviewer 2, comments 3 and 5; reviewer 3, comments 2-5).

For each world and model, the inputs are read from experiments/results/*.json (pooled over seeds):
  STEP    = staleness slope without retrieval / drift events per unit   (pp of total error per event)
  ABSORB  = retrieval-absorbed share of drift
  floor   = total error just after a full fine-tune (the reference level of the state X)
  rho_m   = fraction of the excess error removed by mechanism m in {edit, lora}: mean error removed over
            mean excess error before (interventions after 10 and 30 units, all seeds; negative = adds error; capped at 1)
  cost_m  = cost under the forward-inclusive accounting (5), full fine-tune = 1000
Decisions are made once per unit (day in the synthetic world, month in the Wikidata world).
State X = total error above the floor, on a grid of STEP. Loss alpha * X per unit.
Each event raises X by one grid step unless retrieval (when on) absorbs it.

Policies (Monte Carlo, 50 runs x 10 years (synthetic) or 100 years (Wikidata, monthly decisions), common random numbers):
  MDP-optimal over the measured menu (relative value iteration, Section 6), and over {no-op, full}
  closed-form threshold s* of (12); calendar every 1, 3, 12 months (7/30/90 days) and best period;
  drift alarm after k logged events (70% logged), best k.
The Wikidata world is additionally replayed with its real monthly change counts (2020-2024),
resampled in 12-month blocks, to test the policies under real (overdispersed) drift.

Usage: python3 closed_loop.py  (writes results_closed_loop.json)
"""
import glob
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
RES = HERE / "experiments" / "results"
MENU = ["noop", "edit", "lora", "full"]
ALPHAS = (1.0, 3.0, 10.0)
WEIGHTS = (0.0, 0.5, 1.0, 2.0, 4.0)
LOG_SHARE = 0.7


def calibrate(world, model, accounting="cost5", w_static=1.0):
    """w_static weights the error on the static (retention) suite in the degradation index:
    X_w = (n_d * S + w_static * n_s * G) / (n_d + n_s), in percentage points of the fact-weighted error.
    w_static = 1 is the fact-share weighting used in the paper (X = total error); other values test additivity."""
    rs = [json.load(open(f)) for f in sorted(glob.glob(str(RES / f"{world}_{model}_seed[0-9].json")))]
    stats = json.load(open(RES / "dataset_stats.json"))
    lam = np.mean([stats[f"synthetic_seed{r['seed']}"]["events_per_unit"] for r in rs]) if world == "synthetic" \
        else stats["wikidata"]["events_per_unit"]
    n_d, n_s = rs[0]["n_dynamic"], rs[0]["n_static"]
    share_d = n_d / (n_d + n_s)

    def X(x, when):
        return share_d * x[f"dyn_{when}"] + w_static * (1 - share_d) * x[f"static_{when}"]
    slope_dyn = np.mean([r["slope_no_retrieval"][0] for r in rs])
    slope = slope_dyn * share_d                      # staleness growth in units of the degradation index
    floor = np.mean([X(x, "after") for r in rs for x in r["mechanisms"]["full"]])
    rho, cost = {}, {"noop": 0.0, "full": 1000.0}
    for m in ("edit", "lora"):
        # pooled ratio: mean error removed over mean excess error before the intervention (robust to small excesses)
        before = np.mean([X(x, "before") for r in rs for x in r["mechanisms"][m]])
        after = np.mean([X(x, "after") for r in rs for x in r["mechanisms"][m]])
        rho[m] = float(min((before - after) / max(before - floor, 1e-9), 1.0))
        cost[m] = float(np.mean([np.mean([x[accounting] for x in r["mechanisms"][m]]) for r in rs]))
    return {"world": world, "model": model, "n_seeds": len(rs), "unit": rs[0]["unit"], "lam": float(lam), "w_static": w_static,
            "slope_dyn": float(slope_dyn), "slope": float(slope), "step": float(slope / lam),
            "absorb": float(np.mean([r["absorbed_share"] for r in rs])),
            "floor": float(floor), "rho": rho, "cost": cost, "units_per_year": 365 if world == "synthetic" else 12,
            "horizon_years": 10 if world == "synthetic" else 100}   # >= 40 maintenance cycles in both worlds


class Model:
    def __init__(self, p):
        self.p = p
        self.step, self.lam, self.absorb = p["step"], p["lam"], p["absorb"]
        self.cost, self.rho = p["cost"], p["rho"]
        self.kmax = int(self.lam + 8 * math.sqrt(self.lam) + 10)
        self.nx = int(80 / self.step) + 1                 # grid up to 80 pp of excess error
        self.X = np.arange(self.nx)
        self.post = {a: self._post(a) for a in MENU}

    def _post(self, a):
        if a == "noop":
            return self.X.copy()
        if a == "full":
            return np.zeros(self.nx, dtype=int)
        return np.clip(np.rint((1 - self.rho[a]) * self.X), 0, self.nx - 1).astype(int)

    def pmf(self, lam):
        k = np.arange(self.kmax + 1)
        logp = -lam + k * math.log(max(lam, 1e-12)) - np.array([math.lgamma(i + 1) for i in k])
        p = np.exp(logp)
        p[-1] += 1 - p.sum()
        return p

    def expect(self, V, p):
        W = np.zeros(self.nx)
        for k, pk in enumerate(p):
            W += pk * V[np.minimum(self.X + k, self.nx - 1)]
        return W

    def rvi(self, alpha, actions, rag=None, rag_always=False, tol=1e-7):
        modes = [(False, 0.0)] if rag is None else ([(True, rag)] if rag_always else [(False, 0.0), (True, rag)])
        pm = {False: self.pmf(self.lam), True: self.pmf(self.lam * (1 - self.absorb))}
        V = np.zeros(self.nx)
        loss = alpha * self.step * self.X
        for _ in range(500000):
            Ws = {m: self.expect(V, pm[m]) for m, _ in modes}
            Q = np.stack([loss + self.cost[a] + c + Ws[m][self.post[a]] for a in actions for m, c in modes])
            D = Q.min(0) - V
            lo, hi = D.min(), D.max()
            V = V + 0.5 * D
            V -= V[0]
            if hi - lo < tol:
                break
        labels = [(a, m) for a in actions for m, _ in modes]
        return 0.5 * (lo + hi), [labels[i] for i in Q.argmin(0)]

    def simulate(self, policy, alpha, seeds=50, years=None, counts=None, seed=12345):
        """counts: optional (units, seeds) array of drift-event counts (replayed real drift)."""
        years = years or self.p["horizon_years"]
        units = years * self.p["units_per_year"]
        rng = np.random.default_rng(seed)
        K = rng.poisson(self.lam, (units, seeds)) if counts is None else counts[:units, :seeds]
        x = np.zeros(seeds, dtype=int); since = np.zeros(seeds, dtype=int); logged = np.zeros(seeds, dtype=int)
        cum = np.zeros(seeds)                             # cumulative excess error since the last action (CARA-CT)
        total = np.zeros(seeds); n = {a: np.zeros(seeds) for a in MENU}
        for t in range(units):
            act = policy(x, since, logged, cum)
            total += alpha * self.step * x
            new = x.copy()
            for a in MENU:
                m = act == a
                total[m] += self.cost[a]; n[a][m] += 1
                if a in ("edit", "lora"):
                    new[m] = np.maximum(np.rint((1 - self.rho[a]) * x[m]), 0).astype(int)
            new[act == "full"] = 0
            acted = act != "noop"                         # counters restart after any maintenance action
            since[acted] = 0; logged[acted] = 0; cum[acted] = 0
            x = new + K[t]
            cum += x
            logged += rng.binomial(K[t], LOG_SHARE)
            since += 1
        per = total / units
        return {"per_unit": per, "mean": float(per.mean()), "ci95": float(1.96 * per.std(ddof=1) / math.sqrt(seeds)) if seeds > 1 else 0.0,
                "per_year": {a: float(v.mean() / years) for a, v in n.items()}}

    # policies ---------------------------------------------------------------------------
    def evaluate(self, alpha, acts, tol=1e-7):
        """Average cost of a fixed stationary policy (list of (action, rag) per state, no retrieval)."""
        pm = self.pmf(self.lam)
        idx = np.arange(self.nx)
        post = np.array([self.post[a][i] for i, (a, _) in enumerate(acts)])
        c = np.array([self.cost[a] for a, _ in acts])
        V = np.zeros(self.nx)
        loss = alpha * self.step * self.X
        for _ in range(500000):
            TV = loss + c + self.expect(V, pm)[post]
            D = TV - V
            lo, hi = D.min(), D.max()
            V = V + 0.5 * D
            V -= V[0]
            if hi - lo < tol:
                break
        return 0.5 * (lo + hi)

    def table(self, acts):
        lut = np.array([a for a, _ in acts], dtype=object)
        return lambda x, s, l, c: lut[np.minimum(x, self.nx - 1)]

    @staticmethod
    def rule(var, thr, action="full"):
        return lambda x, s, l, c: np.where({"x": x, "since": s, "logged": l, "cum": c}[var] >= thr, action, "noop").astype(object)

    def best(self, var, grid, alpha, counts=None, action="full"):
        """Tuning runs: 20 runs over half the horizon with random numbers independent of the evaluation runs
        (seed 999 for Poisson drift; for replayed drift, `counts` must be a tuning sample drawn separately)."""
        res = [(g, self.simulate(self.rule(var, g, action), alpha, seeds=20, years=self.p["horizon_years"] // 2,
                                 counts=counts, seed=999)["mean"]) for g in grid]
        return min(res, key=lambda r: r[1])[0]

    def refine(self, var, coarse, alpha, counts=None, action="full"):
        g = self.best(var, coarse, alpha, counts, action)
        d = max(1, (coarse[1] - coarse[0]) // 2) if len(coarse) > 1 else 1
        return self.best(var, list(range(max(1, g - d), g + d + 1)), alpha, counts, action)


def real_counts(seeds=50, units=1200, seed=2024):
    """Monthly Wikidata change counts 2020-2024, resampled in 12-month blocks."""
    import sys
    sys.path.insert(0, str(HERE / "experiments"))
    import case_study as CS
    ev = CS.wikidata_world().events()
    c = np.histogram([t for t, _ in ev], bins=np.arange(0, 61))[0]
    rng = np.random.default_rng(seed)
    out = np.zeros((units, seeds), dtype=int)
    for s in range(seeds):
        blocks = [c[12 * b:12 * b + 12] for b in rng.integers(0, 5, units // 12 + 1)]
        out[:, s] = np.concatenate(blocks)[:units]
    return out, c


def evaluate(p, alphas=ALPHAS, counts=None, tune_counts=None, rag=True, verbose=True):
    M = Model(p)
    upy = p["units_per_year"]
    cal_named = {"synthetic": [("weekly", 7), ("monthly", 30), ("quarterly", 90)],
                 "wikidata": [("monthly", 1), ("quarterly", 3), ("yearly", 12)]}[p["world"]]
    out = {}
    for alpha in alphas:
        g_menu, acts = M.rvi(alpha, MENU)
        g_two, acts2 = M.rvi(alpha, ["noop", "full"])
        used = sorted({a for a, _ in acts[: int(3 * next(i for i, (a, _) in enumerate(acts2) if a == "full")) + 1]})
        thr = {a: next((i * M.step for i, (b, _) in enumerate(acts) if b == a), None) for a in ("edit", "lora", "full")}
        thr_two = next(i for i, (a, _) in enumerate(acts2) if a == "full")
        span = max(4, thr_two)
        T_grid = list(range(1, 4 * upy + 1, max(1, upy // 24)))
        k_grid = list(range(1, int(4 * span * LOG_SHARE) + 2, max(1, int(span * LOG_SHARE) // 15)))
        x_grid = list(range(1, 4 * span, max(1, span // 15)))
        tc = tune_counts                                  # tuning sample, independent of the evaluation sample
        tune = lambda pol: M.simulate(pol, alpha, seeds=20, years=p["horizon_years"] // 2, counts=tc, seed=999)["mean"]
        # mechanism of the framework's own policies: the action the MDP uses
        act = next(a for a in ("lora", "full") if thr[a] is not None)
        # baselines: tuned on the tuning sample; each may use LoRA (if it removes error) or the full fine-tune,
        # and uses whichever of the two gives the lower cost on the tuning sample (rule stated in Section 8.5)
        resets = ["full"] + (["lora"] if p["rho"]["lora"] > 0.5 else [])
        fam = {}
        for a in resets:
            T = M.refine("since", T_grid, alpha, tc, a)
            k = M.refine("logged", k_grid, alpha, tc, a)
            xs = M.refine("x", x_grid, alpha, tc, a)
            cum0 = M.lam * (T ** 2) / 2                   # cumulative excess (grid steps) after T units of drift
            cgrid = [cum0 * f for f in np.geomspace(0.25, 4.0, 17)]
            cbest = min(cgrid, key=lambda c: tune(M.rule("cum", c, a)))
            cgrid = [cbest * f for f in np.geomspace(0.8, 1.25, 9)]
            cbest = min(cgrid, key=lambda c: tune(M.rule("cum", c, a)))
            fam[a] = {"CARA-P": (M.rule("since", T, a), T), "Drift alarm": (M.rule("logged", k, a), k),
                      "CARA-T": (M.rule("x", xs, a), xs), "CARA-CT": (M.rule("cum", cbest, a), cbest),
                      # untuned cost-aware rule: act when the staleness cost accumulated since the last action
                      # reaches the cost of the action (rent-or-buy; CARA-CT with tau equal to the action cost)
                      "Rent-or-buy": (M.rule("cum", M.cost[a] / (alpha * M.step), a), M.cost[a] / (alpha * M.step))}
        choice = {f: min(resets, key=lambda a: tune(fam[a][f][0])) for f in fam[resets[0]]}
        ra = choice["CARA-P"]
        T_best, k_best = fam[ra]["CARA-P"][1], fam[choice["Drift alarm"]]["Drift alarm"][1]
        s_fluid = math.sqrt(2 * M.cost[act] * p["slope"] / alpha) / M.step
        T_sqrt = math.sqrt(2 * M.cost[act] / (alpha * p["slope"]))
        pols = {"MDP-optimal, measured menu": M.table(acts), "MDP-optimal, no-op/full only": M.table(acts2),
                "Closed-form threshold (12)": M.rule("x", s_fluid, act),
                "Calendar, square-root period": M.rule("since", max(1, round(T_sqrt)), act)}
        for name, T in cal_named:
            pols[f"Calendar, {name}"] = M.rule("since", T, ra)
        pols["Calendar, best period"] = fam[ra]["CARA-P"][0]
        pols["Drift alarm, best trigger"] = fam[choice["Drift alarm"]]["Drift alarm"][0]
        pols["CARA-T, tuned threshold"] = fam[choice["CARA-T"]]["CARA-T"][0]
        pols["CARA-CT, tuned cumulative threshold"] = fam[choice["CARA-CT"]]["CARA-CT"][0]
        pols["Rent-or-buy, untuned"] = fam[choice["Rent-or-buy"]]["Rent-or-buy"][0]
        # CARA as published: a single retraining action (the full fine-tune), thresholds tuned as above
        pols["CARA-T as published (full fine-tune only)"] = fam["full"]["CARA-T"][0]
        pols["CARA-P as published (full fine-tune only)"] = fam["full"]["CARA-P"][0]
        # CARA-T tuned on a short history, as an operator would: one year (synthetic) or five years (Wikidata,
        # the length of the recorded history), 20 independent histories, each evaluated on the evaluation sample
        a_t = choice["CARA-T"]
        hist_years = 1 if p["world"] == "synthetic" else 5
        short = []
        for r in range(20):
            hc = None if tc is None else tc[:hist_years * upy, r % tc.shape[1]:r % tc.shape[1] + 1]
            sc = min(x_grid, key=lambda xx: M.simulate(M.rule("x", xx, a_t), alpha, seeds=1, years=hist_years,
                                                       counts=hc, seed=9000 + r)["mean"])
            short.append(sc)
        short_res = [M.simulate(M.rule("x", sc, a_t), alpha, counts=counts)["mean"] for sc in short]
        # threshold structure with a non-optimal value: the MDP's action at half and twice its optimal threshold
        thr_units = thr[act] / M.step
        pols["Threshold structure, value x0.5"] = M.rule("x", 0.5 * thr_units, act)
        pols["Threshold structure, value x2"] = M.rule("x", 2.0 * thr_units, act)
        res = {n: M.simulate(pol, alpha, counts=counts) for n, pol in pols.items()}
        base = res["MDP-optimal, measured menu"]["per_unit"]
        for r in res.values():
            d = r["per_unit"] / base - 1
            r["excess_pct"] = float(100 * d.mean()); r["excess_ci95_pct"] = float(100 * 1.96 * d.std(ddof=1) / math.sqrt(len(d)))
            del r["per_unit"]
        o = {"policies": res, "rvi_gain_menu": g_menu, "rvi_gain_two": g_two, "actions_used": used,
             "thresholds_pp": thr, "threshold_two_pp": thr_two * M.step, "s_fluid_pp": s_fluid * M.step,
             "T_best": T_best, "k_best": k_best, "baseline_action": ra, "baseline_choice": choice, "framework_action": act,
             "T_sqrt_rule": T_sqrt,
             "tuned": {f"{f} ({a})": float(v[1]) for a in fam for f, v in fam[a].items()},
             "cara_t_short_history": {"years": hist_years, "thresholds_pp": [float(s * M.step) for s in short],
                                      "excess_pct": [100 * (g / res["MDP-optimal, measured menu"]["mean"] - 1) for g in short_res]}}
        if rag:
            be = math.sqrt(2 * M.cost[act] * p["slope"] * alpha) * (1 - math.sqrt(1 - p["absorb"]))   # (25) with the reset action used
            o["rag"] = {}
            for c in (0.5 * be, be):
                gj, aj = M.rvi(alpha, MENU, rag=c)
                gon, _ = M.rvi(alpha, MENU, rag=c, rag_always=True)
                o["rag"][f"{c / be:.1f}x_break_even"] = {"upkeep": c, "g_joint": gj, "g_on": gon, "g_off": g_menu,
                                                         "saving_vs_outer_pct": 100 * (min(gon, g_menu) - gj) / min(gon, g_menu)}
        out[str(alpha)] = o
        if verbose:
            print(f"  alpha={alpha}: MDP {g_menu:.2f} (no-op/full {g_two:.2f}); used {used}; thresholds "
                  f"{ {k: (None if v is None else round(v, 1)) for k, v in thr.items()} }; T*={o['T_sqrt_rule']:.1f}, best T={T_best}, k={k_best}, baseline action {ra}, framework action {act}", flush=True)
            for n, r in res.items():
                print(f"     {n:36s} {r['mean']:8.2f}  {r['excess_pct']:+7.1f}% ± {r['excess_ci95_pct']:.1f}  "
                      f"lora/yr {r['per_year']['lora']:.1f} full/yr {r['per_year']['full']:.1f}", flush=True)
            if rag:
                for k, v in o["rag"].items():
                    print(f"     RAG upkeep {k}: joint {v['g_joint']:.2f} vs outer {min(v['g_on'], v['g_off']):.2f} ({v['saving_vs_outer_pct']:.1f}%)")
    return out


def main():
    models = ["pythia-70m", "pythia-160m", "pythia-410m", "qwen2.5-0.5b"]
    out = {"calibration": {}, "results": {}, "real_drift": {}}
    for world in ("synthetic", "wikidata"):
        for model in models:
            p = calibrate(world, model)
            key = f"{world}/{model}"
            out["calibration"][key] = p
            print(f"== {key}: n={p['n_seeds']} step {p['step']:.4f} pp/event, lam {p['lam']:.2f}/{p['unit']}, absorb {p['absorb']:.3f}, "
                  f"floor {p['floor']:.2f}, rho {p['rho']}, cost {p['cost']}", flush=True)
            out["results"][key] = evaluate(p, alphas=ALPHAS if model == "qwen2.5-0.5b" else (3.0,), rag=(model == "qwen2.5-0.5b"))
    # additivity: weight of forgetting in the degradation index (alpha = 3), policy optimal for w = 1 evaluated under w
    out["additivity"] = {}
    for world in ("synthetic", "wikidata"):
        for model in models:
            M1 = Model(calibrate(world, model))
            g1, acts1 = M1.rvi(3.0, MENU)
            row = {}
            for w in WEIGHTS:
                pw = calibrate(world, model, w_static=w)
                Mw = Model(pw)
                gw, actsw = Mw.rvi(3.0, MENU)
                g_mis = Mw.evaluate(3.0, acts1)
                used = sorted({a for a, _ in actsw[:int(80 / Mw.step)]} - {"noop"})
                row[str(w)] = {"rho": pw["rho"], "floor": pw["floor"], "g_opt": gw, "g_policy_w1": g_mis,
                               "loss_pct": 100 * (g_mis - gw) / gw, "actions": used,
                               "threshold_pp": next((i * Mw.step for i, (b, _) in enumerate(actsw) if b != "noop"), None)}
                print(f"  additivity {world}/{model} w={w}: rho {pw['rho']}, opt {gw:.2f} actions {used}, "
                      f"w=1 policy {g_mis:.2f} (+{row[str(w)]['loss_pct']:.2f}%)", flush=True)
            out["additivity"][f"{world}/{model}"] = row
    counts, c = real_counts()
    tune_counts, _ = real_counts(seed=7)                 # tuning sample: different 12-month block draws
    out["real_drift"]["monthly_counts_2020_2024"] = c.tolist()
    for model in models:
        p = out["calibration"][f"wikidata/{model}"]
        print(f"== real Wikidata drift replay: {model}", flush=True)
        out["real_drift"][model] = evaluate(p, alphas=(3.0,), counts=counts, tune_counts=tune_counts, rag=False)
    json.dump(out, open(HERE / "results_closed_loop.json", "w"), indent=1)


if __name__ == "__main__":
    main()
