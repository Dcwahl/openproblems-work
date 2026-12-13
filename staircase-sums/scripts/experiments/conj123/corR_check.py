"""(a) Corollary R territory: realisable monotone domains with rational a0 and den(L) >= 3 -> (6.3) must fail.
(b) which rational ellipsoids E(a,b) (a<b coprime) lie in the residual family per=2(p+q), vol=4pq."""
from fractions import Fraction as Fr
from math import gcd, isqrt
import numpy as np
from ech import per_vol, convex_weights, ech_convex
from residual import domains, is_primitive, N_ell
K = 3000
for per in range(3, 17):
    seen = set()
    for V in domains(per):
        if not is_primitive(V): continue
        _, vol = per_vol(V)
        r = Fr(per * per, vol) - 2
        if r < 2: continue
        D = r * r - 4
        if isqrt(D.numerator) ** 2 != D.numerator or isqrt(D.denominator) ** 2 != D.denominator: continue
        a0 = (r + Fr(isqrt(D.numerator), isqrt(D.denominator))) / 2
        p, q = a0.numerator, a0.denominator
        L = Fr(p + q, per)
        if L.denominator < 3: continue
        b, bs = convex_weights(V)
        if (b, tuple(bs)) in seen: continue
        seen.add((b, tuple(bs)))
        u, v = Fr(per * q, p + q), Fr(per * p, p + q)
        assert u.denominator == v.denominator == 1
        cX = ech_convex(b, bs, K, slack=10); cE = N_ell(int(u), int(v), K)
        bad = np.nonzero(cE > cX)[0]
        print(f'(a) per={per} vol={vol} a0={a0} L={L} weights=({b};{bs}): (6.3) ' + (f'fails first at k={int(bad[0])}, #fails(k<{K})={len(bad)}' if len(bad) else 'HOLDS (!)'))
print('(b) ellipsoids in residual family:')
for a in range(1, 200):
    for b in range(a + 1, 400):
        if gcd(a, b) != 1: continue
        per, vol = a + b + 1, a * b
        r = Fr(per * per, vol) - 2
        D = r * r - 4
        if D < 0 or isqrt(D.numerator) ** 2 != D.numerator or isqrt(D.denominator) ** 2 != D.denominator: continue
        a0 = (r + Fr(isqrt(D.numerator), isqrt(D.denominator))) / 2
        p, q = a0.numerator, a0.denominator
        print(f'   E({a},{b}) per={per} vol={vol} a0={a0} residual={per == 2*(p+q) and vol == 4*p*q}')
