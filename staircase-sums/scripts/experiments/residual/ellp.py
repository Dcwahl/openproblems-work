"""Lemma candidate: for integer p >= 2, c_{E(1,p)}(z) = (p+z)/(2p) for z in [p, p+delta_p).
Target E(1,p) = convex toric with weights (p; p-1, 1^(p-1)) [complement of E(1,p) in B(p) ~ E(p-1,p)]; check these reproduce N_k(1,p).
Lower bound: N_{3p+1}(z) = p+z, N_{3p+1}(p) = 2p. Upper bound: Cremona at lam = (p+z)/(2p)."""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _H)
import sys, random
from fractions import Fraction as Fr
import numpy as np
from cremona import ech_convex, lamK, packs, wexp
random.seed(2)
for p in range(2, 9):
    K = 800
    c = ech_convex(p, [p - 1] + [1] * (p - 1), K, slack=12)
    Np = np.array(sorted(m + n * p for m in range(4 * K) for n in range(4 * K // p + 2) if m + n * p <= int((2 * K * p) ** .5) + 2 * p + 5)[:K])
    same = bool((c == Np).all())
    worst = None; fails = 0; ks = set(); deltas = []
    for t in range(40):
        z = p + Fr(random.randint(1, 10**5), random.choice([10**6, 10**7, 10**8]) + random.randint(1, 99))
        lam = Fr(p) + z; lam /= 2 * p
        lk, k = lamK(z, c); ks.add(k)
        ok, mv = packs(lam * p, [lam * (p - 1)] + [lam] * (p - 1) + wexp(z))
        fails += (not ok) or (lk != lam)
    # how far right does it hold? scan z = p + j/100
    edge = None
    for j in range(1, 100):
        z = p + Fr(j, 100); lam = (p + z) / (2 * p)
        ok, _ = packs(lam * p, [lam * (p - 1)] + [lam] * (p - 1) + wexp(z))
        if not ok: edge = z; break
    print('p=%d weights reproduce N(1,p): %s | 40 random z in (p, p+0.1): fails %d, max-k %s | first failure of the line on grid z=p+j/100: %s' % (p, same, fails, sorted(ks), edge), flush=True)
