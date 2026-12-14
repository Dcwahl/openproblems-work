"""Exact local rigidity check at a rational a0 = p/q for residual classes (per = 2(p+q), vol = 4pq).
E(1,a0)-capacities scaled by 2q are c_k(E(2q,2p)) = sorted 2(q m + p n). For a convex toric X with (6.3):
 LEFT  : exists m >= 1 with c_k(X) = 2qm at k = last index of value 2qm  => c(a) = c(a0) on (a0-d, a0]   (no ascending staircase)
 RIGHT : exists 1 <= n < q with c_k(X) = 2pn at k = index of value 2pn (unique rep, since n < q) => c(a) = a/(2p) on [a0, a0+d)
Exact integers throughout."""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _H)
import sys, json
import numpy as np
sys.path.insert(0, os.path.join(_H, '..', 'conj123'))
from fractions import Fraction as Fr
from math import isqrt
from residual import domains, is_primitive
from ech import per_vol, convex_weights, ech_convex
sys.path.insert(0, os.path.join(_H, '..', '..'))
from certify import watchdog
watchdog(2500)
def ell_caps(q, p, K):
    M = 2 * int((2 * K * p * q) ** 0.5) + 2 * (p + q) + 10
    v = sorted(2 * (q * m + p * n) for m in range(M // (2 * q) + 2) for n in range(M // (2 * p) + 2) if 2 * (q * m + p * n) <= M)
    assert len(v) >= K; return np.array(v[:K], dtype=np.int64)
maxper = int(sys.argv[1]); K = int(sys.argv[2])
classes = {}
for per in range(3, maxper + 1):
    for V in domains(per):
        if not is_primitive(V): continue
        p_, vol = per_vol(V); r = Fr(per * per, vol) - 2
        if r <= 2: continue
        D = r * r - 4
        if isqrt(D.numerator) ** 2 != D.numerator or isqrt(D.denominator) ** 2 != D.denominator: continue
        a0 = (r + Fr(isqrt(D.numerator), isqrt(D.denominator))) / 2; p, q = a0.numerator, a0.denominator
        if not (per == 2 * (p + q) and vol == 4 * p * q): continue
        w = convex_weights(V); classes.setdefault((w[0], tuple(w[1])), (per, vol, p, q))
summary = {'fails63': 0, 'both': 0, 'left_only_q1': 0, 'left_only_qge2': 0, 'none': 0}
for (b, bs), (per, vol, p, q) in sorted(classes.items(), key=lambda t: (t[1][0], t[1][1], t[0])):
    c = ech_convex(b, list(bs), K, slack=12); cE = ell_caps(q, p, K)
    if (cE > c).any():
        summary['fails63'] += 1; print('per %2d vol %3d a0 %d/%d (%d;%s): (6.3) fails at k=%d' % (per, vol, p, q, b, ','.join(map(str, bs)), int(np.nonzero(cE > c)[0][0]))); continue
    left = None
    for m in range(1, 50):
        T = 2 * q * m; idx = np.nonzero(cE == T)[0]
        if len(idx) == 0: continue
        k = int(idx[-1])
        if c[k] == T: left = (m, k); break
    right = None
    for n in range(1, q):
        T = 2 * p * n; idx = np.nonzero(cE == T)[0]; assert len(idx) == 1
        k = int(idx[0])
        if c[k] == T: right = (n, k); break
    tag = 'both' if (left and right) else ('left_only_q1' if (left and q == 1) else ('left_only_qge2' if left else 'none'))
    summary[tag] += 1
    print('per %2d vol %3d a0 %d/%d (%d;%s): (6.3) holds; LEFT tight %s; RIGHT tight %s -> %s' % (per, vol, p, q, b, ','.join(map(str, bs)), left, right if q > 1 else '(q=1: n/a)', tag), flush=True)
print('summary', summary)
