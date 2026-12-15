"""For the family (p+2q; p, q^4), p = qM + r (M >= 3, 1 <= r < q, gcd(r,q)=1):
(1) verify symbolically-in-M identity: W ~ W0(q,r) = (r+2q; r, q^4, 2 WE(q,r)) by explicit flips (checked exactly for M = 3..8);
(2) check W0(q,r) Cremona-reduces to F for all 2 <= q <= QMAX. Exact integers."""
import os, sys
from fractions import Fraction as Fr
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frame import reduce_track, is_fibre, cremona, wexp, dot
def WE(a, b):
    """integer weight expansion of the pair (a, b), a >= b > 0"""
    out = []
    while b > 0:
        k = a // b; out += [b] * k; a, b = b, a - k * b
    return out
QMAX = int(sys.argv[1])
# (1) flips: position 1 = p-coordinate
for q in range(2, 9):
    for r in range(1, q):
        if gcd(q, r) != 1: continue
        for M in range(3, 9):
            p = q * M + r
            W = [p + 2 * q, p, q, q, q, q] + [int(2 * q * x) for x in wexp(Fr(p, q))]
            assert W[6:] == [2 * q] * M + [2 * x for x in WE(q, r)]
            x = list(W); pos2q = list(range(6, 6 + M))
            while len(pos2q) >= 2:
                i, j = pos2q.pop(), pos2q.pop(); x = cremona(x, 1, i, j)
            if pos2q: x = cremona(x, 1, pos2q.pop(), 2)        # pair (2q, q): -> (q, 0)
            y = [x[0], x[1]] + sorted([v for v in x[2:] if v], reverse=True)
            W0 = [r + 2 * q, r, q, q, q, q] + [2 * v for v in WE(q, r)]
            assert y == [W0[0], W0[1]] + sorted(W0[2:], reverse=True), (q, r, M, y, W0)
print('flip identity W ~ W0 verified for q <= 8, M = 3..8')
n = bad = 0
for q in range(2, QMAX + 1):
    for r in range(1, q):
        if gcd(q, r) != 1: continue
        W0 = [r + 2 * q, r, q, q, q, q] + [2 * v for v in WE(q, r)]
        assert dot(W0, W0) == 0 and 3 * W0[0] - sum(W0[1:]) == 2
        ops, Wr = reduce_track(W0)
        f, _ = is_fibre(Wr); n += 1
        if not f: bad += 1; print('NOT F', q, r, Wr[:8])
print('W0(q,r) checked', n, 'not fibre', bad)
