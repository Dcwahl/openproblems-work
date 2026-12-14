"""General pivot (Lemma A_q) for residual classes: a0 = p/q, right-side line lam(z) = (mp + np_*z)/c,
c = 2(q*mp + p*np_), delta = np_*p - mp*q >= 0.

ehr_z(t) = #{(m,n) in Z>=0^2 : c(m + n z) <= t (mp + np_ z)}     (= cap of lam(z)^-1 E(1,z) at t)
ehr0(t)  = #{(m,n) : 2qm + 2pn <= t}                             (= its value at z = a0, = cap E(2q,2p))
L0(t)    = #{n in Z : n > t*np_/c, x0(n) := t/(2q) - n p/q in Z>=0}
H(t)     = ehr0(t) - L0(t)                                        (= lim_{z -> a0+} ehr_z(t))
All exact (integers / Fractions)."""
from fractions import Fraction as Fr
from math import gcd


def ehr0(p, q, t):
    if t < 0:
        return 0
    return sum((t - 2 * p * n) // (2 * q) + 1 for n in range(t // (2 * p) + 1))


def L0(p, q, mp, np_, t):
    c = 2 * (q * mp + p * np_)
    cnt = 0
    for n in range(t // (2 * p) + 1):          # x0(n) >= 0  <=>  n <= t/(2p)
        if n * c > t * np_ and (t - 2 * p * n) % (2 * q) == 0:
            cnt += 1
    return cnt


def H(p, q, mp, np_, t):
    return ehr0(p, q, t) - L0(p, q, mp, np_, t)


def ehr_z(p, q, mp, np_, t, z):
    """exact count, z a Fraction"""
    c = 2 * (q * mp + p * np_)
    R = Fr(t) * (mp + np_ * z) / c             # m + n z <= R
    tot, n = 0, 0
    while n * z <= R:
        tot += int((R - n * z) // 1) + 1
        n += 1
    return tot


def S(p, q, t):
    per, vol = 2 * (p + q), 4 * p * q
    return Fr(t * t + per * t, 2 * vol)


def breakpoints(p, q, mp, np_, t, zlo, zhi):
    """z in (zlo, zhi] where some lattice point (m,n) enters/leaves {c(m+nz) <= t(mp+np_ z)}:
    z (c n - t np_) = t mp - c m."""
    c = 2 * (q * mp + p * np_)
    out = set()
    nmax = int(Fr(t) * (mp + np_ * zhi) / (c * zlo)) + 2
    mmax = int(Fr(t) * (mp + np_ * zhi) / c) + 2
    for n in range(nmax + 1):
        den = c * n - t * np_
        if den == 0:
            continue
        for m in range(mmax + 1):
            z = Fr(t * mp - c * m, den)
            if zlo < z <= zhi:
                out.add(z)
    return sorted(out)


def min_over_z(p, q, mp, np_, t, zlo, zhi):
    """exact min of ehr_z(t) over z in (zlo, zhi]: ehr_z is piecewise constant between breakpoints,
    so it suffices to evaluate at each breakpoint and at midpoints (and just right of zlo)."""
    bps = breakpoints(p, q, mp, np_, t, zlo, zhi)
    pts = [zlo] + bps + [zhi]
    cand = set(bps) | {zhi}
    for a, b in zip(pts, pts[1:]):
        if b > a:
            cand.add((a + b) / 2)
    best, zb = None, None
    for z in sorted(cand):
        v = ehr_z(p, q, mp, np_, t, z)
        if best is None or v < best:
            best, zb = v, z
    return best, zb
