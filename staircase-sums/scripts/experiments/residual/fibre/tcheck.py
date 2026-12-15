"""Conjecture T check with no capacities: for each q >= 2 residual class in the given classes*.json files,
(1) Lemma F: Cremona-reduce W (fibre => (6.3) holds; negative entry => (6.3) fails);
(2) for fibre classes, kappa_+ and kappa_- from the F-frame; T holds iff kappa_+ > 1/4p and kappa_- > -1/4p.
Exact integers/Fractions. Writes one JSON line per class."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _os.path.join(_ROOT, 'scripts'))
from certify import watchdog; watchdog(2500)
from frame import *
out = open(sys.argv[1], 'w')
from collections import Counter
cnt = Counter()
for fn in sys.argv[2:]:
    C = json.load(open(fn))
    for key, d in sorted(C.items(), key=lambda t: (t[1]['per'], t[0])):
        p, q, b, bs = d['p'], d['q'], d['b'], d['bs']
        if q < 2: continue
        W, ops, Wr, fib, i1 = frame(b, bs, p, q)
        rec = dict(key=key, per=d['per'], p=p, q=q, fibre=fib)
        if fib:
            cR, kR, _ = constraints(b, bs, p, q, 1); cL, kL, _ = constraints(b, bs, p, q, -1)
            rec.update(kR=str(kR[0]), kL=str(kL[0]), TR=kR[0] > Fr(1, 4 * p), TL=kL[0] > Fr(-1, 4 * p),
                       gapR=str(kR[0] - Fr(1, 4 * p)), moves=len(ops))
            cnt[(d['per'], 'fibre', rec['TR'] and rec['TL'], rec['kL'] == '0')] += 1
        else:
            cnt[(d['per'], 'fails63')] += 1
        out.write(json.dumps(rec) + '\n'); out.flush()
for k in sorted(cnt): print(k, cnt[k])
