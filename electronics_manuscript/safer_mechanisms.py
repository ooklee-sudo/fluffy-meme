"""Section 5.5 with all three attributes varying (reviewer): effectiveness rho, cost c and forgetting G.

Under the mean-path approximation, the optimal interval and cost rate of a mechanism are (18)
    T* = sqrt(2 rho (c + beta G) / (alpha gamma (2 - rho))),  J* = sqrt(2 alpha gamma (c + beta G)(2 - rho)/rho) + alpha G / rho,
so that d ln T* = 1/2 [ 2 d rho / (rho (2 - rho)) + (dc + beta dG) / (c + beta G) ].
For every measured configuration, the measured LoRA and full fine-tune profiles (Table 10: rho, cost under (5), and
forgetting G = increase in retention-suite error in total-error units, floored at 0) are substituted, with
gamma = measured staleness growth in total-error units and alpha = 3, for beta = 0 and beta = 100 cost units per pp.

Usage: python3 safer_mechanisms.py  (writes results_safer_mechanisms.json)
"""
import json
import math

import numpy as np

import closed_loop as C

ALPHA = 3.0


def tj(rho, c, G, gamma, beta):
    T = math.sqrt(2 * rho * (c + beta * G) / (ALPHA * gamma * (2 - rho)))
    J = math.sqrt(2 * ALPHA * gamma * (c + beta * G) * (2 - rho) / rho) + ALPHA * G / rho
    return T, J


def main():
    S = json.load(open(C.RES / "summary.json"))
    out = {}
    for world in ("synthetic", "wikidata"):
        for model in ("pythia-70m", "pythia-160m", "pythia-410m", "qwen2.5-0.5b"):
            p = C.calibrate(world, model)
            share_s = 1 - p["slope"] / p["slope_dyn"]
            row = {}
            for mech in ("lora", "full"):
                rho = 1.0 if mech == "full" else p["rho"]["lora"]
                G = max(0.0, S[f"{world}/{model}"]["mechanisms"][mech]["retention_change"]["mean"] * share_s)
                c = p["cost"][mech]
                row[mech] = {"rho": rho, "cost": c, "G": G}
                for beta in (0.0, 100.0):
                    if rho > 0.05:
                        T, J = tj(rho, c, G, p["slope"], beta)
                        row[mech][f"beta={beta:g}"] = {"T": T, "J": J}
            # decomposition of ln T*(LoRA) - ln T*(full) into effectiveness, cost and forgetting terms (beta = 100)
            l, f, b = row["lora"], row["full"], 100.0
            if l["rho"] > 0.05:
                row["dlnT"] = {"effectiveness": 0.5 * (math.log(l["rho"] / (2 - l["rho"])) - math.log(f["rho"] / (2 - f["rho"]))),
                               "cost": 0.5 * (math.log(l["cost"]) - math.log(f["cost"])),
                               "forgetting": 0.5 * (math.log(l["cost"] + b * l["G"]) - math.log(l["cost"]) - math.log(f["cost"] + b * f["G"]) + math.log(f["cost"]))}
                row["preferred_mean_path"] = "lora" if l["beta=100"]["J"] < f["beta=100"]["J"] else "full"
                print("   dlnT", {k: round(v, 3) for k, v in row["dlnT"].items()}, "preferred", row["preferred_mean_path"])
            else:
                row["preferred_mean_path"] = "full"
            out[f"{world}/{model}"] = row
            l, f = row["lora"], row["full"]
            print(f"{world}/{model}: LoRA rho {l['rho']:.2f} c {l['cost']:.0f} G {l['G']:.2f} | full c 1000 G {f['G']:.2f} | "
                  + " | ".join(f"beta {b}: T lora {l.get(f'beta={b}', {}).get('T', float('nan')):.1f} full {f[f'beta={b}']['T']:.1f}; "
                               f"J lora {l.get(f'beta={b}', {}).get('J', float('nan')):.1f} full {f[f'beta={b}']['J']:.1f}" for b in (0, 100)))
    json.dump(out, open("results_safer_mechanisms.json", "w"), indent=1)


if __name__ == "__main__":
    main()
