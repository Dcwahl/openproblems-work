"""Compare the F-frame first-order prediction with the census lines (left: slope 0; right: census line)."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frame import *
RR = _ROOT
C = {}
C.update(json.load(open(os.path.join(RR, 'scripts/experiments/residual/classes26.json'))))
C.update(json.load(open(_os.path.join(_ROOT, 'scripts/experiments/residual/classes32.json'))))
files = [os.path.join(RR, 'results/residual', f) for f in ('census20.jsonl', 'census26.jsonl')] + [_os.path.join(_ROOT, 'results/residual/census32.jsonl')]
from collections import Counter
cnt = Counter(); bad = []
seen = set()
for f in files:
    for l in open(f):
        r = json.loads(l)
        if r['key'] in seen: continue
        seen.add(r['key'])
        if r['status'] == 'fails63': continue
        d = C[r['key']]; p, q = d['p'], d['q']
        # census right slope
        if r['status'] == 'prop5':
            sl_c = Fr(1, 2 * p)
        else:
            L = r['line']; sl_c = Fr(L['np'], L['c'])
        consL, wL, _ = constraints(d['b'], d['bs'], p, q, -1)
        consR, wR, info = constraints(d['b'], d['bs'], p, q, +1)
        # left: c_X(a0 - s) ~ 1/2q + mu, need mu >= wL*s; predicted flat iff wL <= 0 and some constraint has c_s = 0... 
        left_pred = wL[0] if wL else None
        right_pred = wR[0] if wR else None
        okR = (right_pred == sl_c)
        cnt[(r['status'], 'L<=0' if left_pred is not None and left_pred <= 0 else 'L>0', 'R=' if okR else 'R!=')] += 1
        if not okR or left_pred > 0:
            bad.append((r['key'], p, q, r['status'], str(sl_c), str(right_pred), wR[1] if wR else None, str(left_pred)))
        print(r['key'], '%d/%d' % (p, q), r['status'], 'census slope', sl_c, '| F-frame R', right_pred, wR[1] if wR else '', '| L', left_pred, wL[1] if wL else '', flush=True)
print(cnt)
for x in bad: print('BAD', x)
