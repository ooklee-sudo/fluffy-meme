"""Numbers added in the revision (reviewer comments 2, 3 and 5).

1. Partial effectiveness (Section 5.5): a mechanism that removes a fraction rho of the
   degradation each time it is applied. Mean-path renewal analysis gives
       T*(rho) = sqrt(2 rho (c + beta G) / (alpha gamma (2 - rho)))
       J*(rho) = sqrt(2 alpha gamma (c + beta G) (2 - rho) / rho) + alpha G / rho,
   which reduces to (17) at rho = 1. We find the effectiveness rho below which a
   forgetting-free mechanism (G = 0) loses to a full retrain with forgetting G_A > 0.
2. Uncertainty of the retrieval-absorbed share phi/gamma in the case study (Section 8.4),
   from the reported OLS slopes and R^2 (n = 21 points), and its effect on condition (24).
3. Forward-inclusive cost (5) of the case-study mechanisms on Pythia-70M, from the
   trainable-parameter costs (6) reported in the table: c5 = c6 (p + p_b + N) / (3 N).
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

# ---------------------------------------------------------------- 2. CI of phi/gamma
n = 21
b1, r2_1 = 0.519, 0.987          # no retrieval
b2, r2_2 = 0.202, 0.985          # daily retrieval refresh


def se_slope(b, r2):
    t = math.sqrt(r2) * math.sqrt((n - 2) / (1 - r2))
    return b / t


s1, s2 = se_slope(b1, r2_1), se_slope(b2, r2_2)
share = 1 - b2 / b1
se_share = (b2 / b1) * math.sqrt((s1 / b1) ** 2 + (s2 / b2) ** 2)   # delta method, independent fits
t975 = 2.093                                                          # t quantile, 19 df
lo, hi = share - t975 * se_share, share + t975 * se_share
print("\n== Retrieval-absorbed share")
print(f"slope SEs: {s1:.4f}, {s2:.4f}; share = {share:.3f}, SE = {se_share:.4f}, 95% CI [{lo:.3f}, {hi:.3f}]")
f = lambda x: 1 - math.sqrt(1 - x)                                   # factor in condition (24)
print(f"factor 1 - sqrt(1 - phi/gamma): {f(lo):.3f} (low)  {f(share):.3f} (point)  {f(hi):.3f} (high)")
print(f"break-even upkeep relative to point estimate: {f(lo)/f(share):.3f} .. {f(hi)/f(share):.3f}")
print(f"interval-length factor 1/sqrt(1 - phi/gamma): {1/math.sqrt(1-lo):.2f} .. {1/math.sqrt(1-hi):.2f}")

# ---------------------------------------------------------------- 3. cost accounting (5) vs (6)
d_model, d_ff, layers, vocab = 512, 2048, 6, 50304
attn = d_model * 3 * d_model + 3 * d_model + d_model * d_model + d_model
mlp = d_model * d_ff + d_ff + d_ff * d_model + d_model
ln = 4 * d_model
layer = attn + mlp + ln
emb = vocab * d_model
p = 2 * emb + layers * layer + 2 * d_model
print("\n== Pythia-70M parameter count:", p, "(non-embedding", layers * layer + 2 * d_model, ")")


def c5_from_c6(c6, N, p_b):
    return c6 * (p + p_b + N) / (3 * N)


# localized edit: MLP block of one layer; back-propagation reaches it from the output head
N_edit = mlp
pb_last = emb + 2 * d_model + mlp                    # edited layer is the last one
pb_first = emb + 2 * d_model + (layers - 1) * layer + mlp   # edited layer is the first one
e_lo, e_hi = c5_from_c6(14.0, N_edit, pb_last), c5_from_c6(14.0, N_edit, pb_first)
print(f"edit: N={N_edit}, cost (5) between {e_lo:.0f} (last layer) and {e_hi:.0f} (first layer); (6) = 14.0")
# LoRA rank 16 in all layers; back-propagation reaches the first layer
r = 16
lora_attn = layers * (r * (d_model + 3 * d_model) + r * (d_model + d_model))
lora_all = lora_attn + layers * (r * (d_model + d_ff) + r * (d_ff + d_model))
pb_lora = emb + 2 * d_model + layers * layer
for name, N in (("attention projections", lora_attn), ("attention + MLP", lora_all)):
    print(f"LoRA on {name}: N={N}, cost (5) = {c5_from_c6(2.6, N, pb_lora):.0f}; (6) = 2.6")
for name, cost, red in (("edit (low)", e_lo, 3.6), ("edit (high)", e_hi, 3.6), ("full", 1000, 11.7)):
    print(f"error removed per 1000 cost units under (5), {name}: {1000*red/cost:.1f} pp")
print(f"under (6): edit {1000*3.6/14.0:.0f} pp, full {11.7:.1f} pp per 1000 units")
