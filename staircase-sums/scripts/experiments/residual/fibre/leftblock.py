"""For each census class with (6.3): list left flat classes (c_s = 0, c_mu > 0) pulled back; does one have its
ellipsoid support inside block 0 (the floor(a0) unit weights)?  Also record the min |m_X| type."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frame import *
from binding import inv
RR = _ROOT
C = {}; C.update(json.load(open(os.path.join(RR, 'scripts/experiments/residual/classes26.json')))); C.update(json.load(open(_os.path.join(_ROOT, 'scripts/experiments/residual/classes32.json'))))
files = [os.path.join(RR, 'results/residual', f) for f in ('census20.jsonl', 'census26.jsonl')] + [_os.path.join(_ROOT, 'results/residual/census32.jsonl')]
seen = set(); tot = blk = 0; deg = {}
for f in files:
    for l in open(f):
        r = json.loads(l)
        if r['key'] in seen or r['status'] == 'fails63': continue
        seen.add(r['key']); d = C[r['key']]; p, q, b, bs = d['p'], d['q'], d['b'], d['bs']
        cons, worst, info = constraints(b, bs, p, q, -1); PA, PB, UF, tau, i1, ops = info
        n = len(bs); k0 = p // q; N = len(PA) - 1
        ok = False; mind = None
        for (nm, cm, cs) in cons:
            if cm > 0 and cs == 0 and nm != 'F-Etail':
                i = int(nm.split('E')[-1])
                if nm.startswith('F-'): e = [1] + [0] * N; e[i1] = 1; e[i] = 1
                else: e = [0] * (N + 1); e[i] = -1
                E = inv(ops, e)
                if all(x == 0 for x in E[1 + n + k0:]): ok = True; mind = E[0] if mind is None else min(mind, E[0])
        tot += 1; blk += ok; deg[mind] = deg.get(mind, 0) + 1
        if not ok: print('no block-0 flat class:', r['key'], '%d/%d' % (p, q))
print('classes', tot, 'with a block-0 flat class', blk, ' degrees of best such class:', deg)
