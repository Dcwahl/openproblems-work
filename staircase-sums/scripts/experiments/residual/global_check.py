"""Consistency check of Theorem P(i): (L) implies c_X(z) <= (z+p)/(4p) for EVERY z > p.
So max_{k<K} N_k(z)/c_k(X) must never exceed (z+p)/(4p) for z > p. Exact rationals.
Also checks the lower bound N_{3p+1}(z) = z + p on [p, p + 1/2].  usage: global_check.py classes.json K"""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _H)
import sys, json
from fractions import Fraction as Fr
from math import isqrt
sys.path.insert(0, os.path.join(_H, '..', 'conj123'))
sys.path.insert(0, os.path.join(_H, '..', '..'))
from certify import watchdog
watchdog(2000)
from ech import ech_convex


def Nlist(a, K):
    M = 2 * isqrt(int(2 * K * a) + 1) + int(a) + 10
    vals = sorted(Fr(m) + n * a for n in range(int(M / a) + 2) for m in range(M + 1) if m + n * a <= M)
    assert len(vals) >= K
    return vals[:K]


C = json.load(open(sys.argv[1]))
K = int(sys.argv[2])
worst_all = None
for key, d in sorted(C.items(), key=lambda t: (t[1]['p'], t[0])):
    if d['q'] != 1:
        continue
    p = d['p']
    c = ech_convex(d['b'], list(d['bs']), K, slack=12)
    zs = [p + Fr(j, 11) for j in range(1, 34)] + [p + Fr(1, 2)]
    worst = None
    for z in zs:
        N = Nlist(z, K)
        F = max(N[k] / int(c[k]) for k in range(1, K))
        ratio = F / ((z + p) / (4 * p))
        worst = ratio if worst is None or ratio > worst else worst
        if z <= p + Fr(1, 2):
            assert N[3 * p + 1] == z + p
    worst_all = worst if worst_all is None or worst > worst_all else worst_all
    print('%-26s p=%d  max over z in (p, p+3] of F_K(z)/((z+p)/(4p)) = %s (%.6f)' % (key, p, worst, float(worst)), flush=True)
print('overall max ratio:', worst_all, '(must be <= 1)')
