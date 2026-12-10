"""Maximum-likelihood fit of a Hawkes process with constant background and exponential kernel.

intensity(t) = mu + eta * beta * sum_{t_k < t} exp(-beta (t - t_k)),  on [0, T]
eta is the branching ratio (mean number of direct offspring per event).
"""
import numpy as np
from scipy.optimize import minimize


def _negloglik(theta, t, T):
    mu, eta, beta = np.exp(theta[0]), 1 / (1 + np.exp(-theta[1])), np.exp(theta[2])
    # recursive A_k = sum_{j<k} exp(-beta (t_k - t_j))
    A = np.zeros(len(t))
    dt = np.diff(t)
    for k in range(1, len(t)):
        A[k] = np.exp(-beta * dt[k - 1]) * (1 + A[k - 1])
    lam = mu + eta * beta * A
    if np.any(lam <= 0):
        return 1e18
    comp = mu * T + eta * np.sum(1 - np.exp(-beta * (T - t)))
    return comp - np.sum(np.log(lam))


def fit_hawkes(times, T):
    t = np.sort(np.asarray(times, float))
    t = t[(t >= 0) & (t <= T)]
    if len(t) < 10:
        return dict(eta=np.nan, beta=np.nan, mu=np.nan, n=len(t))
    best = None
    for eta0 in (.5, .9):
        for beta0 in (1.0, 5.0):
            x0 = [np.log(max(len(t) * (1 - eta0) / T, 1e-3)), np.log(eta0 / (1 - eta0)), np.log(beta0)]
            r = minimize(_negloglik, x0, args=(t, T), method='Nelder-Mead',
                         options=dict(maxiter=4000, xatol=1e-6, fatol=1e-6))
            if best is None or r.fun < best.fun:
                best = r
    th = best.x
    return dict(mu=float(np.exp(th[0])), eta=float(1 / (1 + np.exp(-th[1]))), beta=float(np.exp(th[2])), n=len(t))
