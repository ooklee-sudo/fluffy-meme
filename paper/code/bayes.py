"""Step 7: hierarchical Bayesian state-space model - measurement and dynamics estimated jointly.

Levels of the hierarchy
  benchmark b   y_{m,b} ~ Normal( a_b * theta_{m,d(b)} + c_b , sigma_{d(b)} )   (logit score)
  model m       theta_{m,d} = u_{l(m), t(m), d} - delta_{m,d},  delta ~ Exponential(mean mu_d)
                (a released model sits at or below its lab's capability stock that month)
  lab l, month t
                u_{l,t+1} = u_{l,t} + g_{l,t}
                ln g_{l,t,i} = c_i + gamma_{l,i} + tau_{t,i} + sum_j B_ij u_{l,t,j} + lambda_i k_{l,t} + s_i eps_{l,t,i}
  population    gamma_{l,i} ~ N(0, s_gamma),  B_ii ~ N(0, 0.5),  B_ij ~ HalfNormal(0.3) (i != j)

Two versions:
  pooled : one 'lab' (the industry frontier, all models), tau_{t,i} = kappa_i * t  (linear trend, as in Section 6)
  panel  : ten labs, tau_{t,i} a Gaussian random walk per dimension (month effects shared by all labs),
           plus lab effects gamma and own-compute lambda (Section 8).
The latent capability stock is continuous, so the step-function frontier and its zero increments disappear;
uncertainty from the measurement layer flows into the posterior of B.
Benchmark loadings a_b, c_b get informative priors centred on the first-stage estimates (fixes units).
"""
import os
import sys
import json
import numpy as np
import pandas as pd
from pathlib import Path

os.environ.setdefault("XLA_FLAGS", "--xla_force_host_platform_device_count=4")
import jax
import jax.numpy as jnp
import numpyro
import numpyro.distributions as dist
from numpyro.infer import MCMC, NUTS, init_to_median

import panel as P

jax.config.update("jax_enable_x64", True)
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DIMS = P.DIMS
PRIOR = os.environ.get("PRIOR", "neutral")
COMPUTE = os.environ.get("COMPUTE", "stale")
STAFF = os.environ.get("STAFF", "0") == "1"          # control for log10 lab headcount (Epoch AI companies data)
LABTREND = os.environ.get("LABTREND", "0") == "1"    # lab-by-dimension linear trends in the growth equation
STAFF_NAME = {"OpenAI": "OpenAI", "Anthropic": "Anthropic", "Google": "Google DeepMind", "DeepSeek": "DeepSeek",
              "Meta": "Meta AI", "Mistral AI": "Mistral AI", "xAI": "xAI", "Z.ai (Zhipu)": "Z.ai (Zhipu AI)",
              "Alibaba": "Alibaba", "Moonshot AI": "Moonshot"}


def staff_obs():
    """Headcount reports (company-wide; Google DeepMind as the full AI division), as (lab, month index, log10 staff)."""
    r = pd.read_csv(DATA / "raw" / "talent" / "ai_companies_staff_reports.csv", parse_dates=["Date"])
    r = r[r.Company.isin(STAFF_NAME) & r["Staff count"].notna()]
    r = r[r.Type.isin(["Full company", "Full AI division"]) | (r.Company.eq("Meta") & r.Type.isna())]
    g = P.grid()
    r["l"] = r.Company.map(STAFF_NAME).map({l: i for i, l in enumerate(P.LABS)})
    r["t"] = (r.Date.dt.year - g[0].year) * 12 + r.Date.dt.month - g[0].month
    return r[["l", "t", "Staff count"]].assign(v=np.log10(r["Staff count"])).drop(columns="Staff count").to_numpy(float)


def staff_series(obs, L, T):
    """Monthly log10 headcount per lab: linear interpolation in logs between reports; outside the reported range,
    extrapolation at the lab's average reported growth rate (Epoch's own convention for stale figures).
    Labs without reports get a constant (absorbed by the lab effects). Returned centred."""
    S = np.zeros((L, T))
    for l in range(L):
        o = obs[obs[:, 0] == l]
        if len(o) == 0:
            continue
        o = o[np.argsort(o[:, 1])]
        t, v = o[:, 1], o[:, 2]
        if len(o) == 1:
            S[l] = v[0]; continue
        slope = (v[-1] - v[0]) / max(t[-1] - t[0], 1)
        grid = np.arange(T)
        S[l] = np.interp(grid, t, v)
        S[l, grid < t[0]] = v[0] + slope * (grid[grid < t[0]] - t[0])
        S[l, grid > t[-1]] = v[-1] + slope * (grid[grid > t[-1]] - t[-1])
    return S - S.mean()
D = len(DIMS)


def compute_obs():
    """Real-data compute observations for the latent-compute model (capacity index and training runs)."""
    cap = pd.read_csv(DATA / "lab_capacity.csv", index_col=0)[P.LABS].to_numpy().T      # (L, T) log10 H100e
    runs = pd.read_csv(DATA / "lab_training_runs.csv")
    return cap, runs[["l", "t", "log10_flop"]].to_numpy()


def build(version, scores=None, lat=None, k_override=None, compute=None, cap=None, runs=None,
          staff=None, use_staff=None, use_trend=None, bpar=None):
    """Assemble index arrays for the model from scores_long.csv (or synthetic equivalents).
    compute (panel only): "stale" = running max of training runs (Section 10), "latent" = latent compute
    measured by the capacity index and by training runs (Section 10.5), "given" = k_override."""
    """Assemble index arrays for the model from scores_long.csv (or synthetic equivalents)."""
    g = P.grid(); T = len(g)
    scores = pd.read_csv(DATA / "scores_long.csv", parse_dates=["release"]) if scores is None else scores
    bpar = pd.read_csv(DATA / "benchmark_params.csv") if bpar is None else bpar
    s = scores.copy()
    s["lab"] = s.org.map(P.lab_of)
    s = s[(s.release >= g[0]) & (s.release < g[-1] + pd.offsets.MonthBegin(1))]
    if version == "panel":
        s = s[s.lab.isin(P.LABS)]
        labs = P.LABS
        s["l"] = s.lab.map({l: i for i, l in enumerate(labs)})
    else:
        labs = ["industry"]; s["l"] = 0
    s["t"] = ((s.release.dt.year - g[0].year) * 12 + s.release.dt.month - g[0].month).astype(int)
    bms = sorted(s.benchmark.unique())
    bp = bpar.set_index("benchmark").loc[bms]
    s["b"] = s.benchmark.map({b: i for i, b in enumerate(bms)})
    s["d"] = s.dim.map({d: i for i, d in enumerate(DIMS)})
    md = s.groupby(["model", "d"]).agg(l=("l", "first"), t=("t", "min")).reset_index()
    md["k"] = np.arange(len(md))
    s = s.merge(md[["model", "d", "k"]], on=["model", "d"])
    if version == "panel" and k_override is not None:
        k = np.asarray(k_override, float)[:, :T]
        k = k - k.mean()
    elif version == "panel":
        k = P.lab_compute(g)
        k = np.where(np.isfinite(k), k, np.nanmean(k))
        k = k - np.nanmean(k)
    else:
        k = np.zeros((1, T))
    compute = compute or COMPUTE
    comp = dict(latent=0, cap_l=np.zeros(1, int), cap_t=np.zeros(1, int), cap_v=np.zeros(1),
                run_l=np.zeros(1, int), run_t=np.zeros(1, int), run_v=np.zeros(1))
    if version == "panel" and compute == "latent":
        if cap is None:
            cap, runs = compute_obs()
        cap = np.asarray(cap, float)[:, :T]; runs = np.asarray(runs, float)
        runs = runs[runs[:, 1] < T]
        li, ti = np.where(np.isfinite(cap))
        cv = cap[li, ti]; rv = runs[:, 2]
        comp = dict(latent=1, cap_l=li, cap_t=ti, cap_v=cv - cv.mean(),
                    run_l=runs[:, 0].astype(int), run_t=runs[:, 1].astype(int), run_v=rv - rv.mean())
    use_staff = STAFF if use_staff is None else use_staff
    use_trend = LABTREND if use_trend is None else use_trend
    if version == "panel" and use_staff:
        S = staff_series(staff_obs(), len(labs), T) if staff is None else np.asarray(staff, float)[:, :T]
    else:
        S = np.zeros((len(labs), T))
    comp.update(staff=S - S.mean(), use_staff=int(bool(use_staff) and version == "panel"),
                use_trend=int(bool(use_trend) and version == "panel"))
    return dict(**comp, T=T, L=len(labs), labs=labs, y=s.y.to_numpy(), b=s.b.to_numpy(), d=s.d.to_numpy(),
                pair=s.k.to_numpy(), pair_l=md.l.to_numpy(), pair_t=md.t.to_numpy(), pair_d=md.d.to_numpy(),
                a_hat=bp.a.to_numpy(), c_hat=bp.c.to_numpy(), b_dim=np.array([DIMS.index(x) for x in bp.dim]),
                k=k, version=version, n_obs=len(s), n_models=int(s.model.nunique()))


def model(T, L, y, b, d, pair, pair_l, pair_t, pair_d, a_hat, c_hat, b_dim, k, version,
          latent=0, cap_l=None, cap_t=None, cap_v=None, run_l=None, run_t=None, run_v=None,
          staff=None, use_staff=0, use_trend=0, **_):
    NB = len(a_hat); NP = len(pair_l)
    # benchmark layer
    a = numpyro.sample("a", dist.LogNormal(jnp.log(a_hat), 0.25))
    c = numpyro.sample("c", dist.Normal(c_hat, 0.5))
    sig = numpyro.sample("sigma", dist.HalfNormal(1.0).expand([D]))
    # coupling matrix: Metzler (non-negative off-diagonal)
    # eigenvalue-neutral prior: P(dominant eig of A > 1) ~ 0.5 before seeing data (PRIOR="neutral");
    # PRIOR="wide" is a diffuse Metzler prior that puts almost all mass on eig > 1 (sensitivity check)
    if PRIOR == "wide":
        diag = numpyro.sample("B_diag", dist.Normal(0.0, 0.5).expand([D]))
        off = numpyro.sample("B_off", dist.HalfNormal(0.3).expand([D, D]))
    else:
        m_d = numpyro.sample("m_diag", dist.Normal(-0.33, 0.3))
        diag = m_d + 0.15 * numpyro.sample("z_diag", dist.Normal(0, 1).expand([D]))
        s_off = numpyro.sample("s_off", dist.HalfNormal(0.1))
        off = s_off * numpyro.sample("z_off", dist.HalfNormal(1.0).expand([D, D]))
    eye = jnp.eye(D)
    B = numpyro.deterministic("B", off * (1 - eye) + jnp.diag(diag))
    c0 = numpyro.sample("c0", dist.Normal(-2.5, 1.0).expand([D]))
    s_eps = numpyro.sample("s_eps", dist.HalfNormal(0.5).expand([D]))
    eps = numpyro.sample("eps", dist.Normal(0, 1).expand([L, T - 1, D]))
    u0 = numpyro.sample("u0", dist.Normal(0.0, 1.5).expand([L, D]))
    if version == "panel":
        s_g = numpyro.sample("s_gamma", dist.HalfNormal(0.5))
        gam = numpyro.sample("gamma_raw", dist.Normal(0, 1).expand([L, D])) * s_g
        s_tau = numpyro.sample("s_tau", dist.HalfNormal(0.2).expand([D]))
        tau_inc = numpyro.sample("tau_inc", dist.Normal(0, 1).expand([T - 2, D])) * s_tau
        tau = jnp.concatenate([jnp.zeros((1, D)), jnp.cumsum(tau_inc, 0)], 0)          # (T-1, D)
        lam = numpyro.sample("lambda", dist.Normal(0, 0.5).expand([D]))
        if latent:
            # latent lab compute (log10 units): random walk with lab-specific drift, measured by the
            # capacity index (small error) and by training runs (large error, own offset)
            r_bar = numpyro.sample("r_bar", dist.Normal(0.04, 0.04))
            s_r = numpyro.sample("s_r", dist.HalfNormal(0.03))
            r_l = r_bar + s_r * numpyro.sample("r_raw", dist.Normal(0, 1).expand([L]))
            s_nu = numpyro.sample("s_nu", dist.HalfNormal(0.05))
            k0 = numpyro.sample("k0", dist.Normal(0, 1.0).expand([L]))
            nu = numpyro.sample("nu", dist.Normal(0, 1).expand([L, T - 1]))
            kk = jnp.concatenate([k0[:, None], k0[:, None] + jnp.cumsum(r_l[:, None] + s_nu * nu, 1)], 1)
            numpyro.deterministic("k_latent", kk)
            # floor of 0.05 log10 (~12%): the index is a step function and coverage is incomplete,
            # and without a floor the error scale collapses towards zero and the sampler diverges
            s_cap = numpyro.deterministic("s_cap", 0.05 + numpyro.sample("s_cap_raw", dist.HalfNormal(0.2)))
            numpyro.sample("cap_obs", dist.Normal(kk[cap_l, cap_t], s_cap), obs=cap_v)
            o_run = numpyro.sample("o_run", dist.Normal(0, 1.0))
            s_run = numpyro.sample("s_run", dist.HalfNormal(0.7))
            numpyro.sample("run_obs", dist.Normal(kk[run_l, run_t] + o_run, s_run), obs=run_v)
            lam_k = (kk - kk.mean())[:, :-1, None] * lam
        else:
            lam_k = k[:, :-1, None] * lam                                                  # (L, T-1, D)
        if use_staff:   # headcount (time-varying human talent)
            lam_s = numpyro.sample("lambda_staff", dist.Normal(0, 0.5).expand([D]))
            lam_k = lam_k + staff[:, :-1, None] * lam_s
        if use_trend:   # lab-by-dimension linear trends (any smoothly evolving lab-specific input)
            s_eta = numpyro.sample("s_eta", dist.HalfNormal(0.3))
            eta = numpyro.sample("eta_raw", dist.Normal(0, 1).expand([L, D])) * s_eta
            lam_k = lam_k + (jnp.arange(T - 1) / 12.0)[None, :, None] * eta[:, None, :]
    else:
        gam = jnp.zeros((L, D))
        kap = numpyro.sample("kappa", dist.Normal(0, 0.5).expand([D]))
        tau = (jnp.arange(T - 1) / 12.0)[:, None] * kap
        lam_k = jnp.zeros((L, T - 1, D))
    numpyro.deterministic("tau", tau)

    def step(u, inp):
        tau_t, lk_t, e_t = inp
        lg = c0 + gam + tau_t + u @ B.T + lk_t + s_eps * e_t
        u_next = u + jnp.exp(jnp.clip(lg, -12.0, 1.0))
        return u_next, u_next

    _, us = jax.lax.scan(step, u0, (tau, jnp.swapaxes(lam_k, 0, 1), jnp.swapaxes(eps, 0, 1)))
    U = jnp.concatenate([u0[None], us], 0)                                            # (T, L, D)
    numpyro.deterministic("U", U)
    # model layer
    mu_d = numpyro.sample("mu_delta", dist.HalfNormal(1.0).expand([D]))
    delta = numpyro.sample("delta", dist.Exponential(1.0).expand([NP])) * mu_d[pair_d]
    theta = U[pair_t, pair_l, pair_d] - delta
    # benchmark observations
    numpyro.sample("y", dist.Normal(a[b] * theta[pair] + c[b], sig[d]), obs=y)


def fit(data, warmup=800, samples=800, chains=4, seed=0, progress=False):
    kern = NUTS(model, target_accept_prob=0.9, max_tree_depth=10, init_strategy=init_to_median(num_samples=31))
    mcmc = MCMC(kern, num_warmup=warmup, num_samples=samples, num_chains=chains,
                chain_method="parallel", progress_bar=progress)
    args = {k: (jnp.asarray(v) if isinstance(v, np.ndarray) else v) for k, v in data.items()
            if k not in ("labs", "n_obs", "n_models")}
    mcmc.run(jax.random.PRNGKey(seed), **args, extra_fields=("diverging",))
    return mcmc


def prior_eig(n=200000, seed=0):
    """Prior-implied distribution of the dominant eigenvalue and of coding->agentic."""
    r = np.random.default_rng(seed); i = np.arange(D)
    if PRIOR == "wide":
        B = np.abs(r.normal(0, 0.3, (n, D, D))); B[:, i, i] = r.normal(0, 0.5, (n, D))
    else:
        B = np.abs(r.normal(0, 1, (n, D, D))) * np.abs(r.normal(0, 0.1, n))[:, None, None]
        B[:, i, i] = r.normal(-0.33, 0.3, n)[:, None] + 0.15 * r.normal(0, 1, (n, D))
    rho = np.max(np.linalg.eigvals(np.eye(D) + B).real, 1)
    return {"prior": PRIOR, "P_dominant_eig_gt_1": float((rho > 1).mean()),
            "dominant_eig_A_ci90": np.percentile(rho, [5, 95]).round(4).tolist(),
            "P_coding_to_agentic_gt_0.05": float((B[:, 3, 0] > 0.05).mean())}


def summarise(mcmc, data):
    s = mcmc.get_samples(group_by_chain=True)
    B = np.asarray(s["B"]).reshape(-1, D, D)
    rho = np.max(np.linalg.eigvals(np.eye(D) + B).real, axis=1)
    div = int(np.asarray(mcmc.get_extra_fields()["diverging"]).sum())
    from numpyro.diagnostics import split_gelman_rubin, effective_sample_size
    rhat_B = np.asarray(split_gelman_rubin(np.asarray(s["B"])))
    ess_B = np.asarray(effective_sample_size(np.asarray(s["B"])))
    lo, med, hi = np.percentile(B, [5, 50, 95], axis=0)
    out = {"version": data["version"], "n_obs": data["n_obs"], "n_models": data["n_models"], "labs": data["labs"],
           "B_median": med.round(4).tolist(), "B_lo90": lo.round(4).tolist(), "B_hi90": hi.round(4).tolist(),
           "B_mean": B.mean(0).round(4).tolist(),
           "dominant_eig_A_median": float(np.median(rho)), "dominant_eig_A_ci90": np.percentile(rho, [5, 95]).round(4).tolist(),
           "P_dominant_eig_gt_1": float((rho > 1).mean()),
           "coding_to_agentic_median": float(med[3, 0]), "coding_to_agentic_ci90": [float(lo[3, 0]), float(hi[3, 0])],
           "P_coding_to_agentic_gt_0.05": float((B[:, 3, 0] > 0.05).mean()),
           "P_offdiag_gt_0.05": {f"{DIMS[i]}<-{DIMS[j]}": float((B[:, i, j] > 0.05).mean())
                                 for i in range(D) for j in range(D) if i != j},
           "prior_implied": prior_eig(),
           "divergences": div, "max_rhat_B": float(np.nanmax(rhat_B)), "min_ess_B": float(np.nanmin(ess_B))}
    if "lambda" in s:
        lam = np.asarray(s["lambda"]).reshape(-1, D)
        out["lambda_median"] = np.median(lam, 0).round(4).tolist()
        out["lambda_ci90"] = np.percentile(lam, [5, 95], axis=0).round(4).tolist()
    if "lambda_staff" in s:
        ls = np.asarray(s["lambda_staff"]).reshape(-1, D)
        out["lambda_staff_median"] = np.median(ls, 0).round(4).tolist()
        out["lambda_staff_ci90"] = np.percentile(ls, [5, 95], axis=0).round(4).tolist()
    if "s_eta" in s:
        out["s_eta_median"] = float(np.median(np.asarray(s["s_eta"])))
    # specificity: coding->agentic relative to the other off-diagonal couplings
    off = ~np.eye(D, dtype=bool); off[3, 0] = False
    other = B[:, off].mean(1)
    row = B[:, 3, [1, 2, 4]].mean(1)
    out["ca_minus_mean_other_offdiag_median"] = float(np.median(B[:, 3, 0] - other))
    out["ca_minus_mean_other_offdiag_ci90"] = np.percentile(B[:, 3, 0] - other, [5, 95]).round(4).tolist()
    out["P_ca_gt_mean_other_offdiag"] = float((B[:, 3, 0] > other).mean())
    out["P_ca_gt_other_agentic_inputs"] = float((B[:, 3, 0] > row).mean())
    out["P_ca_gt_ac"] = float((B[:, 3, 0] > B[:, 0, 3]).mean())
    if "kappa" in s:
        out["kappa_median"] = np.median(np.asarray(s["kappa"]).reshape(-1, D), 0).round(4).tolist()
    return out, rho, B


if __name__ == "__main__":
    version = sys.argv[1] if len(sys.argv) > 1 else "pooled"
    warm = int(sys.argv[2]) if len(sys.argv) > 2 else 800
    data = build(version)
    print(version, "obs", data["n_obs"], "models", data["n_models"], "pairs", len(data["pair_l"]))
    mcmc = fit(data, warmup=warm, samples=warm)
    out, rho, B = summarise(mcmc, data)
    U = np.asarray(mcmc.get_samples()["U"])
    tag = version + ("" if PRIOR == "neutral" else "_" + PRIOR) + ("_latentk" if (version == "panel" and COMPUTE == "latent") else "")
    tag += ("_staff" if (version == "panel" and STAFF) else "") + ("_labtrend" if (version == "panel" and LABTREND) else "")
    smp = mcmc.get_samples()
    if "k_latent" in smp:
        kl = np.asarray(smp["k_latent"])
        out["compute_measurement"] = {v: float(np.median(np.asarray(smp[v]))) for v in ("s_cap", "s_run", "o_run", "r_bar", "s_nu")}
        np.save(DATA / f"bayes_{tag}_klatent.npy", np.percentile(kl, [5, 50, 95], axis=0))
    np.savez_compressed(DATA / f"bayes_{tag}_draws.npz", rho=rho, B=B, U_median=np.median(U, 0),
                        U_lo=np.percentile(U, 5, 0), U_hi=np.percentile(U, 95, 0))
    (DATA / f"bayes_{tag}.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if not k.startswith("P_off")}, indent=1))
