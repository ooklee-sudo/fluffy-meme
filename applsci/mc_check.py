"""Monte Carlo and analytic two-proportion check for Section 3.4 of the JTAER manuscript.

Each score is treated as an observed proportion out of n = 200 (the GSM* subset).
Under a pooled null of equal true rates, both arms are resampled as Binomial(n, p)/n;
the p-value is the share of replications with a gap at least as large as observed.
Usage: python mc_check.py
"""
import math

import numpy as np

N = 200
REPS = 200_000
SEED = 0
COMPARISONS = [  # (label, score A, score B), scores in percent
    ("patch: before vs. 10% math share", 28.5, 61.0),
    ("10% vs. 35% math share", 61.0, 63.5),
    ("math patch alone vs. math + format patches", 52.0, 46.5),
]


def check(a, b, rng, n=N, reps=REPS):
    a, b = a / 100, b / 100
    p = (a + b) / 2
    gap = abs(a - b)
    x = rng.binomial(n, p, reps) / n
    y = rng.binomial(n, p, reps) / n
    p_mc = float((np.abs(x - y) >= gap - 1e-9).mean())
    se = math.sqrt(2 * p * (1 - p) / n)
    p_z = math.erfc(gap / se / math.sqrt(2))
    return p_mc, p_z


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    for label, a, b in COMPARISONS:
        p_mc, p_z = check(a, b, rng)
        print(f"{label}: {a} vs {b}  Monte Carlo p = {p_mc:.4f}  analytic p = {p_z:.4g}")
