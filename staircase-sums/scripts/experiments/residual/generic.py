"""Random rationals z in (a0, a0 + h) with long continued fractions; check c(z) = lam_K(z) via Cremona, and whether lam_K is the k*-line."""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _H)
import sys, random
from fractions import Fraction as Fr
from cremona import ech_convex, lamK, packs, wexp
sys.path.insert(0, os.path.join(_H, '..', '..'))
from certify import watchdog
watchdog(2000)
random.seed(1)
cases = [(4, [1,1,1,1], Fr(3)), (5, [3,1,1,1,1], Fr(3)), (5, [2,2,1], Fr(4)), (6, [4,1,1,1,1], Fr(4)), (5, [2,1], Fr(5)), (5, [1], Fr(6)), (7, [4,3], Fr(6)),
         (9, [7,1,1,1,1], Fr(7)), (4, [2,1,1,1,1], Fr(2)), (11, [7,2,2,2,2], Fr(7, 2))]
for b, bs, a0 in cases:
    c = ech_convex(b, bs, 1500, slack=12)
    bad = 0; ks = set(); n = 0; maxmv = 0
    for t in range(60):
        h = Fr(1, random.choice([20, 100, 1000, 10**4]))
        z = a0 + h * Fr(random.randint(1, 10**6), 10**6 + random.randint(1, 999))
        if z <= a0: continue
        lam, k = lamK(z, c)
        ok, mv = packs(lam * b, [lam * x for x in bs] + wexp(z)); n += 1; maxmv = max(maxmv, mv)
        ks.add(k); bad += (not ok)
        if not ok: print('   FAIL z=%s (a0%+.2e) lam=%s k=%d' % (z, float(z - a0), float(lam), k))
    print('(%d;%s) a0=%s: %d random z right of a0, Cremona fails at lam_K: %d, maximizing k: %s, max moves %d' % (b, ','.join(map(str, bs)), a0, n, bad, sorted(ks), maxmv), flush=True)
