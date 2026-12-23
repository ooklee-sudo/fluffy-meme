"""Regenerate Figures 2, 3 and 4 of the revised manuscript (model-based figures).

Fig. 2: change in firm surplus when R rises from 0.5 to 0.7 (monopoly best response).
Fig. 3: equilibrium intensity vs R, monopoly and symmetric duopoly (H = 10).
Fig. 4: logit probability of choosing the frontier provider in the H = 20 asymmetric example.
Baseline: uniform U[0,40], rho = 0.10, C_N = 1, b = 7, psi = 6, c = 2, theta = 0.5, n = 1.
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(__file__))
import grid_monopoly as g

OUT = os.path.join(os.path.dirname(__file__), "..", "figures")
rho, b, psi, c, theta, CN = 0.10, 7.0, 6.0, 2.0, 0.5, 1.0
U = g.make_dists()[0]
plt.rcParams.update({"font.family": "serif", "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False})
NAVY, ORANGE = "#1f3b5b", "#b5581c"


def burden_v(mu, v, R):
    return np.minimum((1 - R) * v * mu / (rho * (rho + mu)), mu * CN / rho)


def surplus(mu, v, R):
    return b * mu - burden_v(mu, v, R)


def mu_V(R):
    return g.solve(dict(rho=rho, b=b, psi=psi, c=c, R=R), theta, U)[0]


def Es_mu(mu, R, h=1e-6):
    return b - (g.expected_burden(mu + h, R, rho, U)[0] - g.expected_burden(mu - h, R, rho, U)[0]) / (2 * h)


def mu_duo(R, H=10.0):
    f = lambda m: H / (4 * m) + Es_mu(m, R) / 3 - c * m
    return brentq(f, 0.05, 10)


v = np.linspace(0, 40, 4001)

# Figure 2
m5, m7 = mu_V(0.5), mu_V(0.7)
d = surplus(m7, v, 0.7) - surplus(m5, v, 0.5)
fig, ax = plt.subplots(figsize=(6.0, 3.2))
ax.fill_between(v, 0, d, where=d >= 0, color="#cfe0cc", label="Net gain")
ax.fill_between(v, 0, d, where=d < 0, color="#efcccc", label="Net loss")
ax.plot(v, d, color=NAVY, lw=1.8)
ax.axhline(0, color="grey", lw=0.8)
for x, ls in ((CN * (rho + m5) / 0.5, "--"), (CN * (rho + m7) / 0.3, ":")):
    ax.axvline(x, color="grey", lw=0.8, ls=ls)
ax.set_xlabel("Asset value $v$ (multiple of retraining cost)")
ax.set_ylabel("Change in firm surplus")
ax.set_xlim(0, 40)
ax.legend(frameon=False)
fig.tight_layout(); [fig.savefig(os.path.join(OUT, "Figure_2."+e), dpi=600) for e in ("png","pdf")]; plt.close(fig)
cross = v[np.argmax(d < 0)]
print(f"Fig3: mu_V 0.5->{m5:.3f}, 0.7->{m7:.3f}; loss for v >= {cross:.2f}")

# Figure 3
Rs = np.linspace(0.3, 0.8, 26)
mv = [mu_V(r) for r in Rs]
md = [mu_duo(r) for r in Rs]
fig, ax = plt.subplots(figsize=(6.0, 3.2))
ax.plot(Rs, mv, color=NAVY, lw=1.8, label=r"Monopoly $\mu_V$")
ax.plot(Rs, md, color=ORANGE, lw=1.8, label=r"Symmetric duopoly $\mu^*$ ($H=10$)")
ax.set_xlabel("Recovery rate $R$"); ax.set_ylabel("Equilibrium release intensity")
ax.legend(frameon=False)
fig.tight_layout(); [fig.savefig(os.path.join(OUT, "Figure_3."+e), dpi=600) for e in ("png","pdf")]; plt.close(fig)
print(f"Fig5: duopoly mu* at R=0.5 {mu_duo(0.5):.3f}, 0.7 {mu_duo(0.7):.3f}")

# Figure 4
eta = 10.0
ds = surplus(2.50, v, 0.96) - surplus(1.38, v, 0.08) - (26.4 - 17.3)
p = 1 / (1 + np.exp(-ds / eta))
fig, ax = plt.subplots(figsize=(6.0, 3.2))
ax.plot(v, p, color=NAVY, lw=1.8)
ax.axhline(0.5, color="grey", lw=0.8, ls="--")
ax.set_ylim(0, 1); ax.set_xlim(0, 40)
ax.set_xlabel("Asset value $v$"); ax.set_ylabel("P(choose frontier provider)")
ax.annotate("mid-value firms that transfer", xy=(18, p[1800]), xytext=(8, 0.9),
            arrowprops=dict(arrowstyle="->", color="grey"))
ax.annotate("high-value firms that retrain", xy=(36, p[3600]), xytext=(24, 0.18),
            arrowprops=dict(arrowstyle="->", color="grey"))
fig.tight_layout(); [fig.savefig(os.path.join(OUT, "Figure_4."+e), dpi=600) for e in ("png","pdf")]; plt.close(fig)
print(f"Fig6: P(v=0)={p[0]:.3f}, max {p.max():.3f} at v={v[p.argmax()]:.2f}, P(40)={p[-1]:.3f}")

# Figure 5
D = g.make_dists()
def solve_mu(R, bb, th, d): return g.solve(dict(rho=rho, b=bb, psi=psi, c=c, R=R), th, d)
fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.7), gridspec_kw=dict(width_ratios=[1, 1.12]))
Rg = np.linspace(0.1, 0.85, 31)
for d, col, ls in zip(D, ["#0072B2","#E69F00","#009E73","#D55E00","#CC79A7","#000000"], ["-","--","-.",":","-","--"]):
    y = []
    for r in Rg:
        vals = g.objective(g.MU_GRID, dict(rho=rho, b=b, psi=psi, c=c, R=r), theta, d); y.append(g.MU_GRID[int(np.argmax(vals))])
    ax[0].plot(Rg, y, color=col, ls=ls, lw=1.6, label=d.name)
ax[0].set_xlabel("Recovery rate $R$"); ax[0].set_ylabel(r"Provider intensity $\mu_V$"); ax[0].legend(frameon=False, fontsize=8); ax[0].set_title("(a)", loc="left")
bs = np.linspace(2, 14, 41); Z = np.zeros((len(bs), len(Rg)))
for i, bb in enumerate(bs):
    for j, r in enumerate(Rg):
        p = dict(rho=rho, b=bb, psi=psi, c=c, R=r)
        Z[i, j] = g.MU_GRID[int(np.argmax(g.objective(g.MU_GRID, p, theta, U)))] - g.MU_GRID[int(np.argmax(g.objective(g.MU_GRID, p, 1.0, U)))]
m = 4.5
cf = ax[1].contourf(Rg, bs, np.clip(Z, -m, m), levels=np.linspace(-m, m, 19), cmap="RdBu_r")
ax[1].contour(Rg, bs, Z, levels=[0], colors="black", linewidths=1.4)
ax[1].axhline(CN / rho, color="grey", ls=":", lw=1); ax[1].text(0.11, CN / rho + .15, r"$b=C_N/\rho$", fontsize=8)
ax[1].set_xlabel("Recovery rate $R$"); ax[1].set_ylabel("Value of a unit intensity $b$"); ax[1].set_title("(b)", loc="left")
fig.colorbar(cf, ax=ax[1], label=r"$\mu_V-\mu_P$")
fig.tight_layout(); [fig.savefig(os.path.join(OUT, "Figure_5."+e), dpi=600) for e in ("png","pdf")]; plt.close(fig)
print("Fig5 max |mu_V-mu_P|", abs(Z).max())
