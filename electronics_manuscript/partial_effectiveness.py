"""Table 4 (Section 5.5): break-even effectiveness of a forgetting-free mechanism.

A mechanism that removes a fraction rho of the degradation each time it is applied has, under the mean-path
renewal analysis,
    T*(rho) = sqrt(2 rho (c + beta G) / (alpha gamma (2 - rho)))
    J*(rho) = sqrt(2 alpha gamma (c + beta G) (2 - rho) / rho) + alpha G / rho,
which reduces to (17) at rho = 1. The script finds the effectiveness rho below which a forgetting-free mechanism
(G = 0) loses to a full retrain with forgetting G_A > 0, at the same and at half the cost per application.

Usage: python3 partial_effectiveness.py
"""
import math

# ---------------------------------------------------------------- 1. partial effectiveness
def t_star(rho, c, G, alpha=1.0, gamma=0.11, beta=0.0):
    return math.sqrt(2 * rho * (c + beta * G) / (alpha * gamma * (2 - rho)))


def j_star(rho, c, G, alpha=1.0, gamma=0.11, beta=0.0):
    return math.sqrt(2 * alpha * gamma * (c + beta * G) * (2 - rho) / rho) + alpha * G / rho


def break_even_rho(c, G_A, c_B=None, **kw):
    """Smallest rho at which a G = 0 mechanism (cost c_B) is no worse than rho = 1 with forgetting G_A."""
    c_B = c if c_B is None else c_B
    target = j_star(1.0, c, G_A, **kw)
    lo, hi = 1e-6, 1.0
    if j_star(1.0, c_B, 0.0, **kw) > target:
        return None
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if j_star(mid, c_B, 0.0, **kw) > target else (lo, mid)
    return hi


print("== Partial effectiveness (c = 100, gamma = 0.11, alpha = 1, beta = 0)")
print("check rho=1 reduces to (17):", round(j_star(1, 100, 1), 4), "=", round(math.sqrt(2 * 0.11 * 100) + 1, 4))
rows = []
for G_A in (0.5, 1.0, 2.0):
    for cB_ratio in (1.0, 0.5):
        rb = break_even_rho(100, G_A, c_B=100 * cB_ratio)
        TA = t_star(1, 100, G_A)
        TB = t_star(rb, 100 * cB_ratio, 0.0)
        rows.append((G_A, cB_ratio, rb, j_star(1, 100, G_A), TA, TB))
        print(f"G_A={G_A}: c_B/c_A={cB_ratio}: break-even rho_B={rb:.3f}  J*_A={j_star(1,100,G_A):.3f}  "
              f"T*_A={TA:.1f} d  T*_B(at break-even)={TB:.1f} d")

