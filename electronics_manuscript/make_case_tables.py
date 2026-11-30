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


def pm(d, f=2):
    m = f"{d['mean']:.{f}f}"
    return (f"$-${m[1:]}" if m.startswith("-") else m) + f" $\\pm$ {d['sd']:.{f}f}"


def sgn(d, f=1):
    return f"{d['mean']:+.{f}f} $\\pm$ {d['sd']:.{f}f}".replace("+", "$+$").replace("-", "$-$", 1) if d["mean"] < 0 else \
        f"{d['mean']:+.{f}f} $\\pm$ {d['sd']:.{f}f}".replace("+", "$+$", 1)


out = {}
rows = []
for w, wl in WORLDS:
    for i, (m, ml) in enumerate(MODELS):
        s = S[f"{w}/{m}"]
        ci = s["absorbed_share"]["ci95"]
        rows.append(f"{wl if i == 0 else ''} & {ml} & {s['deploy_min_accuracy']['mean']:.1f} & {pm(s['slope_no_retrieval'], 3)} & "
                    f"{s['r2_no_retrieval']['mean']:.3f} & {pm(s['slope_retrieval'], 3)} & {s['absorbed_share']['mean']:.2f} [{ci[0]:.2f}, {ci[1]:.2f}]\\\\")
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
            rows.append(f"{lead} & {kl} & {pm(v['error_removed'], 1)} & {sgn(v['retention_change'])} & {c5} & {c6}\\\\")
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
names = [("MDP-optimal, measured menu", "MDP-optimal (cost per day)"), ("MDP-optimal, no-op/full only", "MDP-optimal without LoRA (no-op/full only)"),
         ("Closed-form threshold (12)", "Closed-form threshold \\eqref{eq:sqrt}"), ("Calendar, weekly", "Calendar, weekly"),
         ("Calendar, monthly", "Calendar, monthly"), ("Calendar, quarterly", "Calendar, quarterly"),
         ("Calendar, best period", "Calendar, best period"), ("Drift alarm, best trigger", "Drift alarm, best trigger")]
rows = []
for key, label in names:
    cells = []
    for a in ("1.0", "3.0", "10.0"):
        r = q[a]["policies"][key]
        if key.startswith("MDP-optimal, measured"):
            cells.append(f"{r['mean']:.1f}")
        else:
            e = r["excess_pct"]
            extra = f" ({q[a]['T_best']} days)" if key == "Calendar, best period" else (f" ($k={q[a]['k_best']}$)" if key.startswith("Drift") else "")
            cells.append((f"{e:.1f}" if e >= 0.05 else ("0.0" if e > -0.05 else f"$-${-e:.1f}")) + extra)
    rows.append(f"{label} & " + " & ".join(cells) + "\\\\")
out["closedloop_rows"] = "\n".join(rows)

# all configurations at alpha = 3
rows = []
for w, wl in WORLDS:
    for i, (m, ml) in enumerate(MODELS):
        r = CL["results"][f"{w}/{m}"]["3.0"]
        P = r["policies"]
        menu = {"lora": "LoRA", "full": "full"}
        used = "/".join(menu[a] for a in r["actions_used"] if a in menu)
        cal = [k for k in P if k.startswith("Calendar, ") and "best" not in k]
        cal_rng = f"{min(P[k]['excess_pct'] for k in cal):.0f}--{max(P[k]['excess_pct'] for k in cal):.0f}"
        f = lambda e: f"{e:.1f}" if e >= 0.05 else ("0.0" if e > -0.05 else f"$-${-e:.1f}")
        rows.append(f"{wl if i == 0 else ''} & {ml} & {used} & {P['MDP-optimal, measured menu']['mean']:.1f} & "
                    f"{f(P['MDP-optimal, no-op/full only']['excess_pct'])} & {f(P['Closed-form threshold (12)']['excess_pct'])} & "
                    f"{f(P['Calendar, best period']['excess_pct'])} & {cal_rng}\\\\")
    if w == "synthetic":
        rows.append("\\midrule")
out["allconfig_rows"] = "\n".join(rows)
json.dump(out, open(HERE / "case_tables.json", "w"), indent=1)
for k, v in out.items():
    print(f"%% {k}\n{v}\n")
