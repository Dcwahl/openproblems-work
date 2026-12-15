"""Referee's own core (independent of fibre/frame.py, flipcheck.py, tcheck.py).
Vectors are lists x = [d, m_1, ..., m_N] meaning d L - sum m_i E_i.
Pairing x.y = d d' - sum m m'.  c_1(x) = 3d - sum m.
Exceptional class E_j is the vector with d = 0, m_j = -1.
Exact arithmetic throughout (ints / Fractions)."""
from fractions import Fraction as Fr


def wexp(z):
    """weight expansion of the rational z >= 1 (rectangle 1 x z)"""
    z = Fr(z)
    a, b, out = z, Fr(1), []
    while b:
        k = a // b
        out.extend([b] * int(k))
        a, b = b, a - k * b
    return out


def wexp_trunc(z, L):
    """first L entries of w(z) (exact), without expanding long tails"""
    z = Fr(z)
    a, b, out = z, Fr(1), []
    while b and len(out) < L:
        k = a // b
        out.extend([b] * int(min(k, L - len(out))))
        a, b = b, a - k * b
    return out


def WE(a, b):
    """weights of the rectangle a x b (a, b rationals or ints)"""
    out = []
    a, b = max(a, b), min(a, b)
    while b:
        k = a // b
        out.extend([b] * int(k))
        a, b = b, a - k * b
    return out


def pair(x, y):
    return x[0] * y[0] - sum(a * b for a, b in zip(x[1:], y[1:]))


def c1(x):
    return 3 * x[0] - sum(x[1:])


def refl(x, t):
    """reflection in C = L - E_i - E_j - E_k (t = (i,j,k)): x -> x + (x.C) C"""
    i, j, k = t
    xc = x[0] - x[i] - x[j] - x[k]
    y = list(x)
    y[0] += xc
    y[i] += xc
    y[j] += xc
    y[k] += xc
    return y


def top3(x):
    """positions of the three largest entries among x[1:] (ties broken by LARGEST position, to differ from frame.py)"""
    n = len(x) - 1
    best = sorted(range(1, n + 1), key=lambda t: (x[t], t), reverse=True)
    return tuple(best[:3])


def reduce_nonneg(x, maxit=10 ** 6):
    """Standard reduction for a vector with d >= 0, m >= 0. Returns (status, ops, xred).
    status: 'neg' if a negative entry appears, 'reduced' when d >= m1+m2+m3 with m >= 0."""
    x = list(x)
    ops = []
    for _ in range(maxit):
        if any(v < 0 for v in x):
            return 'neg', ops, x
        t = top3(x)
        if x[0] - x[t[0]] - x[t[1]] - x[t[2]] >= 0:
            return 'reduced', ops, x
        ops.append(t)
        x = refl(x, t)
    raise RuntimeError('no termination')


def apply(ops, x):
    for t in ops:
        x = refl(x, t)
    return x


def apply_inv(ops, x):
    for t in reversed(ops):
        x = refl(x, t)
    return x


def is_exceptional(E, maxit=10 ** 5):
    """E^2=-1, c1=1, and E is in the Cremona/permutation orbit of some E_j.
    Reduction for classes: if d < 0 -> not effective-type (return False unless it is -?);
    standard: while d > 0 reflect on the three largest multiplicities if d < m1+m2+m3.
    Terminates at d = 0 -> must be E_j (one entry -1); or stops reduced with d > 0 -> not exceptional."""
    if pair(E, E) != -1 or c1(E) != 1:
        return False
    x = list(E)
    for _ in range(maxit):
        if x[0] == 0:
            nz = [v for v in x[1:] if v != 0]
            return nz == [-1]
        if x[0] < 0:
            return False
        t = top3(x)
        if x[0] - x[t[0]] - x[t[1]] - x[t[2]] >= 0:
            # reduced with d > 0: for d>0 exceptional classes must reduce further; (1;1,1) etc. -- line through 2 points
            # (1; 1, 1, 0..): d - m1 - m2 - m3 = -1 < 0, so not here. Reduced classes with d>0, E^2=-1, c1=1 do not exist
            # except when fewer than 3 nonzero... handled: top3 uses zeros, fine.
            return False
        x = refl(x, t)
    raise RuntimeError('no termination')


def sort_key_reduced(x):
    m = sorted(x[1:], reverse=True)
    return m
