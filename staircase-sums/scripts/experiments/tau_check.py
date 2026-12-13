"""Is F_j^tau = -F_j, where F^tau has the jumps of F moved by tau(x) = -conj(x) mod 1, same weights?"""
import sys
sys.path.insert(0, '..')
from fractions import Fraction as Fr
from qd import QD
from intcase import setupF
def tau(x): return QD(-x.a, x.b).frac()        # -conj(x) = -(a - b sqrt D)
for per, vol in [(6, 4), (10, 20), (12, 16), (12, 18), (12, 24), (15, 25)]:
    r, a, delta, beta, Fj = setupF(per, vol)
    assert ((tau(delta) - delta).frac() == QD(0))
    out = []
    for j in range(1, per):
        F, pts, vals, mean, jumps = Fj(j)
        if not jumps: out.append('%d:flat' % j); continue
        J = {x.key(): w for x, w in jumps}
        Jt = {}
        for x, w in jumps: y = tau(x); Jt[y.key()] = Jt.get(y.key(), 0) + w
        neg = {k: -w for k, w in J.items()}
        same_pos = set(Jt) == set(J)
        out.append('%d:%s' % (j, 'tau=-F' if Jt == neg else ('tau=+F' if Jt == J else ('samepts' if same_pos else 'other'))))
    print(per, vol, 'r', r, ' '.join(out))
