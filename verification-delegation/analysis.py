"""Produces every number reported in Sections 6-7 of the revised manuscript.

    python analysis.py            # main results  -> results/main.json, figures
    python analysis.py --random   # random-parameter robustness -> results/random.json
"""
import argparse, json, os
import numpy as np
from model import *

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)


def ss_of(p, fn, K0, T=400):
    return steady_state(simulate(fn, p, K0, T))


COARSE = {}


def full_in_long_run(p, K0, fwd):
    fn = forward_fn(p, solve_forward(p, **COARSE)) if fwd else myopic_fast_fn(p)
    return ss_of(p, fn, K0)[2] > 0.999


def threshold(base, K0, fwd, lo=200.0, hi=3000.0, it=11):
    """Largest coverage-cost parameter c_a at which the organization ends in full delegation."""
    if not full_in_long_run(replace(base, ca=lo), K0, fwd):
        return float("nan")
    for _ in range(it):
        mid = 0.5 * (lo + hi)
        if full_in_long_run(replace(base, ca=mid), K0, fwd):
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def omega_at(p, sol, K, a, s):
    Kg, V, _, _ = sol
    dV = np.gradient(V, Kg)
    Kn = float(Knext(p, K, a, s))
    return p.rho * p.g * (1 - p.ell * (1 - a)) * float(np.interp(Kn, Kg, dV))


def saturation_margin(p, K):
    """W(K): best full-delegation payoff minus best partial-delegation payoff (myopic)."""
    A = A_FINE
    L = Lam(p, A, K)
    sat = L <= p.G
    Us = np.where(sat, U(p, A, 1.0, K), -np.inf)
    s_part = np.clip(p.G / np.where(L > 0, L, 1.0), 0, 1)
    Up = np.where(~sat, U(p, A, s_part, K), -np.inf)
    return float(Us.max() - Up.max())


def main():
    res = {}
    p = P()
    res["thresholds"] = {f"K={K}": {"a_dagger": a_dagger(p, K), "a_one": a_one(p, K),
                                    "phi": phi(p, K), "Phi": Phi(p, K)} for K in (0.0, 5.0)}

    # --- 6.1 fixed coverage: delegation, knowledge, routing, omega
    rows = []
    for a in [0.0, 0.3, 0.5, 0.6, 0.65, 0.7, 0.75, 0.8, 0.9]:
        ssm = ss_of(p, myopic_fast_fn(p, a), 5.0)
        sol = solve_forward(p, a_fixed=a, nk=501, ns=401)
        ssf = ss_of(p, forward_fn(p, sol), 5.0)
        Kf, sf = ssf[0], ssf[2]
        L = float(Lam(p, a, Kf))
        rows.append(dict(a=a, K_myopic=ssm[0], s_myopic=ssm[2], K_forward=Kf, s_forward=sf,
                         gap=ssm[2] - sf, a_dagger_at_Kf=a_dagger(p, Kf), Lambda_at_Kf=L,
                         omega=omega_at(p, sol, Kf, a, sf),
                         forward_keeps_in_house="least tacit" if L < 0 else "most tacit"))
    res["fixed_coverage"] = rows

    # --- 6.2 ratchet path, c_a = 650
    q = P(ca=650)
    path = simulate(myopic_fast_fn(q), q, 5.0, 60)
    res["ratchet_path"] = [dict(t=t, K=K, a=a, s=s, W=saturation_margin(q, K)) for t, K, a, s in path[:31]]
    solq = solve_forward(q)
    res["ratchet_forward_ss"] = dict(zip(["K", "a", "s"], ss_of(q, forward_fn(q, solq), 5.0)))
    res["W_grid"] = [dict(K=K, W=saturation_margin(q, K)) for K in np.linspace(0, 5, 21)]

    # --- 6.3 regimes and hysteresis
    hyst = []
    for K0 in [0.0, 1.0, 2.5, 5.0]:
        hyst.append(dict(K0=K0, myopic=threshold(p, K0, False), forward=threshold(p, K0, True)))
    res["hysteresis"] = hyst

    # --- 6.4 learning from review
    rl = []
    for ell in [0.0, 0.25, 0.5, 1.0]:
        b = P(ell=ell)
        qq = replace(b, ca=650)
        ssm = ss_of(qq, myopic_fast_fn(qq), 5.0)
        ssf = ss_of(qq, forward_fn(qq, solve_forward(qq)), 5.0)
        rl.append(dict(ell=ell, myopic_threshold=threshold(b, 5.0, False),
                       forward_threshold=threshold(b, 5.0, True),
                       ss650_myopic=dict(zip("Kas", ssm)), ss650_forward=dict(zip("Kas", ssf))))
    res["review_learning"] = rl
    # crowding out at fixed full delegation: knowledge floor vs coverage
    res["review_floor"] = [dict(a=a, K_floor_ell_half=float(0.5 * P().g * (1 - a) / P().d))
                           for a in [0.0, 0.5, 0.8, 1.0]]

    # --- ordering check (Prop. 3) with and without review learning
    chk = []
    for ell in [0.0, 0.5]:
        for ca in [500, 650, 800, 1000]:
            qq = P(ca=ca, ell=ell)
            Kg, V, af, sf = solve_forward(qq)
            ok_a = ok_s = True
            for i, K in enumerate(Kg[::10]):
                am, sm = myopic_fast(qq, K)
                ok_a &= af[i * 10] <= am + 0.011
                ok_s &= sf[i * 10] <= sm + 0.011
            chk.append(dict(ell=ell, ca=ca, a_ordered=bool(ok_a), s_ordered=bool(ok_s)))
    res["ordering_check"] = chk

    # --- 6.5 value of AI lost to short horizons
    vl = []
    for ca, K0 in [(500, 5), (600, 5), (650, 5), (750, 5), (1000, 5), (1500, 5), (1000, 0), (1300, 0)]:
        qq = P(ca=ca)
        sol = solve_forward(qq, nk=501)
        Vf = pv_of_policy(qq, forward_fn(qq, sol), K0)
        Vm = pv_of_policy(qq, myopic_fast_fn(qq), K0)
        V0 = pv_noAI(qq, K0)
        gain = Vf - V0
        vl.append(dict(ca=ca, K0=K0, value_of_AI_forward=gain, myopic_minus_noAI=Vm - V0,
                       share_lost=(Vf - Vm) / gain if gain > 0 else float("nan")))
    res["value_loss"] = vl

    # --- 5: delegate with costly iteration (unfamiliar human) vs agent
    dl = []
    for K in (0.0, 5.0):
        Hk = H(p, K)
        for frac in [0.0, 0.25, 0.5, 0.75, 1.0]:
            m = frac * (1 - p.lam) * Hk
            dl.append(dict(K=K, m_over_1mlamH=frac, a_dagger=a_dagger(P(m_e=m), K)))
    res["delegate_iteration_cost"] = dl

    with open(os.path.join(OUT, "main.json"), "w") as f:
        json.dump(res, f, indent=1, default=float)
    figures(res)
    print(json.dumps(res, indent=1, default=lambda x: round(float(x), 3)))


def figures(res):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fc = res["fixed_coverage"]
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
    a = [r["a"] for r in fc]
    ax[0].plot(a, [r["s_myopic"] for r in fc], "o-", color="#444", label="Short horizon")
    ax[0].plot(a, [r["s_forward"] for r in fc], "s--", color="#1f6fb4", label="Long horizon")
    ax[0].set_xlabel("Test coverage $a$ (held fixed)"); ax[0].set_ylabel("Share of tasks delegated")
    ax[0].legend(frameon=False)
    ax[1].plot(a, [r["K_myopic"] for r in fc], "o-", color="#444")
    ax[1].plot(a, [r["K_forward"] for r in fc], "s--", color="#1f6fb4")
    ax[1].set_xlabel("Test coverage $a$ (held fixed)"); ax[1].set_ylabel("Long-run knowledge $K$")
    for x in ax: x.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig2_fixed_coverage.png"), dpi=200)

    rp = res["ratchet_path"]
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
    t = [r["t"] for r in rp]
    ax[0].plot(t, [r["K"] for r in rp], color="#444", label="Knowledge $K_t$")
    ax0b = ax[0].twinx(); ax0b.plot(t, [r["a"] for r in rp], "--", color="#1f6fb4")
    ax[0].set_xlabel("Period after adoption"); ax[0].set_ylabel("Knowledge $K_t$"); ax0b.set_ylabel("Coverage $a_t$ (dashed)")
    wg = res["W_grid"]
    ax[1].plot([r["K"] for r in wg], [r["W"] for r in wg], color="#444"); ax[1].axhline(0, color="#999", lw=0.8)
    ax[1].set_xlabel("Knowledge $K$"); ax[1].set_ylabel("Margin for staying at full delegation $W(K)$")
    for x in ax: x.spines[["top"]].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig3_ratchet.png"), dpi=200)


def random_draws(n=40, seed=7, chunk=None):
    COARSE.update(nk=126, na=51, ns=51)
    rng = np.random.default_rng(seed)
    draws = []
    for i in range(n):
        draws.append(dict(chi=rng.uniform(0.2, 1.0), pi=rng.uniform(0.4, 0.8), q=rng.uniform(0.9, 0.98),
              lam=rng.uniform(0.0, 0.5), D=rng.uniform(2000, 8000), b=rng.uniform(0, 100),
              G=rng.uniform(50, 200), g=rng.uniform(0.3, 0.7), rho=rng.uniform(0.7, 0.9)))
    idx = range(n) if chunk is None else range(chunk[0], chunk[1])
    out = []
    for i in idx:
        b = P(**draws[i])
        b = replace(b, d=b.g / 5.0)  # keep knowledge on [0, 5]
        tm = threshold(b, 5.0, False, lo=50, hi=6000)
        tf = threshold(b, 5.0, True, lo=50, hi=6000)
        rec = dict(i=i, params=b.__dict__, myopic=tm, forward=tf)
        if np.isfinite(tm) and np.isfinite(tf) and tm > tf:
            qq = replace(b, ca=0.5 * (tm + tf))
            sol = solve_forward(qq, **COARSE)
            Vf = pv_of_policy(qq, forward_fn(qq, sol), 5.0)
            Vm = pv_of_policy(qq, myopic_fast_fn(qq), 5.0)
            V0 = pv_noAI(qq, 5.0)
            rec.update(share_lost=(Vf - Vm) / (Vf - V0), myopic_worse_than_noAI=bool(Vm < V0))
        out.append(rec)
        print(i, tm, tf, rec.get("share_lost"), flush=True)
    fn = "random.json" if chunk is None else f"random_{chunk[0]}.json"
    with open(os.path.join(OUT, fn), "w") as f:
        json.dump(out, f, indent=1, default=float)
    if chunk is not None:
        return
    summarize(out)


def summarize(out):
    n = len(out)
    r = [o["myopic"] / o["forward"] for o in out if np.isfinite(o["myopic"]) and np.isfinite(o["forward"])]
    sl = [o["share_lost"] for o in out if "share_lost" in o]
    print("region exists in", sum(o["myopic"] > o["forward"] for o in out), "of", n)
    print("ratio median/p10/p90", np.median(r), np.percentile(r, 10), np.percentile(r, 90))
    print("share lost median", np.median(sl), "worse than no AI", np.mean([o.get("myopic_worse_than_noAI", False) for o in out]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--random", action="store_true")
    ap.add_argument("--chunk", type=int, nargs=2)
    ap.add_argument("--merge", action="store_true")
    a = ap.parse_args()
    if a.merge:
        import glob
        out = sum((json.load(open(f)) for f in sorted(glob.glob(os.path.join(OUT, "random_*.json")))), [])
        out.sort(key=lambda o: o["i"])
        json.dump(out, open(os.path.join(OUT, "random.json"), "w"), indent=1, default=float)
        summarize(out)
    elif a.random:
        random_draws(chunk=a.chunk)
    else:
        main()
