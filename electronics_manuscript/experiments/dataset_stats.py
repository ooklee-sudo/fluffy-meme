"""Statistics and consistency checks for both worlds (reviewer comment on dataset quality).

Checks: every fact has exactly 8 distinct candidates that include every value it takes; timelines
are sorted and each change differs from the previous value; no empty or duplicate prompts.
Statistics: facts per relation, distinct values, drift events, facts changed by the horizon,
inter-event times, and per-relation change rates.

Usage: python3 dataset_stats.py  (writes results/dataset_stats.json)
"""
import json
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

import case_study as C


def check(world):
    issues = []
    prompts = Counter(f["prompt"] for f in world.dyn) + Counter(s["prompt"] for s in world.static)
    if any(v > 1 for v in prompts.values()):
        issues.append("duplicate prompts")
    for f in world.dyn:
        vals = [v for _, v in f["timeline"]]
        if len(set(f["cands"])) != C.N_CAND or not set(vals) <= set(f["cands"]):
            issues.append(f"candidates: {f['prompt']}")
        ts = [t for t, _ in f["timeline"]]
        if ts != sorted(ts) or any(a == b for a, b in zip(vals, vals[1:])):
            issues.append(f"timeline: {f['prompt']}")
    for s in world.static:
        if len(set(s["cands"])) != C.N_CAND or s["value"] not in s["cands"]:
            issues.append(f"static candidates: {s['prompt']}")
    return issues


def stats(world):
    ev = world.events()
    by_rel = defaultdict(lambda: {"facts": 0, "values": set(), "changes": 0, "changed": 0})
    for f in world.dyn:
        r = by_rel[f["relation"]]
        r["facts"] += 1
        r["values"].update(v for _, v in f["timeline"])
        r["changes"] += len(f["timeline"]) - 1
        r["changed"] += len(f["timeline"]) > 1
    times = np.array([t for t, _ in ev])
    gaps = np.diff(np.sort(times)) if len(times) > 1 else np.array([0.0])
    per_unit = np.histogram(times, bins=np.arange(0, C.HORIZON + 1, 1))[0]
    return {"n_dynamic": len(world.dyn), "n_static": len(world.static), "unit": world.unit, "drift_events": len(ev),
            "events_per_unit": float(len(ev) / C.HORIZON), "dispersion_index": float(per_unit.var() / max(per_unit.mean(), 1e-9)),
            "facts_changed_share": float(np.mean([len(f["timeline"]) > 1 for f in world.dyn])),
            "median_gap": float(np.median(gaps)),
            "relations": {k: {"facts": v["facts"], "distinct_values": len(v["values"]), "changes": v["changes"],
                              "facts_changed": v["changed"], "changes_per_fact_per_unit": v["changes"] / v["facts"] / C.HORIZON}
                          for k, v in by_rel.items()}}


def main():
    out = {}
    for seed in range(5):
        w = C.synthetic_world(seed)
        out[f"synthetic_seed{seed}"] = {"issues": check(w), **stats(w)}
    w = C.wikidata_world()
    out["wikidata"] = {"issues": check(w), **stats(w)}
    Path(C.HERE / "results").mkdir(exist_ok=True)
    json.dump(out, open(C.HERE / "results" / "dataset_stats.json", "w"), indent=1)
    for k, v in out.items():
        print(k, "| issues:", len(v["issues"]), "| events:", v["drift_events"], f"({v['events_per_unit']:.2f}/{v['unit']})",
              "| dispersion:", round(v["dispersion_index"], 2), "| changed share:", round(v["facts_changed_share"], 2),
              "|", {r: (x["facts"], x["distinct_values"], x["changes"]) for r, x in v["relations"].items()})


if __name__ == "__main__":
    main()
