"""Exact Prop 5 check for the non-monotone residual class (6,8): weights (4;2,1,1,1,1), a0 = 2."""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _H)
import sys, numpy as np
sys.path.insert(0, os.path.join(_H, '..', 'conj123'))
from ech import ech_convex
p, q, K = 2, 1, 1500
c = ech_convex(4, [2, 1, 1, 1, 1], K, slack=12)
v = sorted(2 * (q * m + p * n) for m in range(400) for n in range(400) if 2 * (q * m + p * n) <= 4000)[:K]
cE = np.array(v, dtype=np.int64)
print('c_0..c_12 of X :', list(c[:13])); print('c_0..c_12 of E(2,4):', list(cE[:13]))
print('(6.3) holds for k <', K, ':', bool((cE <= c).all()))
for m in range(1, 6):
    k = int(np.nonzero(cE == 2 * q * m)[0][-1]); print('m=%d last index k=%d c_k(X)=%d target %d tight=%s' % (m, k, c[k], 2 * q * m, c[k] == 2 * q * m))
