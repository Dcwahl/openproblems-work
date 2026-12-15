"""Extra stress scope for refcheck.check_class: FAM family (p+2q; p, q^4) for coprime p > 3q, q >= 2, p <= 260,
and abstract classes with n = 3, b <= 90 (any p/q with q >= 2)."""
import sys, json, time
from math import gcd, isqrt
from collections import Counter
from fractions import Fraction as Fr
sys.argv = [sys.argv[0]] + sys.argv[1:]
import refcheck as R
stats = {'n_strict_minus_bound': Counter(), 'supp_minus_bound': Counter(), 'm': Counter(), 'n': Counter(),
         'D_witness_is_argmax': Counter(), 'DL_witness_is_argmax': Counter()}
cnt = Counter(); T0 = time.time()
items = []
for q in range(2, 80):
    for p in range(3 * q + 1, 261):
        if gcd(p, q) == 1: items.append(('FAM(%d,%d)' % (p, q), p, q, p + 2 * q, [p, q, q, q, q], 'fam'))
for b in range(3, 91):
    for b1 in range(1, b):
        for b2 in range(1, b1 + 1):
            for b3 in range(1, b2 + 1):
                per = 3 * b - b1 - b2 - b3; vol = b * b - b1 * b1 - b2 * b2 - b3 * b3
                if per % 2 or vol % 4 or vol <= 0: continue
                s, pr = per // 2, vol // 4; disc = s * s - 4 * pr
                if disc <= 0: continue
                r = isqrt(disc)
                if r * r != disc: continue
                p, q = (s + r) // 2, (s - r) // 2
                if q >= 2 and gcd(p, q) == 1: items.append(('(%d;%d,%d,%d)' % (b, b1, b2, b3), p, q, b, [b1, b2, b3], 'n3'))
out = open(sys.argv[1], 'w')
for (k, p, q, b, bs, tag) in items:
    if time.time() - T0 > 800: print('TIMEOUT'); break
    rec = R.check_class(k, p, q, b, bs, stats); cnt[(tag, rec['fibre'])] += 1
    if rec['fibre']: out.write(json.dumps(rec) + '\n')
for k in sorted(cnt, key=str): print(k, cnt[k])
for k, v in stats.items(): print(k, dict(v) if isinstance(v, Counter) else v)
print('time %.1fs' % (time.time() - T0))
