"""Right of a0 in the residual family: is c_X(z) = lam_K(z) := max_{k<K} N_k(z)/c_k(X) exactly?
c_X(z) >= lam_K(z) (ECH). Upper bound: E(1,z) -> lam X  iff  |_| B(w(z)) |_| B(lam b_i) -> B(lam b)  (Cristofaro-Gardiner, concave into convex),
iff the vector (lam b; lam b_i, w(z)) Cremona-reduces to a reduced vector with entries >= 0 and volume >= 0 (Buse-Pinsonnault, Karshon-Kessler).
Exact integer arithmetic."""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _H)
import sys, bisect
from fractions import Fraction as Fr
from math import lcm
import numpy as np
sys.path.insert(0, os.path.join(_H, '..', 'conj123'))
from ech import ech_convex
def wexp(z):
    a, b, out = Fr(z), Fr(1), []
    while b > 0:
        k = a // b; out += [b] * int(k); a, b = b, a - k * b
    return out
def lamK(z, c):
    z = Fr(z); P, Q = z.numerator, z.denominator; K = len(c)
    M = int(np.sqrt(2.2 * K * P * Q)) + P + Q + 5
    vals = sorted(m * Q + n * P for m in range(M // Q + 2) for n in range(M // P + 2) if m * Q + n * P <= M)
    assert len(vals) >= K
    best, kb = Fr(0), 0
    for k in range(1, K):
        r = Fr(vals[k], Q * int(c[k]))
        if r > best: best, kb = r, k
    return best, kb
def packs(d, ns):
    """Cremona criterion for balls B(ns) into B(d), all Fractions. Returns (ok, moves)."""
    D = lcm(d.denominator, *[x.denominator for x in ns])
    d = int(d * D); v = sorted(int(x * D) for x in ns if x != 0)  # ascending
    moves = 0
    while len(v) >= 3:
        n1, n2, n3 = v[-1], v[-2], v[-3]
        de = d - n1 - n2 - n3
        if de >= 0: break
        moves += 1; d += de; del v[-3:]
        for x in (n1 + de, n2 + de, n3 + de):
            if x < 0: return False, moves
            if x: bisect.insort(v, x)
    ok = d >= 0 and all(x >= 0 for x in v) and d * d >= sum(x * x for x in v) and (len(v) < 1 or d >= v[-1]) and (len(v) < 2 or d >= v[-1] + v[-2] or True)
    return ok, moves
def test(b, bs, a0, zs, K=1500):
    c = ech_convex(b, bs, K, slack=12)
    res = []
    for z in zs:
        lam, k = lamK(z, c)
        ok, mv = packs(lam * b, [lam * x for x in bs] + wexp(z))
        res.append((z, lam, k, ok, mv))
    return res
if __name__ == '__main__':
    b = int(sys.argv[1]); bs = [int(x) for x in sys.argv[2].split(',')]; a0 = Fr(sys.argv[3])
    Ns = [int(x) for x in sys.argv[4].split(',')]
    zs = [a0 + Fr(1, N) for N in Ns] + [a0 - Fr(1, N) for N in Ns]
    for z, lam, k, ok, mv in test(b, bs, a0, zs):
        side = 'R' if z > a0 else 'L'
        print('%s z=a0%+.2e lam=%s (k=%d) vol=%.6f  packs-at-lam=%s moves=%d' % (side, float(z - a0), lam if lam.denominator < 10**6 else '%.9f' % float(lam), k, float((z / (b*b - sum(x*x for x in bs))) ** .5 if False else (float(z) / (b*b - sum(x*x for x in bs))) ** .5), ok, mv))
