"""Figure 1: structure of the model."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(9.5, 5.2)); ax.set_xlim(0, 10); ax.set_ylim(-0.25, 5.4); ax.axis("off")

def box(x, y, w, h, title, sub, fc="#ffffff", ec="#333"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec, lw=1.1))
    ax.text(x + w / 2, y + h * 0.68, title, ha="center", va="center", fontsize=10.5, weight="bold")
    ax.text(x + w / 2, y + h * 0.3, sub, ha="center", va="center", fontsize=8.5, color="#333")

def arrow(p, q, label="", rad=0.0, color="#333", ls="-", off=(0, 0)):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=13, lw=1.2, color=color,
                                 connectionstyle=f"arc3,rad={rad}", linestyle=ls, shrinkA=2, shrinkB=2))
    if label:
        ax.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], label, ha="center", va="center",
                fontsize=8.3, color=color, bbox=dict(fc="white", ec="none", pad=1.0))

ORANGE, BLUE = "#b4561f", "#1f6fb4"
box(0.2, 0.35, 2.5, 1.05, "Task tacitness  θ", "share of unwritten requirements")
box(0.2, 2.15, 2.5, 1.05, "Test coverage  a", "share of tacit requirements\nenforced by automated checks", fc="#eaf2fb", ec=BLUE)
box(3.95, 0.35, 2.5, 1.05, "AI agent", "saving G on routine work;\ncheap iteration (m ≈ 0)")
box(3.9, 2.15, 2.6, 1.05, "Delegation  s", "which tasks, and how many:\nΔV(θ) = G − Λ(a, K)·θ")
box(3.9, 4.1, 2.6, 1.05, "Review burden  Φ(K)", "review time per requirement\nand defects that escape")
box(7.2, 2.15, 2.7, 1.05, "Knowledge  K", "built by hands-on work and by\nreviewing what tests do not check", fc="#fbefe7", ec=ORANGE)

arrow((2.7, 1.3), (3.9, 2.25), "orders tasks", off=(-0.2, 0.15))
arrow((2.7, 2.68), (3.9, 2.68), "lowers Λ", off=(0, 0.17))
arrow((5.2, 1.4), (5.2, 2.15), "G, m", off=(0.35, 0))
arrow((6.5, 2.68), (7.2, 2.68), "less\npractice", color=ORANGE, off=(0, -0.4))
arrow((8.4, 3.2), (6.5, 4.5), "lower K\nraises Φ", color=ORANGE, rad=0.25, off=(0.75, 0.25))
arrow((5.2, 4.1), (5.2, 3.2), "raises Λ", color=ORANGE, off=(0.45, 0))
arrow((3.9, 4.6), (1.45, 3.2), "raises the return to\ncoverage (ratchet)", color=ORANGE, rad=0.25, off=(-0.75, 0.25))
ax.text(5.0, -0.15, "Short-horizon organizations choose (a, s) ignoring the effect on K; long-horizon organizations price it at ω = ϱgV′(K′).",
        ha="center", fontsize=8.3, style="italic", color="#444")
fig.savefig("results/fig1_structure.png", dpi=220, bbox_inches="tight")
