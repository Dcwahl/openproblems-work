"""Residual weight classes for per in [lo, hi], streaming: same classes as classes_ext.py, but the domains are
generated one at a time (no list of all domains), and only one polygon is kept per class, so memory stays small.
Writes one JSON file per perimeter: OUTDIR/classes<per>.json."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json, time
from fractions import Fraction as Fr
from math import isqrt
R = _os.path.join(_ROOT, 'scripts')
sys.path.insert(0, os.path.join(R, 'experiments', 'conj123')); sys.path.insert(0, R)
from certify import watchdog
watchdog(2000)
from residual import primitive_dirs, is_primitive
from ech import per_vol, convex_weights

def domains_iter(per):
    """Same domains as residual.domains(per), in the same order, yielded one at a time."""
    D = primitive_dirs(per)
    edges = []
    def rec(i, used):
        if used == per:
            if edges:
                x0 = sum(a * m for a, c, m in edges); y0 = sum(c * m for a, c, m in edges)
                if x0 and y0:
                    V = [(0, y0)]; x, y = 0, y0
                    for a, c, m in edges:
                        x += a * m; y -= c * m; V.append((x, y))
                    yield V
            return
        for j in range(i, len(D)):
            a, c = D[j]; w = a + c + 1; m = 1
            while used + m * w <= per:
                edges.append((a, c, m))
                yield from rec(j + 1, used + m * w)
                edges.pop(); m += 1
    yield from rec(0, 0)

lo, hi, outdir = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
for per in range(lo, hi + 1, 2):
    t = time.time(); n = 0; out = {}
    for V in domains_iter(per):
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
        d = out.setdefault(key, {'per': per, 'vol': vol, 'p': p, 'q': q, 'b': b, 'bs': bs, 'Vs': [V], 'ndomains': 0})
        d['ndomains'] += 1; n += 1
    json.dump(out, open(os.path.join(outdir, 'classes%d.json' % per), 'w'))
    print(per, n, 'domains', len(out), 'classes', sum(1 for d in out.values() if d['q'] >= 2), 'with q>=2',
          round(time.time() - t, 1), flush=True)
