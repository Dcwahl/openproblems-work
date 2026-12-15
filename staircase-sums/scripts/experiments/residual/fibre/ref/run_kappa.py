"""Referee driver 1: Lemma F on the whole census (per <= 32), kappa_+- on every class with (6.3).
Outputs JSON lines to kappa_census.jsonl."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json, time
sys.path.insert(0, _os.path.join(_ROOT, 'scripts'))
from certify import watchdog
watchdog(2500)
from fractions import Fraction as Fr
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from refcore import *
from kappa import frame_classes, rows, kappa

RR = _ROOT
C = {}
C.update(json.load(open(os.path.join(RR, 'scripts/experiments/residual/classes26.json'))))
C.update(json.load(open(_os.path.join(_ROOT, 'scripts/experiments/residual/classes32.json'))))
files = [os.path.join(RR, 'results/residual', f) for f in ('census20.jsonl', 'census26.jsonl')] + [_os.path.join(_ROOT, 'results/residual/census32.jsonl')]
recs = {}
for f in files:
    for l in open(f):
        r = json.loads(l)
        if r['key'] not in recs:
            recs[r['key']] = r
cnt = Counter()
out = open('kappa_census.jsonl', 'w')  # written to the working directory
t0 = time.time()
for key, r in recs.items():
    d = C[key]
    p, q, b, bs = d['p'], d['q'], d['b'], d['bs']
    assert 3 * b - sum(bs) == 2 * (p + q) and b * b - sum(x * x for x in bs) == 4 * p * q
    fr = frame_classes(b, bs, p, q, check_exc=(r['status'] != 'fails63'))
    lemF = fr['status']
    # Lemma F consistency with census: fails63 <=> reduction hits negative
    cnt[(r['status'] == 'fails63', lemF)] += 1
    rec = dict(key=key, p=p, q=q, status=r['status'], lemF=lemF)
    if lemF == 'F':
        rR = rows(b, bs, p, q, +1, fr)
        rL = rows(b, bs, p, q, -1, fr)
        kR = kappa(rR); kL = kappa(rL)
        if r['status'] == 'prop5':
            sl = Fr(1, 2 * p)
        elif r['status'] == 'thmQ':
            sl = Fr(r['line']['np'], r['line']['c'])
        else:
            sl = None
        rec.update(kR=str(kR[0]), kRrow=kR[1], kL=str(kL[0]), kLrow=kL[1], census_slope=str(sl),
                   agree=(kR[0] == sl), strictR=kR[0] > Fr(1, 4 * p), strictL=kL[0] > Fr(-1, 4 * p),
                   gapR=str(kR[0] - Fr(1, 4 * p)), gapL=str(kL[0] + Fr(1, 4 * p)), N=fr['N'], nops=len(fr['ops']))
        cnt[('agree', kR[0] == sl)] += 1
        cnt[('kL', str(kL[0]))] += 1
        cnt[('strict both', kR[0] > Fr(1, 4 * p) and kL[0] > Fr(-1, 4 * p))] += 1
    out.write(json.dumps(rec) + '\n'); out.flush()
print(cnt)
print('time', time.time() - t0)
