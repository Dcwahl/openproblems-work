"""Referee driver 5: capacity-free check of kappa_+- (own code) on all q>=2 classes per 34..42 (agent's enumeration in fibre/ext)."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json
sys.path.insert(0, _os.path.join(_ROOT, 'scripts'))
from certify import watchdog
watchdog(2500)
from fractions import Fraction as Fr
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kappa import frame_classes, rows, kappa
EXT = _os.environ.get('FIBRE_EXT', 'ext')  # classes34..42.json from ../classes_ext.py (not in the repo: 18 MB)
cnt = Counter(); mingap = None; minL = None; worst = None
for per in (34, 36, 38, 40, 42):
    d = json.load(open(_os.path.join(EXT, 'classes%d.json' % per)))
    for key, v in d.items():
        p, q, b, bs = v['p'], v['q'], v['b'], v['bs']
        if q < 2: continue
        assert 3*b - sum(bs) == 2*(p+q) == per and b*b - sum(x*x for x in bs) == 4*p*q
        fr = frame_classes(b, bs, p, q, check_exc=True)
        cnt[(per, fr['status'])] += 1
        if fr['status'] != 'F': continue
        kR = kappa(rows(b, bs, p, q, 1, fr)); kL = kappa(rows(b, bs, p, q, -1, fr))
        g = kR[0] - Fr(1, 4*p); gl = kL[0] + Fr(1, 4*p)
        cnt[('strictR', g > 0)] += 1; cnt[('strictL', gl > 0)] += 1; cnt[('kL', str(kL[0]))] += 1
        cnt[('kR=1/2p', kR[0] == Fr(1, 2*p))] += 1
        if mingap is None or g < mingap: mingap, worst = g, (key, str(kR[0]))
        if minL is None or gl < minL: minL = gl
print(sorted(cnt.items(), key=str)); print('min gapR', mingap, worst, 'min gapL', minL)
