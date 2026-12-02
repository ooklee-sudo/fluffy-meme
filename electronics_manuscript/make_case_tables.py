"""Builds the LaTeX rows of the case-study and closed-loop tables from the result files, so that
every number in Tables 7-9, A1-A4 is generated rather than typed.

Usage: python3 make_case_tables.py  (prints the snippets and writes case_tables.json)
"""
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
S = json.load(open(HERE / "experiments/results/summary.json"))
B = json.load(open(HERE / "experiments/results/base_accuracy.json"))
CL = json.load(open(HERE / "results_closed_loop.json"))
X = json.load(open(HERE / "results_closed_loop_extra.json"))
MODELS = [("pythia-70m", "Pythia-70M"), ("pythia-160m", "Pythia-160M"), ("pythia-410m", "Pythia-410M"), ("qwen2.5-0.5b", "Qwen2.5-0.5B")]
WORLDS = [("synthetic", "Synthetic"), ("wikidata", "Wikidata")]
MECH = [("edit", "Localized edit"), ("lora", "LoRA"), ("full", "Full fine-tune")]


def lr(x):
    m, e = f"{x:.0e}".split("e")
    return f"${m}\\times 10^{{{int(e)}}}$"


STATS = json.load(open(HERE / "results_stats.json"))


def civ(d, f=2, sign=False):
    """mean (95% CI lower to upper), with a math minus for negative values"""
    def s(v, first=False):
        txt = f"{v:+.{f}f}" if (sign and first) else f"{v:.{f}f}"
        return txt.replace("-", "$-$", 1) if txt.startswith("-") else txt.replace("+", "$+$", 1)
    return f"{s(d['mean'], True)} ({s(d['lo'])}, {s(d['hi'])})"


def pm(d, f=2):
    m = f"{d['mean']:.{f}f}"
    return (f"$-${m[1:]}" if m.startswith("-") else m) + f" ({d['sd']:.{f}f})"


def sgn(d, f=1):
    m = f"{d['mean']:+.{f}f}"
    return (f"$-${m[1:]}" if m[0] == "-" else m) + f" ({d['sd']:.{f}f})"


out = {}
rows = []
for w, wl in WORLDS:
    for i, (m, ml) in enumerate(MODELS):
        s = S[f"{w}/{m}"]
        ci = s["absorbed_share"]["ci95"]
        st = STATS["ci"][f"{w}/{m}"]
        rows.append(f"{wl if i == 0 else ''} & {ml} & {s['deploy_min_accuracy']['mean']:.1f} & {civ(st['slope'], 3)} & "
                    f"{s['r2_no_retrieval']['mean']:.3f} & {civ(st['slope_retrieval'], 3)} & {s['absorbed_share']['mean']:.2f} ({ci[0]:.2f}, {ci[1]:.2f})\\\\")
    if w == "synthetic":
        rows.append("\\midrule")
out["staleness_rows"] = "\n".join(rows)

rows = []
for w, wl in WORLDS:
    for i, (m, ml) in enumerate(MODELS):
        s = S[f"{w}/{m}"]["mechanisms"]
        for j, (k, kl) in enumerate(MECH):
            v = s[k]
            lead = (wl if i == 0 and j == 0 else "") + " & " + (ml if j == 0 else "")
            c6 = f"{v['cost6']['mean']:.1f}" if k != "full" else "1000"
            c5 = f"{v['cost5']['mean']:.0f}" if k != "full" else "1000"
            st = STATS["ci"][f"{w}/{m}"]
            rows.append(f"{lead} & {kl} & {civ(st['removed'][k], 1)} & {civ(st['retention'][k], 1, sign=True)} & {c5} & {c6}\\\\")
        if not (w == "wikidata" and i == len(MODELS) - 1):
            rows.append("\\cmidrule{2-7}" if i < len(MODELS) - 1 else "\\midrule")
out["mechanism_rows"] = "\n".join(rows)

rows = []
for m, ml in MODELS:
    s, w = S[f"synthetic/{m}"], S[f"wikidata/{m}"]
    r = json.load(open(next((HERE / "experiments/results").glob(f"synthetic_{m}_seed0.json"))))
    layers = {"pythia-70m": 6, "pythia-160m": 12, "pythia-410m": 24, "qwen2.5-0.5b": 24}[m]
    rows.append(f"{ml} & {s['params'] / 1e6:.1f}M & {layers} & {lr(r['hyperparameters']['lr'])} & {lr(r['hyperparameters']['lr_lora'])} & "
                f"{s['deploy_epochs']['mean']:.0f} / {w['deploy_epochs']['mean']:.0f}\\\\")
out["hparam_rows"] = "\n".join(rows)

rows = []
for m, ml in MODELS:
    b = B[m]
    sd = np.mean([b[f"synthetic_seed{s}"]["dynamic"] for s in range(5)])
    ss = np.mean([b[f"synthetic_seed{s}"]["static"] for s in range(5)])
    rows.append(f"{ml} & {sd:.1f} & {ss:.1f} & {b['wikidata_t0']['dynamic']:.1f} & {b['wikidata_t60']['dynamic']:.1f} & {b['wikidata_t0']['static']:.1f}\\\\")
out["base_rows"] = "\n".join(rows)

# closed loop, Qwen synthetic, three alphas
q = CL["results"]["synthetic/qwen2.5-0.5b"]
names = [("MDP-optimal, measured menu", "MDP-optimal (cost per day)"),
         ("MDP-optimal, no-op/full only", "MDP-optimal without LoRA (no-op/full only)"),
         ("Closed-form threshold (12)", "Closed-form threshold \\eqref{eq:sqrt}"),
         ("Calendar, square-root period", "Calendar, square-root period (no tuning)"),
         ("Calendar, weekly", "Calendar, weekly"), ("Calendar, monthly", "Calendar, monthly"), ("Calendar, quarterly", "Calendar, quarterly"),
         ("Calendar, best period", "Periodic, tuned (CARA-P)~\\cite{Mahadevan2023}"),
         ("CARA-T, tuned threshold", "Staleness threshold, tuned (CARA-T)~\\cite{Mahadevan2023}"),
         ("CARA-CT, tuned cumulative threshold", "Cumulative staleness, tuned (CARA-CT)~\\cite{Mahadevan2023}"),
         ("Rent-or-buy, untuned", "Cumulative staleness cost = action cost (untuned)"),
         ("Drift alarm, best trigger", "Drift alarm, tuned"),
         ("CARA-T as published (full fine-tune only)", "CARA-T with full fine-tuning only, as published"),
         ("Threshold structure, value x0.5", "Optimal action, threshold at half its optimal value"),
         ("Threshold structure, value x2", "Optimal action, threshold at twice its optimal value")]
rows = []
for key, label in names:
    cells = []
    for a in ("1.0", "3.0", "10.0"):
        r = q[a]["policies"][key]
        if key.startswith("MDP-optimal, measured"):
            cells.append(f"{r['mean']:.1f}")
        else:
            e = r["excess_pct"]
            extra = f" ({q[a]['T_best']} days)" if key == "Calendar, best period" else (
                f" ({round(q[a]['T_sqrt_rule'])} days)" if key == "Calendar, square-root period" else "")
            cells.append((f"{e:.1f}" if e >= 0.05 else ("0.0" if e > -0.05 else f"$-${-e:.1f}")) + extra)
    rows.append(f"{label} & " + " & ".join(cells) + "\\\\")
out["closedloop_rows"] = "\n".join(rows)

# all configurations at alpha = 3
TUNED = ("Calendar, best period", "CARA-T, tuned threshold", "CARA-CT, tuned cumulative threshold", "Drift alarm, best trigger")
rows = []
for w, wl in WORLDS:
    for i, (m, ml) in enumerate(MODELS):
        r = CL["results"][f"{w}/{m}"]["3.0"]
        P = r["policies"]
        menu = {"lora": "LoRA", "full": "full"}
        used = "/".join(menu[a] for a in r["actions_used"] if a in menu)
        cal = [k for k in P if k.startswith("Calendar, ") and k not in ("Calendar, best period", "Calendar, square-root period")]
        cal_rng = f"{min(P[k]['excess_pct'] for k in cal):.0f}--{max(P[k]['excess_pct'] for k in cal):.0f}"
        f = lambda e: f"{e:.1f}" if e >= 0.05 else ("0.0" if e > -0.05 else f"$-${-e:.1f}")
        tuned = [P[k]["excess_pct"] for k in TUNED]
        rows.append(f"{wl if i == 0 else ''} & {ml} & {used} & {P['MDP-optimal, measured menu']['mean']:.1f} & "
                    f"{f(P['Closed-form threshold (12)']['excess_pct'])} & {f(P['Calendar, square-root period']['excess_pct'])} & "
                    f"{f(min(tuned))} to {f(max(tuned))} & {f(P['Rent-or-buy, untuned']['excess_pct'])} & "
                    f"{f(P['CARA-T as published (full fine-tune only)']['excess_pct'])} & "
                    f"{f(P['Threshold structure, value x0.5']['excess_pct'])} / {f(P['Threshold structure, value x2']['excess_pct'])} & {cal_rng}\\\\")
    if w == "synthetic":
        rows.append("\\midrule")
out["allconfig_rows"] = "\n".join(rows)
json.dump(out, open(HERE / "case_tables.json", "w"), indent=1)
for k, v in out.items():
    print(f"%% {k}\n{v}\n")

# measured inputs: drift decomposition (first changes of each fact) and mechanism effectiveness (pooled, bootstrap CI)
I = json.load(open(HERE / "experiments/results/identifiability.json"))["summary"]
rng = np.random.default_rng(0)


def rho_of(rs, mech):
    floor = np.mean([x["total_after"] for r in rs for x in r["mechanisms"]["full"]])
    b = np.mean([x["total_before"] for r in rs for x in r["mechanisms"][mech]])
    a = np.mean([x["total_after"] for r in rs for x in r["mechanisms"][mech]])
    return min((b - a) / max(b - floor, 1e-9), 1.0)


def iv(d, f=3):
    s = lambda v: f"$-${-v:.{f}f}" if v < 0 else f"{v:.{f}f}"
    return f"{s(d['mean'])} ({s(d['lo'])}, {s(d['hi'])})"


rows = []
for w, wl in WORLDS:
    for i, (m, ml) in enumerate(MODELS):
        s = I[f"{w}/{m}/first"]
        rs = [json.load(open(f)) for f in sorted((HERE / "experiments/results").glob(f"{w}_{m}_seed[0-9].json"))]
        cells = []
        for mech in ("edit", "lora"):
            bs = [rho_of([rs[j] for j in rng.integers(0, len(rs), len(rs))], mech) for _ in range(2000)]
            cells.append(iv({"mean": rho_of(rs, mech), "lo": float(np.percentile(bs, 2.5)), "hi": float(np.percentile(bs, 97.5))}, 2))
        rows.append(f"{wl if i == 0 else ''} & {ml} & {s['lambda']['mean']:.2f} & {iv(s['mu_M'])} & {iv(s['eta'])} & "
                    f"{s['gamma_implied']['mean']:.3f} / {s['gamma_ols']['mean']:.3f} & {cells[0]} & {cells[1]}\\\\")
    if w == "synthetic":
        rows.append("\\midrule")
out["inputs_rows"] = "\n".join(rows)
json.dump(out, open(HERE / "case_tables.json", "w"), indent=1)
print("%% inputs_rows\n" + out["inputs_rows"])

# additivity: action used and loss of the w = 1 policy when forgetting is weighted by w
A = CL["additivity"]
rows = []
for w, wl in WORLDS:
    for i, (m, ml) in enumerate(MODELS):
        r = A[f"{w}/{m}"]
        cells = []
        for wt in ("0.0", "0.5", "2.0", "4.0"):
            x = r[wt]
            act = "/".join({"lora": "LoRA", "full": "full", "edit": "edit"}[a] for a in x["actions"]) or "none"
            cells.append(f"{act}, {max(x['loss_pct'], 0.0):.1f}")
        rows.append(f"{wl if i == 0 else ''} & {ml} & " + "/".join({"lora": "LoRA", "full": "full", "edit": "edit"}[a] for a in r["1.0"]["actions"]) + " & " + " & ".join(cells) + "\\\\")
    if w == "synthetic":
        rows.append("\\midrule")
out["additivity_rows"] = "\n".join(rows)
json.dump(out, open(HERE / "case_tables.json", "w"), indent=1)
print("%% additivity_rows\n" + out["additivity_rows"])
