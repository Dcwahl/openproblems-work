"""Residual weight classes (per = 2(p+q), vol = 4pq) for per in [lo, hi]; same logic as residual/classes.py."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json, time
from fractions import Fraction as Fr
from math import isqrt
R=_os.path.join(_ROOT, 'scripts')
sys.path.insert(0, os.path.join(R,'experiments','conj123')); sys.path.insert(0,R)
from certify import watchdog
watchdog(3000)
from residual import domains, is_primitive
from ech import per_vol, convex_weights
lo, hi, outp = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
out = {}
for per in range(lo, hi + 1):
    t=time.time(); n=0
    for V in domains(per):
        _, vol = per_vol(V)
        r = Fr(per * per, vol) - 2
        if r <= 2: continue
        D = r * r - 4
        if isqrt(D.numerator) ** 2 != D.numerator or isqrt(D.denominator) ** 2 != D.denominator: continue
        a0 = (r + Fr(isqrt(D.numerator), isqrt(D.denominator))) / 2
        p, q = a0.numerator, a0.denominator
        if not (per == 2 * (p + q) and vol == 4 * p * q): continue
        if not is_primitive(V): continue
        b, bs = convex_weights(V)
        key = '(%d;%s)' % (b, ','.join(map(str, bs)))
        out.setdefault(key, {'per': per, 'vol': vol, 'p': p, 'q': q, 'b': b, 'bs': bs, 'Vs': []})
        out[key]['Vs'].append(V); n+=1
    print(per, n, 'domains', sum(1 for d in out.values() if d['per']==per), 'classes',
          sum(1 for d in out.values() if d['per']==per and d['q']>=2), 'with q>=2', round(time.time()-t,1), flush=True)
json.dump(out, open(outp, 'w'))
