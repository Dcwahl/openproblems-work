"""Vectorized Riemann-Siegel jets: zeta^{(k)}(1/2+it), k=0..3, at many t (t >= ~1000).

Z(t) = 2 sum_{n<=N} n^{-1/2} cos(theta(t) - t log n) + R(t), N = floor(sqrt(t/2pi)), p = sqrt(t/2pi) - N,
R(t) = (-1)^{N-1} (2pi/t)^{1/4} [C0(p) + C1(p) a + C2(p) a^2 + C3(p) a^3], a = (2pi/t)^{1/2}.
Main sum: analytic t-derivatives.  R: 5-point finite differences in t with N held fixed (R varies on scale ~sqrt(t)).
C0 = cos(2pi(p^2-p-1/16))/cos(2pi p) as a Taylor polynomial about p=1/2 (computed with mpmath), C1..C3 from its derivatives.
zeta(1/2+it) = e^{-i theta(t)} Z(t), and d/ds = -i d/dt on the line, so zeta^{(k)} = (-i)^k (e^{-i theta} Z)^{(k)}.
"""
import numpy as np, mpmath as mp
from math import pi, comb

def _c0_poly(nterms=160, dps=60):
    mp.mp.dps = dps
    f = lambda p: mp.cos(2 * mp.pi * (p * p - p - mp.mpf(1) / 16)) / mp.cos(2 * mp.pi * p)
    c = mp.taylor(f, mp.mpf(1) / 2, nterms)
    return np.polynomial.Polynomial([float(x) for x in c])
P0 = _c0_poly()
D = [P0.deriv(m) if m else P0 for m in range(10)]
def C(p):
    x = p - 0.5
    d = [Dm(x) for Dm in D]
    c0 = d[0]
    c1 = -d[3] / (96 * pi**2)
    c2 = d[2] / (64 * pi**2) + d[6] / (18432 * pi**4)
    c3 = -d[1] / (64 * pi**2) - d[5] / (3840 * pi**4) - d[9] / (5308416 * pi**6)
    return c0, c1, c2, c3

def theta_jet(t):
    """theta, theta', theta'', theta''' (asymptotic series; accurate to ~1e-15 for t >= 1000)."""
    L = np.log(t / (2 * pi))
    th = t / 2 * L - t / 2 - pi / 8 + 1 / (48 * t) + 7 / (5760 * t**3) + 31 / (80640 * t**5)
    th1 = L / 2 - 1 / (48 * t**2) - 7 / (1920 * t**4) - 31 / (16128 * t**6)
    th2 = 1 / (2 * t) + 1 / (24 * t**3) + 7 / (480 * t**5)
    th3 = -1 / (2 * t**2) - 1 / (8 * t**4) - 7 / (96 * t**6)
    return th, th1, th2, th3

def R_fixedN(t, N):
    u = np.sqrt(t / (2 * pi)); p = u - N; a = 1 / u
    c0, c1, c2, c3 = C(p)
    sign = np.where(N % 2 == 1, 1.0, -1.0)
    return sign * a**0.5 * (c0 + c1 * a + c2 * a**2 + c3 * a**3)

def Z_jet(t, chunk_terms=64):
    """Z, Z', Z'', Z''' at each t (1-d float array)."""
    t = np.asarray(t, dtype=np.float64)
    N = np.floor(np.sqrt(t / (2 * pi))).astype(np.int64)
    th, th1, th2, th3 = theta_jet(t)
    out = np.zeros((4, t.size))
    nmax = int(N.max())
    for n0 in range(1, nmax + 1, chunk_terms):
        n = np.arange(n0, min(n0 + chunk_terms, nmax + 1))[:, None].astype(np.float64)
        mask = n <= N[None, :]
        ln = np.log(n); w = np.where(mask, n**-0.5, 0.0)
        ph = th[None, :] - t[None, :] * ln              # phase; magnitude up to ~1e7, float64 abs err ~1e-9
        ph = np.mod(ph, 2 * pi)
        c, s = np.cos(ph), np.sin(ph)
        p1 = th1[None, :] - ln
        out[0] += (w * c).sum(0)
        out[1] += (w * (-s * p1)).sum(0)
        out[2] += (w * (-c * p1**2 - s * th2[None, :])).sum(0)
        out[3] += (w * (s * p1**3 - 3 * c * p1 * th2[None, :] - s * th3[None, :])).sum(0)
    out *= 2
    h = 0.25
    Rv = {k: R_fixedN(t + k * h, N) for k in (-2, -1, 0, 1, 2)}
    out[0] += Rv[0]
    out[1] += (Rv[-2] - 8 * Rv[-1] + 8 * Rv[1] - Rv[2]) / (12 * h)
    out[2] += (-Rv[-2] + 16 * Rv[-1] - 30 * Rv[0] + 16 * Rv[1] - Rv[2]) / (12 * h * h)
    out[3] += (-Rv[-2] + 2 * Rv[-1] - 2 * Rv[1] + Rv[2]) / (2 * h**3)
    return out

def zeta_jet(t):
    """zeta^{(k)}(1/2+it) for k=0..3, shape (4, len(t)) complex."""
    t = np.asarray(t, dtype=np.float64)
    Zj = Z_jet(t)
    th, th1, th2, th3 = theta_jet(t)
    E = np.exp(-1j * np.mod(th, 2 * pi))
    Ej = [E, -1j * th1 * E, (-1j * th2 - th1**2) * E, (-1j * th3 - 3 * th1 * th2 + 1j * th1**3) * E]
    f = [sum(comb(k, j) * Ej[j] * Zj[k - j] for j in range(k + 1)) for k in range(4)]
    return np.array([(-1j)**k * f[k] for k in range(4)]), Zj
