"""Calibration of the labeling model with public market data (prices, streams, catalog, disclosure).

All inputs are public figures as of late 2026; see README for sources. Public data deliver
proxies, not estimates: pi is borrowed from a disclosure experiment in advertising, gamma is bounded
from aggregate catalog/stream growth. Run: python calibration.py
"""
import numpy as np
from scipy.optimize import brentq
from binary import solve
from recommender import limit_gain

# ---------- 1. Prices -> entry cost relative to per-stream payout ----------
SUNO_PRO_MONTH = 10.0          # USD, monthly billing (about 8 billed annually)
SUNO_CREDITS = 2500; CREDITS_PER_SONG = 5
SUNO_DOWNLOADS = 20            # Pro download cap per month from 3 Sep 2026
RHO = {"low": 0.003, "mid": 0.004, "high": 0.005}   # USD per stream (third-party estimates)
THRESHOLD = 1000               # Spotify: streams per 12 months before a track earns royalties
STREAMS_2025 = 5.1e12          # global on-demand audio streams, 2025 (Luminate)
CATALOG = {2024: 202e6, 2025: 253e6}
STREAMS_GROWTH = 0.096         # 2025 on-demand audio streams growth

cost_gen = SUNO_PRO_MONTH/(SUNO_CREDITS/CREDITS_PER_SONG)    # per generated song
cost_rel = SUNO_PRO_MONTH/SUNO_DOWNLOADS                     # per downloadable (releasable) song

def section1():
    print("1. Entry cost vs payout")
    print(f"   generation cost per song      ${cost_gen:.3f}")
    print(f"   cost per releasable song      ${cost_rel:.3f} (20-download cap)")
    for c, lab in [(cost_gen, "generation"), (cost_rel, "releasable")]:
        be = {k: c/v for k, v in RHO.items()}
        print(f"   break-even streams ({lab}): " + ", ".join(f"{k} {v:.0f}" for k, v in be.items()))
    for c, lab in [(cost_gen, "generation"), (cost_rel, "releasable")]:
        print(f"   model F = break-even/total streams ({lab}): {c/RHO['mid']/STREAMS_2025:.1e}")
    print(f"   royalty threshold as share of streams: {THRESHOLD/STREAMS_2025:.1e}")
    print(f"   average streams per catalog track: {STREAMS_2025/CATALOG[2025]:,.0f}")
    print(f"   tracks a homogeneous free-entry model would support (1/F): {STREAMS_2025*RHO['mid']/cost_gen:.1e}"
          f" vs catalog {CATALOG[2025]:.2e}")

# ---------- 2. pi from disclosure experiment ----------
CTR_DROP = 0.315               # Ghose et al. (2025): disclosure lowers CTR of AI ads by 31.5%
PI_HI = -np.log(1-CTR_DROP)    # small-share logit: P1/P0 = exp(-pi)
PI_GRID = [0.10, 0.20, PI_HI]  # lower values reflect ~zero penalty among young listeners (Lane et al.)

# ---------- 3. gamma bounds from aggregate growth ----------
def gamma_naive(user_growth=0.0, inside_share=0.0):
    """d ln(streams/user) = (1-gamma)(1-S) d ln N  under homogeneous appeal."""
    gN = np.log(CATALOG[2025]/CATALOG[2024])
    gS = np.log(1+STREAMS_GROWTH) - np.log(1+user_growth)
    return 1 - gS/((1-inside_share)*gN)

def qstar(pi, k):
    """Labels raise limit welfare iff recommender precision q < q* (Prop 6)."""
    f = lambda q: limit_gain(pi, q, k)
    if f(1e-6) <= 0: return 0.0
    if f(1-1e-6) >= 0: return 1.0
    return brentq(f, 1e-6, 1-1e-6)

def main():
    section1()
    print("\n2. Label premium")
    print(f"   pi from 31.5% CTR drop = {PI_HI:.3f}; e^pi = {np.exp(PI_HI):.3f}")
    print("\n3. Congestion elasticity (naive aggregate)")
    print(f"   catalog growth (log) {np.log(CATALOG[2025]/CATALOG[2024]):.3f}, streams growth (log) {np.log(1+STREAMS_GROWTH):.4f}")
    for ug in [0.0, 0.05, 0.10]:
        print(f"   user growth {ug:.0%}: gamma = {gamma_naive(ug):.2f}")
    print("\n4. Implied thresholds")
    print("   pi     gamma*   e^pi   q*(k=1)  q*(k=5)  q*(k=20)")
    for p in PI_GRID:
        print(f"   {p:.3f}  {p/np.expm1(p):.3f}   {np.exp(p):.3f}  {qstar(p,1):.3f}    {qstar(p,5):.3f}    {qstar(p,20):.3f}")
    print("\n5. Welfare effect of a label (W1-W0) as F falls toward market values, pi = %.3f" % PI_HI)
    gams = [0.59, PI_HI/np.expm1(PI_HI), 0.95]
    print("   F        " + "  ".join(f"g={g:.2f}" for g in gams) + "   human revenue ratio (g=0.59)")
    for F in [1e-3, 1e-5, 1e-7, 1e-9, 1e-11, 1e-12]:
        row = []
        for g in gams:
            s0, s1 = solve(0, F, PI_HI, g), solve(1, F, PI_HI, g)
            row.append(s1["W"]-s0["W"])
        s0, s1 = solve(0, F, PI_HI, 0.59), solve(1, F, PI_HI, 0.59)
        print(f"   {F:.0e}  " + "  ".join(f"{v:+.1e}" for v in row) + f"   {s1['HR']/s0['HR']:.3f}")

if __name__ == "__main__":
    main()
