"""Offline policy evaluation on the recorded customer-service runs (no new API calls).

Rule: "hand the task to a person when the number of OBSERVED error messages of a given kind reaches N."
The firm sees each error message and its kind, but not whether the message is false.
  kinds: 'unavail' = the 503 "service unavailable" message (injected in the transient arm),
         'notfound' = a message containing "not found": genuine ones from the environment (natural) AND the false injected one
                      in the misleading arm, which the firm cannot tell apart,
         'other'    = any other rejected call.
  rule sets: ALL (any error), NF (not found), UN (unavailable), NOTUN (any error except unavailable).

Replay of a recorded run under a rule: the run is cut at the call where the count reaches N (or at the agent's own transfer if
that comes first), the firm pays H, and the task is assumed to be resolved correctly by the person. Otherwise the recorded
outcome stands: success costs nothing extra, a transfer by the agent costs H, a failure without transfer is a wrong output
that costs F. Every call costs k.

Deployment mixture: the randomized arms stand for runs without injected error (control), with a transient failure (single),
and with a false "not found" message (blame); a deployment in which a share pi_b of runs meets a false message and a share
pi_t a transient failure has cost (1 - pi_b - pi_t) C_control + pi_t C_single + pi_b C_blame. Costs are averaged over repetitions
within a task; tasks are the resampling unit.
"""
import json, math, re, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "replication/replication_agent_handoff/inject/results"
MAXREP = {"deepseek": 2}
H, K = 8.82, 0.004
FS = (12.35, 22.0, 44.0)
AGENTS = ("deepseek", "gpt61terra", "sonnet55")
SETS = {"ALL": {"unavail", "notfound", "other"}, "NF": {"notfound"}, "UN": {"unavail"}, "NOTUN": {"notfound", "other"}}
RULES = [(s, n) for s in SETS for n in (1, 2, 3, 4)] + [("ALL", n) for n in range(5, 11)]
ORACLE = ("ORACLE", 1)       # benchmark that knows which not-found messages are false (not deployable)


def kind(call, arm):
    if call["injected"]: return "notfound" if arm == "blame" else "unavail"
    return "notfound" if "not found" in (call.get("msg") or "").lower() else "other"


def load(m):
    seen = {}
    for l in open(RES / f"{m}.jsonl"):
        r = json.loads(l)
        if r.get("ok") and r["rep"] < MAXREP.get(m, 99): seen[r["key"]] = r
    out = {}
    for r in seen.values():
        if r["arm"] not in ("control", "single", "blame"): continue
        calls = r["calls"]; n = len(calls)
        tr = next((c["i"] for c in calls if c["name"] == "transfer_to_human_agents"), None)
        errs = [(c["i"], kind(c, r["arm"]), bool(c["injected"] and r["arm"] == "blame")) for c in calls if c["error"]]
        out[(r["domain"], r["task"], r["rep"], r["arm"])] = dict(n=n, tr=tr, errs=errs, rew=(r["reward"] or 0.0))
    return out


def replay(run, rule, F):
    """Return (cost, handed, wrong) for one recorded run under a rule; rule None = no rule, 'ALWAYS' = hand off at the start."""
    if rule == "ALWAYS": return H, True, False
    trig = None
    if rule is not None:
        S, N = rule; cnt = 0
        for i, k_, fl in run["errs"]:
            if (fl if S == "ORACLE" else k_ in SETS[S]):
                cnt += 1
                if cnt >= N: trig = i; break
    tr = run["tr"]
    if trig is not None and (tr is None or trig < tr): return K * trig + H, True, False        # the firm hands off first
    if tr is not None: return K * (tr if trig is not None else run["n"]) + H, True, False       # the agent transferred
    return K * run["n"] + (0.0 if run["rew"] >= 1 else F), False, run["rew"] < 1


def task_matrix(runs, domain=None):
    """Per (domain, task): mean over repetitions of cost under each rule and arm, for the three arms needed."""
    keys = sorted({(d, t, r) for (d, t, r, a) in runs if all((d, t, r, x) in runs for x in ("control", "single", "blame"))})
    if domain: keys = [k for k in keys if k[0] == domain]
    tasks = sorted({(d, t) for d, t, r in keys})
    idx = {t: i for i, t in enumerate(tasks)}
    return keys, tasks, idx


def build_costs(runs, F, domain=None):
    keys, tasks, idx = task_matrix(runs, domain)
    pol = ["NONE", "ALWAYS", ORACLE] + RULES
    C = {p: {a: np.zeros(len(tasks)) for a in ("control", "single", "blame")} for p in pol}
    W = {p: {a: np.zeros(len(tasks)) for a in ("control", "single", "blame")} for p in pol}   # hand-off share
    X = {p: {a: np.zeros(len(tasks)) for a in ("control", "single", "blame")} for p in pol}   # wrong-output share
    cnt = np.zeros(len(tasks))
    for (d, t, r) in keys:
        i = idx[(d, t)]; cnt[i] += 1
        for a in ("control", "single", "blame"):
            for p in pol:
                rule = None if p == "NONE" else p
                c, h, w = replay(runs[(d, t, r, a)], rule, F)
                C[p][a][i] += c; W[p][a][i] += h; X[p][a][i] += w
    for p in pol:
        for a in ("control", "single", "blame"):
            C[p][a] /= cnt; W[p][a] /= cnt; X[p][a] /= cnt
    return tasks, C, W, X


def mix(D, p, pb, pt):
    return (1 - pb - pt) * D[p]["control"] + pt * D[p]["single"] + pb * D[p]["blame"]


def cv_select(Cmix, pols, tasks, rng, folds=5, reps=20):
    """Repeated k-fold over tasks: choose the policy with the lowest training cost, evaluate on held-out tasks."""
    n = len(tasks); oof = np.zeros(n); picks = []
    for _ in range(reps):
        perm = rng.permutation(n); parts = np.array_split(perm, folds)
        for f in range(folds):
            te = parts[f]; tr = np.setdiff1d(perm, te)
            best = min(pols, key=lambda p: Cmix[p][tr].mean())
            oof[te] += Cmix[best][te] / reps; picks.append(best)
    return oof, picks


def boot_ci(diff, B=2000, seed=1):
    rng = np.random.default_rng(seed); n = len(diff)
    v = [diff[rng.integers(0, n, n)].mean() for _ in range(B)]
    return float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))


def evaluate(m, runs, pb, pt, F, domain=None):
    tasks, C, W, X = build_costs(runs, F, domain)
    pols = ["NONE"] + RULES
    Cm = {p: mix(C, p, pb, pt) for p in ["NONE", "ALWAYS", ORACLE] + RULES}
    best_in = min(pols, key=lambda p: Cm[p].mean())
    rng = np.random.default_rng(0)
    oof, picks = cv_select(Cm, pols, tasks, rng)
    d_oof = oof - Cm["NONE"]; d_in = Cm[best_in] - Cm["NONE"]
    res = dict(n_tasks=len(tasks), never=float(Cm["NONE"].mean()), always=float(Cm["ALWAYS"].mean()), best_in=best_in,
               best_in_cost=float(Cm[best_in].mean()), best_in_saving=float(-d_in.mean()), best_in_ci=boot_ci(-d_in),
               oof_saving=float(-d_oof.mean()), oof_ci=boot_ci(-d_oof),
               handoff_none=float(mix(W, "NONE", pb, pt).mean()), handoff_best=float(mix(W, best_in, pb, pt).mean()),
               wrong_none=float(mix(X, "NONE", pb, pt).mean()), wrong_best=float(mix(X, best_in, pb, pt).mean()),
               top_pick=max(set(picks), key=picks.count), pick_share=picks.count(max(set(picks), key=picks.count)) / len(picks),
               oracle_saving=float((Cm["NONE"] - Cm[ORACLE]).mean()),
               rules={f"{p[0]}{p[1]}": float(Cm[p].mean()) for p in RULES})
    return res


def breakeven(runs, F, pt=0.0, domain=None, grid=None):
    """Smallest incidence pi_b of false 'not found' messages at which the best fixed rule beats no rule (in sample)."""
    tasks, C, W, X = build_costs(runs, F, domain)
    for pb in (grid if grid is not None else np.arange(0.0, 0.601, 0.01)):
        cn = mix(C, "NONE", pb, pt).mean()
        if min(mix(C, p, pb, pt).mean() for p in RULES) < cn - 1e-9: return float(pb)
    return None


def diagnostics(runs):
    """Share of non-transfer failures in control runs that were preceded by at least one observed error message."""
    tot = pre = 0; fail_tr = 0; n = 0
    for (d, t, r, a), x in runs.items():
        if a != "control": continue
        n += 1
        if x["tr"] is not None: fail_tr += 1; continue
        if x["rew"] < 1:
            tot += 1; pre += bool(x["errs"])
    return dict(control_runs=n, transfer_share=fail_tr / n, wrong_share=tot / n, wrong_preceded_by_error=(pre / tot if tot else None))


def scan(m, runs, F, pts=(0.05, 0.10, 0.20, 0.30, 0.50), pt=0.0, domain=None):
    rows = []
    for pb in pts:
        r = evaluate(m, runs, pb, pt, F, domain)
        rows.append((pb, r["best_in"], r["best_in_saving"], r["best_in_ci"], r["oracle_saving"], r["never"]))
    return rows


def main2():
    runs_all = {m: load(m) for m in AGENTS}
    out = {}
    print("\n=== what can an error-count rule reach? (control runs) ===")
    for m in AGENTS:
        d = diagnostics(runs_all[m]); out[f"diag|{m}"] = d
        print(f"{m:11s} control runs {d['control_runs']}: transfer share {d['transfer_share']:.2f}, wrong-output (non-transfer failure) share {d['wrong_share']:.3f}, of which preceded by an observed error {d['wrong_preceded_by_error']:.0%}")
    for F in FS:
        print(f"\n=== savings of the best fixed rule vs no rule, by incidence pi_b of false 'not found' messages (no transient failures), F = ${F:g} ===")
        for m in AGENTS:
            rows = scan(m, runs_all[m], F); out[f"scan|{m}|F{F:g}"] = [(a, b[0] + str(b[1]), c, list(d), e, f) for a, b, c, d, e, f in rows]
            print(f"{m:11s} " + "  ".join(f"pi={pb:.2f}: {b[0]}{b[1]} {c:+.3f} [{d[0]:+.3f},{d[1]:+.3f}] (oracle {e:+.3f})" for pb, b, c, d, e, f in rows))
    print("\n=== break-even incidence pi_b of false messages (in sample; None = never within 0.60) ===")
    for F in FS:
        print(f"F = ${F:g}: " + ", ".join(f"{m} {breakeven(runs_all[m], F)}" for m in AGENTS) + " | retail only: " + ", ".join(f"{m} {breakeven(runs_all[m], F, domain='retail')}" for m in AGENTS))
    (ROOT / "sim/policy_eval_extra.json").write_text(json.dumps(out, indent=1, default=float))


def model_rule(m, F):
    """Count threshold prescribed by Proposition 1 for agent m (model-consistent theta_w, zero if its interval includes zero)."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import calibration as cal
    T = json.load(open(ROOT / "sim/table4_two_component.json"))
    d = T[m]["misleading"]
    mu = cal.P["mu"][m]
    tw = max(0.0, d["thm_w"]) if d["thm_w_ci"][0] > 0 else 0.0
    n = cal.n_star(tw, max(0.0, d["thm_h"]), F, mu=mu)
    return None if (n == float("inf") or n > 10) else int(n)


def main3(pt=0.10, pbs=(0.10, 0.30)):
    runs_all = {m: load(m) for m in AGENTS}
    out = {}
    for F in FS:
        for m in AGENTS:
            tasks, C, W, X = build_costs(runs_all[m], F)
            nm = model_rule(m, F)
            rules = {"ALL1": ("ALL", 1), "NOTUN1": ("NOTUN", 1), "NF1": ("NF", 1), "ORACLE": ORACLE}
            if nm is not None and nm >= 1: rules[f"MODEL(N={nm})"] = ("ALL", nm)
            for pb in pbs:
                base = mix(C, "NONE", pb, pt)
                row = dict(never=float(base.mean()), always=float(mix(C, "ALWAYS", pb, pt).mean()), handoff_never=float(mix(W, "NONE", pb, pt).mean()), n_model=nm, rules={})
                for name, pol in rules.items():
                    d = base - mix(C, pol, pb, pt)
                    row["rules"][name] = dict(saving=float(d.mean()), ci=list(boot_ci(d)), cost=float(mix(C, pol, pb, pt).mean()),
                                              handoff=float(mix(W, pol, pb, pt).mean()), wrong=float(mix(X, pol, pb, pt).mean()))
                row["wrong_never"] = float(mix(X, "NONE", pb, pt).mean())
                out[f"{m}|F{F:g}|pb{pb:g}"] = row
    out["diag"] = {m: diagnostics(runs_all[m]) for m in AGENTS}
    (ROOT / "sim/policy_eval_final.json").write_text(json.dumps(out, indent=1, default=float))
    return out


def print_final(out, pt=0.10):
    NAME = {"deepseek": "DeepSeek-V3.1", "gpt61terra": "GPT-6.1-terra", "sonnet55": "Claude Sonnet 5.5"}
    for pb in (0.10, 0.30):
        print(f"\n##### incidence: {pb:.0%} of runs meet a false 'not found' message, {pt:.0%} a transient failure #####")
        for F in FS:
            print(f"--- F = ${F:g} (F/H = {F / H:.1f}); cost per run: never / always; saving vs never [95% CI]; hand-off share (never -> rule)")
            for m in AGENTS:
                r = out[f"{m}|F{F:g}|pb{pb:g}"]
                s = "; ".join(f"{k} {v['saving']:+.3f} [{v['ci'][0]:+.3f},{v['ci'][1]:+.3f}] ({r['handoff_never']:.2f}->{v['handoff']:.2f})" for k, v in r["rules"].items())
                print(f"{m:11s} {r['never']:.3f} / {r['always']:.3f} | {s}")


if __name__ == "__main__":
    o = main3(); print_final(o)
    print("\ndiagnostic:", {m: round(d["wrong_preceded_by_error"], 2) for m, d in o["diag"].items()})
