"""Structural calibration with estimates from prior studies (main text Sections 3.7 and 4.10).

Moments used
  Spotify, Jan-May 2026 (Wu et al. 2026b, Table II and Section V-D): share of AI and human tracks
    reaching 1k, 100k and 10M plays; AI tracks earned about 0.3% of royalties ($13.4M over five months);
    1,632 AI tracks (0.27% of the AI sample) earned more than $1,000; AI was >40% of weekly new releases
    in Nov 2025 (202,046 AI vs 238,646 human).
  Freelance markets: writing earnings -5.2% after ChatGPT (Hui et al. 2024); job posts -21% for
    writing/coding and -17% for image work (Demirci et al. 2025).
Run: python structural.py
"""
import numpy as np
from scipy.stats import norm
from scipy.integrate import quad

T = np.array([1e3, 1e5, 1e7])
P = {"human": np.array([0.105, 0.010, 0.0002]), "AI": np.array([0.047, 0.001, 0.000002])}

def fit_lognormal(p):
    """ln plays ~ N(m, s^2): z = (ln t - m)/s, OLS of z on ln t."""
    z = norm.isf(p); x = np.log(T)
    b, a = np.polyfit(x, z, 1)     # z = a + b ln t
    s = 1/b; m = -a*s
    return m, s, np.max(np.abs(z - (a+b*x)))

def eligible_streams(m, s, thr=1000):
    """E[plays * 1{plays >= thr}] for lognormal plays."""
    return np.exp(m + s*s/2) * norm.sf((np.log(thr) - m - s*s)/s)

def main():
    print("A. Appeal distributions fitted to play-count thresholds (Jan-May 2026)")
    fit = {}
    for k, p in P.items():
        m, s, err = fit_lognormal(p); fit[k] = (m, s)
        print(f"   {k:5s}: median plays {np.exp(m):8.2f}, sd of log plays {s:.2f}, max probit residual {err:.3f}")
    dm = fit["AI"][0] - fit["human"][0]
    print(f"   gap in median log appeal (AI - human): {dm:.2f}  -> median AI track has {np.exp(dm):.3f} of human appeal")
    print(f"   label adds pi = 0.38 to the gap, i.e. {dm-0.378:.2f}")
    print("\nB. Free-entry check with the royalty threshold")
    for k in ["AI", "human"]:
        m, s = fit[k]; e5 = eligible_streams(m, s); print(f"   {k:5s}: expected royalty-eligible plays per track, 5 months {e5:,.0f}; per year {e5*12/5:,.0f}")
    n_ai = 1632/0.0027; rev_ai = 13.4e6/n_ai
    print(f"   Wu et al. royalties: {n_ai:,.0f} AI tracks, mean ${rev_ai:.1f} per track over 5 months, ${rev_ai*12/5:.0f} per year")
    for c, lab in [(0.02, "generation"), (0.50, "releasable")]:
        print(f"   ratio of mean annual revenue to cost ({lab} ${c:.2f}): {rev_ai*12/5/c:,.0f}x")
    print(f"   AI share of new releases, Nov 2025: {202046/(202046+238646):.3f}; AI share of royalties: 0.003")
    print("\nC. Freelance markets and Proposition 7: omega = (sigma - eps)/(sigma - 1) = ln(E_H'/E_H)/ln(s_H)")
    print("   s_A    omega(writing posts -21%)  omega(image posts -17%)  omega(writing earnings -5.2%)")
    for sA in [0.2, 0.3, 0.5]:
        k = lambda d: np.log(1+d)/np.log(1-sA)
        print(f"   {sA:.1f}    {k(-0.21):.2f}                      {k(-0.17):.2f}                     {k(-0.052):.2f}")
    print("   implied eps for sigma = 3, 5, 10 (s_A = 0.3, writing posts):",
          ", ".join(f"{s0}: {s0 - np.log(0.79)/np.log(0.7)*(s0-1):.2f}" for s0 in [3, 5, 10]))

if __name__ == "__main__":
    main()
