"""Step 15: how large was the common acceleration in the real data?

Refits the paper's main specification (developer panel, latent compute) and recovers the month effects
tau_{t,i}, the common component of log capability growth shared by all developers. The slope of tau on time
is the empirical counterpart of the common acceleration k in world N of synth.py / synth_sweep.py.
Output: data/common_accel.json
"""
import os
import json
import numpy as np
os.environ["COMPUTE"] = "latent"
import bayes


def main(warm=1000):
    data = bayes.build("panel", compute="latent")
    mcmc = bayes.fit(data, warmup=warm, samples=warm)
    s = mcmc.get_samples()
    tau = np.cumsum(np.asarray(s["tau_inc"]) * np.asarray(s["s_tau"])[:, None, :], 1)   # (draws, T-2, D)
    tau = np.concatenate([np.zeros_like(tau[:, :1]), tau], 1)                            # (draws, T-1, D)
    t = np.arange(tau.shape[1]); tc = t - t.mean()
    slope = (tau * tc[None, :, None]).sum(1) / (tc ** 2).sum()                           # (draws, D) per month
    mean_slope = slope.mean(1)
    res, rho, B = bayes.summarise(mcmc, data)
    out = {"dims": bayes.DIMS,
           "slope_median": np.median(slope, 0).round(4).tolist(),
           "slope_ci90": np.percentile(slope, [5, 95], 0).round(4).tolist(),
           "mean_slope_median": float(np.median(mean_slope)),
           "mean_slope_ci90": np.percentile(mean_slope, [5, 95]).round(4).tolist(),
           "tau_median": np.median(tau, 0).round(3).tolist(),
           "check_rho_median": float(np.median(rho)), "check_P_rho_gt_1": float((rho > 1).mean()),
           "check_ca_median": float(np.median(B[:, 3, 0]))}
    (bayes.DATA / "common_accel.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k != "tau_median"}, indent=1))


if __name__ == "__main__":
    main()
