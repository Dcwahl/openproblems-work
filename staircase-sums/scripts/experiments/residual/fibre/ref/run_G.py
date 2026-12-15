"""Referee: check REPORT_T (A) relation Z = Y - 4pq G, G = Phi(E_last), on all 127 census classes (own code)."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kappa import frame_classes, rows
RR = _ROOT
C = {}
C.update(json.load(open(os.path.join(RR, 'scripts/experiments/residual/classes26.json'))))
C.update(json.load(open(_os.path.join(_ROOT, 'scripts/experiments/residual/classes32.json'))))
K = [json.loads(l) for l in open('kappa_census.jsonl')]
ok = n = 0
for r in K:
    if r['lemF'] != 'F': continue
    d = C[r['key']]; p, q, b, bs = d['p'], d['q'], d['b'], d['bs']
    fr = frame_classes(b, bs, p, q, check_exc=False)
    rR = {nm: (a, c) for nm, a, c in rows(b, bs, p, q, 1, fr)}
    rL = {nm: (a, c) for nm, a, c in rows(b, bs, p, q, -1, fr)}
    good = True
    for j in range(1, fr['N'] + 1):
        if j == fr['i1']: continue
        Y = rR['E%d' % j][0] + 4 * p * rR['E%d' % j][1]
        Z = rL['E%d' % j][0] - 4 * p * rL['E%d' % j][1]
        g = fr['classes']['E%d' % j][fr['N']]
        good &= (Z == Y - 4 * p * q * g) and g >= 0
    n += 1; ok += good
print('Z = Y - 4pq G (G_j = coefficient of Phi^{-1}(E_j) on E_last, all >= 0):', ok, '/', n)
