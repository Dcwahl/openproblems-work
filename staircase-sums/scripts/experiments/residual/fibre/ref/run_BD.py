"""Referee driver 4: (A)/(B) identities of REPORT_T on all 127 classes (own rows), and Prop T-L witnesses
(smallest t with cap_X(t) > H_T^+-(t)) for the 10 Theorem Q classes + 5 Prop 5 classes, exact lp.dp capacities."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json, random
sys.path.insert(0, _os.path.join(_ROOT, 'scripts'))
from certify import watchdog
watchdog(2500)
from fractions import Fraction as Fr
sys.path.insert(0, _os.path.join(_ROOT, 'scripts/experiments/residual'))
import lp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from refcore import *
from kappa import frame_classes, rows, kappa

RR = _ROOT
C = {}
C.update(json.load(open(os.path.join(RR, 'scripts/experiments/residual/classes26.json'))))
C.update(json.load(open(_os.path.join(_ROOT, 'scripts/experiments/residual/classes32.json'))))
K = {json.loads(l)['key']: json.loads(l) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kappa_census.jsonl'))}
keys = [k for k, r in K.items() if r['lemF'] == 'F']
okB = 0
okA = 0
for key in keys:
    d = C[key]; p, q, b, bs = d['p'], d['q'], d['b'], d['bs']
    fr = frame_classes(b, bs, p, q, check_exc=False)
    rR = {n: (cm, cs) for n, cm, cs in rows(b, bs, p, q, +1, fr)}
    rL = {n: (cm, cs) for n, cm, cs in rows(b, bs, p, q, -1, fr)}
    Y = {}; Z = {}
    for j in range(1, fr['N'] + 1):
        if j == fr['i1']:
            continue
        cm, cs = rR['E%d' % j]; Y[j] = cm + 4 * p * cs
        cm, cs = rL['E%d' % j]; Z[j] = cm - 4 * p * cs
    v = 4 * p * q
    lhsR = sum(y * (v - y) for y in Y.values()); rhsR = v * (v + 2 * p - 2 * q + 1)
    lhsL = sum((-z) * (v + z) for z in Z.values()); rhsL = v * (v - 2 * p + 2 * q + 1)
    okB += (lhsR == rhsR and lhsL == rhsL)
    # (A): kappa_+ > 1/4p iff some Y outside [0, v]; kappa_- > -1/4p iff some Z outside [-v, 0]
    kR = kappa(list((n, a, c) for n, (a, c) in rR.items())); kL = kappa(list((n, a, c) for n, (a, c) in rL.items()))
    a1 = (kR[0] > Fr(1, 4 * p)) == any(y < 0 or y > v for y in Y.values())
    a2 = (kL[0] > Fr(-1, 4 * p)) == any(z > 0 or z < -v for z in Z.values())
    okA += a1 and a2
print('(B) identities hold on', okB, 'of', len(keys), '; (A) equivalences hold on', okA)


def ehr0(p, q, t):
    return sum(1 for n in range(t // (2 * p) + 1) for m in range((t - 2 * p * n) // (2 * q) + 1))


def U(p, q, t, side):
    c = 0
    for n in range(t // (2 * p) + 1):
        rem = t - 2 * p * n
        if rem % (2 * q) == 0:
            m = rem // (2 * q)
            if (side > 0 and p * n > q * m) or (side < 0 and p * n < q * m):
                c += 1
    return c


thq = [k for k in keys if K[k]['status'] == 'thmQ']
random.seed(11)
p5 = random.sample(sorted(k for k in keys if K[k]['status'] == 'prop5'), 5)
for key in thq + p5:
    d = C[key]; p, q = d['p'], d['q']
    T = min(8 * p * q, 700)
    best = lp.dp(d['Vs'][0], T)
    cap = [int(x) for x in best]
    wit = {}
    for side in (1, -1):
        for t in range(T + 1):
            if cap[t] > ehr0(p, q, t) - U(p, q, t, side):
                wit[side] = (t, cap[t], ehr0(p, q, t) - U(p, q, t, side))
                break
    # (6.3) sanity: cap_X <= ehr0 on the range
    s63 = all(cap[t] <= ehr0(p, q, t) for t in range(T + 1))
    print(key, 'a0=%d/%d' % (p, q), 'witness+ (t,cap,H)=', wit.get(1), 'witness- =', wit.get(-1), '(6.3) on range:', s63, 'kR', K[key]['kR'], flush=True)
