"""Status table for all primitive monotone residual classes with per <= 26."""
import json, os
from collections import Counter, defaultdict
_H = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(_H, 'classes26.json')))
R = [json.loads(l) for f in ('census20.jsonl', 'census26.jsonl') for l in open(os.path.join(_H, '..', '..', '..', 'results', 'residual', f))]
assert len(R) == len({r['key'] for r in R}) == sum(d['q'] >= 2 for d in C.values())
T = defaultdict(Counter)
for d in C.values():
    if d['q'] == 1: T[d['per']]['ThmP(q=1)'] += 1
for r in R: T[r['per']][r['status']] += 1
cols = ['fails63', 'prop5', 'ThmP(q=1)', 'thmQ', 'open']
print('per | ' + ' | '.join(cols) + ' | total')
tot = Counter()
for per in sorted(T):
    print('%3d | ' % per + ' | '.join('%d' % T[per][c] for c in cols) + ' | %d' % sum(T[per].values()))
    tot.update(T[per])
print('all | ' + ' | '.join('%d' % tot[c] for c in cols) + ' | %d' % sum(tot.values()))
print()
print('by (per, a0) for q >= 2:')
G = defaultdict(Counter)
for r in R: G[(r['per'], '%d/%d' % (r['p'], r['q']))][r['status']] += 1
for k in sorted(G): print(k, dict(G[k]))
print()
print('fail (6.3) first k histogram:', Counter(r['k63'] for r in R if r['status'] == 'fails63'))
print('Prop 5 tight indices (left m, right n):', Counter((r['left'][0], r['right'][0]) for r in R if r['status'] == 'prop5'))
print('Theorem Q classes:')
for r in R:
    if r['status'] == 'thmQ':
        L = r['line']; Q = r['thmQ']
        print('  %-22s per %d a0=%d/%d line (%d+%dz)/%d k=%d delta=%d x0=%d checked t<=%d (L)=%s R=%s B=%s left m=%s s0=%s eps1=%s cremona %s'
              % (r['key'], r['per'], r['p'], r['q'], L['mp'], L['np'], L['c'], L['k'], Q['delta'], Q['x0'], Q['TD'], Q['L'], Q['R'], Q['B'], r['left'][0], r['s0'], r['eps1'], r['cremona']))
