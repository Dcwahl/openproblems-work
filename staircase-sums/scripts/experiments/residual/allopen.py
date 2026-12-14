"""All residual classes left open by Prop 5 (tight20.log 'left_only' rows + (6,8)): exact Cremona certificate that c_X(z) = lam_K(z) at 40 random rationals z in (a0, a0 + 0.05), and record the maximizing index / line."""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _H)
import re, random, sys
from fractions import Fraction as Fr
from cremona import ech_convex, lamK, packs, wexp
sys.path.insert(0, os.path.join(_H, '..', '..'))
from certify import watchdog
watchdog(2000)
random.seed(3)
cases = [(4, [2, 1, 1, 1, 1], Fr(2))]
for line in open(os.path.join(_H, '..', '..', '..', 'results', 'residual', 'tight20.log')):
    m = re.match(r'per\s+\d+ vol\s+\d+ a0 (\d+)/(\d+) \((\d+);([\d,]+)\).*left_only', line)
    if m: cases.append((int(m.group(3)), [int(x) for x in m.group(4).split(',')], Fr(int(m.group(1)), int(m.group(2)))))
tot_fail = 0
for b, bs, a0 in cases:
    c = ech_convex(b, bs, 1200, slack=12)
    fails = 0; lines = set()
    for t in range(40):
        z = a0 + Fr(random.randint(1, 10**5), random.choice([2 * 10**6, 10**7, 10**8]) + random.randint(1, 99))
        lam, k = lamK(z, c)
        ok, mv = packs(lam * b, [lam * x for x in bs] + wexp(z)); fails += (not ok)
        lines.add((k, int(c[k])))
    tot_fail += fails
    print('(%d;%s) a0=%s: Cremona fails %d/40; maximizing (k, c_k): %s' % (b, ','.join(map(str, bs)), a0, fails, sorted(lines)), flush=True)
print('classes', len(cases), 'total failures', tot_fail)
