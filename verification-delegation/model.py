"""Numerical model for "Cheap to Write, Costly to Trust" (revised manuscript).

Uniform tasks, quadratic coverage cost C(a) = c_a a^2 / 2.
Notation follows the revised manuscript:
  H(K)   = w h(K)            authoring cost per unit of tacit requirements
  phi(K) = 1 + chi + (1 - pi) eta(K)
  Phi(K) = phi H + De D,  De = (1 - pi)(1 - eta) - (1 - q)
  c(K)   = H - b
  Gamma  = Phi - lam H - m_e        (m_e: delegate's cost per check-enforced requirement)
  Lambda(a) = Phi + m_u - c - (Phi + m_u - lam H - m_e) a
  Delta V(theta) = G - Lambda theta
Knowledge: K' = (1 - d) K + g [ (1 - s) + ell (1 - a) s ]   (ell = learning from review)
"""
from dataclasses import dataclass, replace
import numpy as np


@dataclass(frozen=True)
class P:
    w: float = 100.0
    h0: float = 10.0          # h(K) = h0 / (1 + K)
    chi: float = 0.5
    pi: float = 0.6
    q: float = 0.95
    eta0: float = 0.6         # eta(K) = eta0 + eta1 K / (1 + K)
    eta1: float = 0.3
    lam: float = 0.3
    D: float = 5000.0
    b: float = 50.0
    G: float = 100.0
    g: float = 0.5
    d: float = 0.1
    rho: float = 0.8
    ca: float = 650.0
    ell: float = 0.0          # learning from review, relative to hands-on work
    m_e: float = 0.0          # delegate cost per check-enforced tacit requirement
    m_u: float = 0.0          # delegate cost per unenforced tacit requirement

    @property
    def Kmax(self):
        return self.g / self.d


def H(p, K):
    return p.w * p.h0 / (1.0 + K)


def eta(p, K):
    return p.eta0 + p.eta1 * K / (1.0 + K)


def phi(p, K):
    return 1.0 + p.chi + (1.0 - p.pi) * eta(p, K)


def Phi(p, K):
    De = (1 - p.pi) * (1 - eta(p, K)) - (1 - p.q)
    return phi(p, K) * H(p, K) + De * p.D


def c(p, K):
    return H(p, K) - p.b


def Gamma(p, K):
    return Phi(p, K) + p.m_u - p.lam * H(p, K) - p.m_e


def Lam(p, a, K):
    return Phi(p, K) + p.m_u - c(p, K) - Gamma(p, K) * a


def a_dagger(p, K):
    return (Phi(p, K) + p.m_u - c(p, K)) / Gamma(p, K)


def a_one(p, K, G=None):
    G = p.G if G is None else G
    return (Phi(p, K) + p.m_u - c(p, K) - G) / Gamma(p, K)


def deleg_value(p, a, s, K):
    """Integral of Delta V over the s highest-value tasks (uniform tasks)."""
    L = Lam(p, a, K)
    low = p.G * s - L * s ** 2 / 2          # delegate [0, s]   (L > 0)
    high = p.G * s - L * (2 * s - s ** 2) / 2  # delegate [1-s, 1] (L < 0)
    return np.where(L >= 0, low, high)


def U(p, a, s, K):
    Hk = H(p, K)
    return (deleg_value(p, a, s, K) - (1 - p.lam * a) * Hk / 2
            - (1 - p.q) * (1 - a) * p.D / 2 - p.ca * a ** 2 / 2)


def U_noAI(p, a, K):
    Hk = H(p, K)
    return -(1 - p.lam * a) * Hk / 2 - (1 - p.q) * (1 - a) * p.D / 2 - p.ca * a ** 2 / 2


def Knext(p, K, a, s):
    return np.clip((1 - p.d) * K + p.g * ((1 - s) + p.ell * (1 - a) * s), 0.0, p.Kmax)


# ----------------------------------------------------------------------------
# grids and solvers
# ----------------------------------------------------------------------------
NK, NA, NS = 251, 101, 101


def grids(p, nk=NK, na=NA, ns=NS):
    return (np.linspace(0, p.Kmax, nk), np.linspace(0, 1, na), np.linspace(0, 1, ns))


def myopic_policy(p, K, a_grid=None, s_grid=None, a_fixed=None):
    """Return (a, s) maximizing U at knowledge K (scalar)."""
    _, A, S = grids(p)
    if a_grid is not None:
        A = a_grid
    if s_grid is not None:
        S = s_grid
    if a_fixed is not None:
        A = np.array([a_fixed])
    AA, SS = np.meshgrid(A, S, indexing="ij")
    val = U(p, AA, SS, K)
    i, j = np.unravel_index(np.argmax(val), val.shape)
    return AA[i, j], SS[i, j]


def interp(Kg, V, Kq):
    return np.interp(Kq, Kg, V)


def solve_forward(p, a_fixed=None, tol=1e-9, maxit=2000, rho=None, nk=NK, na=NA, ns=NS):
    """Value function iteration. Returns K grid, V, policy a(K), s(K)."""
    rho = p.rho if rho is None else rho
    Kg, A, S = grids(p, nk, na, ns)
    if a_fixed is not None:
        A = np.array([a_fixed])
    KK, AA, SS = np.meshgrid(Kg, A, S, indexing="ij")
    flow = U(p, AA, SS, KK)
    Kn = Knext(p, KK, AA, SS)
    V = np.zeros_like(Kg)
    for it in range(maxit):
        cont = np.interp(Kn.ravel(), Kg, V).reshape(Kn.shape)
        tot = flow + rho * cont
        Vn = tot.reshape(len(Kg), -1).max(axis=1)
        if np.max(np.abs(Vn - V)) < tol:
            V = Vn
            break
        V = Vn
    idx = tot.reshape(len(Kg), -1).argmax(axis=1)
    ia, is_ = np.unravel_index(idx, (len(A), len(S)))
    return Kg, V, A[ia], S[is_]


def simulate(policy_fn, p, K0, T=200):
    K = K0
    path = []
    for t in range(T):
        a, s = policy_fn(K)
        path.append((t, K, a, s))
        K = float(Knext(p, K, a, s))
    return path


def myopic_fn(p, a_fixed=None):
    _, A, S = grids(p)
    S = np.linspace(0, 1, 1001)
    A = np.linspace(0, 1, 501) if a_fixed is None else np.array([a_fixed])
    return lambda K: myopic_policy(p, K, a_grid=A, s_grid=S)


def forward_fn(p, sol):
    Kg, V, ap, sp = sol
    # nearest grid point policy (avoids interpolating across policy jumps)
    def f(K):
        i = int(np.argmin(np.abs(Kg - K)))
        return ap[i], sp[i]
    return f


def steady_state(path, tail=20):
    arr = np.array(path)
    return arr[-tail:, 1:].mean(axis=0)


def pv_of_policy(p, policy_fn, K0, T=300, rho=None):
    rho = p.rho if rho is None else rho
    K, v, disc = K0, 0.0, 1.0
    for t in range(T):
        a, s = policy_fn(K)
        v += disc * float(U(p, a, s, K))
        disc *= rho
        K = float(Knext(p, K, a, s))
    return v


def pv_noAI(p, K0, T=300):
    """No AI: s = 0, knowledge converges to Kmax, coverage chosen optimally each period."""
    A = np.linspace(0, 1, 1001)
    K, v, disc = K0, 0.0, 1.0
    for t in range(T):
        v += disc * float(np.max(U_noAI(p, A, K)))
        disc *= p.rho
        K = float(Knext(p, K, 0.0, 0.0))
    return v


# ----------------------------------------------------------------------------
# fast myopic policy: optimal s is analytic for each a; search a on a fine grid
# ----------------------------------------------------------------------------
A_FINE = np.linspace(0, 1, 2001)


def myopic_fast(p, K, A=A_FINE):
    L = Lam(p, A, K)
    s = np.where(L > 0, np.clip(p.G / np.where(L > 0, L, 1.0), 0, 1), 1.0 if p.G > 0 else 0.0)
    v = U(p, A, s, K)
    i = int(np.argmax(v))
    return float(A[i]), float(s[i])


def myopic_fast_fn(p, a_fixed=None):
    if a_fixed is None:
        return lambda K: myopic_fast(p, K)
    return lambda K: myopic_fast(p, K, A=np.array([a_fixed]))
