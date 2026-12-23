"""Section 7.7 check: open weights, where a firm may ignore a release (burden min{m, b mu}).

Baseline of Table 5 (uniform U[0,40], rho=0.10, C_N=1, psi=6, c=2, theta=0.5), b in {4,7,10}.
Prints owner (theta=0.5) and planner (theta=1) intensities by R.
"""
import numpy as np
from scipy.optimize import minimize_scalar

V = np.linspace(0, 40, 40001)[1:]          # uniform F by quadrature
C_N = 1.0


def burden(mu, R, rho, b):
    m = np.minimum((1 - R) * V * mu / (rho * (rho + mu)), mu * C_N / rho)
    return np.mean(np.minimum(m, b * mu))


def solve(R, theta, b, psi=6.0, c=2.0, rho=0.10):
    f = lambda mu: -(psi * mu - 0.5 * c * mu ** 2 + theta * (b * mu - burden(mu, R, rho, b)))
    return minimize_scalar(f, bounds=(0, 40), method="bounded", options={"xatol": 1e-9}).x


if __name__ == "__main__":
    for b in (4, 7, 10):
        for R in (0.3, 0.5, 0.7, 0.8):
            muV, muP = solve(R, 0.5, b), solve(R, 1.0, b)
            print(f"b={b:>2} R={R}: mu_V={muV:.3f}  mu_P={muP:.3f}  over-release={muV > muP}")
