"""Referee: enumerate residual weight classes (per <= 20) with one upper boundary V each (read-only use of repo code)."""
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
from residual import domains, is_primitive
from ech import per_vol, convex_weights

maxper = int(sys.argv[1]) if len(sys.argv) > 1 else 20
out = {}
for per in range(3, maxper + 1):
    for V in domains(per):
        if not is_primitive(V):
            continue
        _, vol = per_vol(V)
        r = Fr(per * per, vol) - 2
        if r <= 2:
            continue
        D = r * r - 4
        if isqrt(D.numerator) ** 2 != D.numerator or isqrt(D.denominator) ** 2 != D.denominator:
            continue
        a0 = (r + Fr(isqrt(D.numerator), isqrt(D.denominator))) / 2
        p, q = a0.numerator, a0.denominator
        if not (per == 2 * (p + q) and vol == 4 * p * q):
            continue
        b, bs = convex_weights(V)
        key = '(%d;%s)' % (b, ','.join(map(str, bs)))
        out.setdefault(key, {'per': per, 'vol': vol, 'p': p, 'q': q, 'b': b, 'bs': bs, 'Vs': []})
        out[key]['Vs'].append(V)
json.dump(out, open(sys.argv[2], 'w'))
print(len(out), 'classes;', sum(len(v['Vs']) for v in out.values()), 'domains')
