"""Exact check of the recursion step in Proposition FAM: the Cremona move on three q-entries sends
W0(q,r) = (r+2q; r, q^4, 2WE(q,r)) to W(q,r) = (q+2r; q, r^4, 2r w(q/r)) (as multisets), and base W0(1,0)=(2;0,1^4) -> F."""
import sys, os
from fractions import Fraction as Fr
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frame import cremona, wexp
def WE(a, b):
    out = []
    while b > 0:
        k = a // b; out += [b] * k; a, b = b, a - k * b
    return out
n = 0
for q in range(2, 121):
    for r in range(1, q):
        if gcd(q, r) != 1: continue
        W0 = [r + 2 * q, r, q, q, q, q] + [2 * v for v in WE(q, r)]
        x = cremona(W0, 2, 3, 4)
        Wqr = [q + 2 * r, q, r, r, r, r] + [int(2 * r * v) for v in wexp(Fr(q, r))]
        assert x[0] == Wqr[0] and sorted(v for v in x[1:] if v) == sorted(v for v in Wqr[1:] if v), (q, r)
        n += 1
print('recursion step verified for', n, 'pairs (q <= 120)')
print('base:', cremona([2, 0, 1, 1, 1, 1], 2, 3, 4))
