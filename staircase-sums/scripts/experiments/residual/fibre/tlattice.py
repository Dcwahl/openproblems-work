"""Lattice form of Conjecture T: smallest t with cap_X(t) > H_T^+(t) (right) and > H_T^-(t) (left), where
H_T^{+-}(t) = ehr0(t) - #{(m,n)>=0 : 2qm + 2pn = t, pn > qm (+) / pn < qm (-)}.  Exact capacities: lp.dp."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _os.path.join(_ROOT, 'scripts'))
from certify import watchdog; watchdog(2500)
from frame import *
from lp import dp
from pivq import ehr0
from tdata import load
def hyp(p, q, t, sgn):
    c = 0
    for n in range(t // (2 * p) + 1):
        r = t - 2 * p * n
        if r % (2 * q) == 0:
            m = r // (2 * q)
            if (sgn > 0 and p * n > q * m) or (sgn < 0 and p * n < q * m): c += 1
    return c
from collections import Counter
st = Counter(); rows = []
for d in load():
    p, q = d['p'], d['q']; V = [tuple(v) for v in d['Vs'][0]]
    T = 8 * p * q
    cap = dp(V, T)
    tR = next((t for t in range(T + 1) if cap[t] > ehr0(p, q, t) - hyp(p, q, t, 1)), None)
    tL = next((t for t in range(T + 1) if cap[t] > ehr0(p, q, t) - hyp(p, q, t, -1)), None)
    rows.append((d['key'], p, q, tR, tL))
    st[('R', None if tR is None else (tR // (2 * q), tR % (2 * q) == 0))] += 0
    print(d['key'], '%d/%d' % (p, q), 'tR', tR, 'tR/2q', None if tR is None else str(Fr(tR, 2 * q)), 'tL', tL, 'tL/2q', None if tL is None else str(Fr(tL, 2 * q)), flush=True)
print('right witness found', sum(1 for r in rows if r[3] is not None), '/', len(rows), ' left', sum(1 for r in rows if r[4] is not None))
print('max tR/(4pq)', max(Fr(r[3], 4 * r[1] * r[2]) for r in rows if r[3]), ' max tL/2q', max(Fr(r[4], 2 * r[2]) for r in rows if r[4]))
