"""Markdown table of certified results.  usage: make_table.py results/*.jsonl"""
import sys, json
from fractions import Fraction as F
rows = {}
for fn in sys.argv[1:]:
    for l in open(fn):
        o = json.loads(l)
        if o['r'] not in rows or o['status'] == 'certified': rows[o['r']] = o
key = lambda r: (int(r.split('/')[1]), F(r))
from math import lcm
def unit(o):
    a, b = F(o['rho_exact'][0]), F(o['rho_exact'][1]); d = lcm(a.denominator, b.denominator)
    t = '%d + %d√%d' % (a * d, b * d, o['D']); return t if d == 1 else '(%s)/%d' % (t, d)
print('| r | D | cells | levels per period | lam+ | lam- | Perron root rho (exact) | max S ~ c log n, c = lam+/log rho | min S ~ c log n, c = |')
print('|---|---|---|---|---|---|---|---|---|')
for r in sorted(rows, key=key):
    o = rows[r]
    if o['status'] != 'certified': print('| %s | %d | | | not certified (%s) | | | | |' % (r, F(r).numerator ** 2 - 4 * F(r).denominator ** 2, o['status'])); continue
    print('| %s | %d | %d | %d | %s | %s | %s | %.4f | %.4f |' % (r, o['D'], o['cells'], o['L'], o['lam_plus'], o['lam_minus'], unit(o), o['rate_plus'], o['rate_minus']))
