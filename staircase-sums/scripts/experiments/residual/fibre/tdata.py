"""Conjecture T data: Y = PA + 4p PB+, Z = PA - 4p PB-, G = Phi(E_last). Check identities and look at the
binding classes' ellipsoid support."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frame import *
from binding import inv
RR = _ROOT
def load():
    C = {}; C.update(json.load(open(os.path.join(RR, 'scripts/experiments/residual/classes26.json')))); C.update(json.load(open(_os.path.join(_ROOT, 'scripts/experiments/residual/classes32.json'))))
    files = [os.path.join(RR, 'results/residual', f) for f in ('census20.jsonl', 'census26.jsonl')] + [_os.path.join(_ROOT, 'results/residual/census32.jsonl')]
    seen = set(); out = []
    for f in files:
        for l in open(f):
            r = json.loads(l)
            if r['key'] in seen or r['status'] == 'fails63': continue
            seen.add(r['key']); out.append(C[r['key']] | {'key': r['key']})
    return out
if __name__ == '__main__':
    from collections import Counter
    pat = Counter()
    for d in load():
        p, q, b, bs = d['p'], d['q'], d['b'], d['bs']; n = len(bs)
        cR, kR, iR = constraints(b, bs, p, q, 1); cL, kL, iL = constraints(b, bs, p, q, -1)
        PA, PBp, _, _, i1, ops = iR; PBm = iL[1]
        N = len(PA) - 1; pq4 = 4 * p * q
        Y = [a + 4 * p * x for a, x in zip(PA, PBp)]; Z = [a - 4 * p * x for a, x in zip(PA, PBm)]
        el = [0] * (N + 1); el[N] = -1; G = apply_ops(ops, el)
        assert Z == [y - pq4 * g for y, g in zip(Y, G)]
        assert Y[0] - Y[i1] == pq4 and G[0] - G[i1] == 2
        idx = [i for i in range(1, N + 1) if i != i1]
        sY = sum(Y[i] * (Y[i] - pq4) for i in idx); sZ = sum(Z[i] * (Z[i] + pq4) for i in idx)
        assert sY == -pq4 * (pq4 + 2 * p - 2 * q + 1) and sZ == -pq4 * (pq4 - 2 * p + 2 * q + 1), (d['key'], sY, sZ)
        badR = [i for i in idx if not (0 <= Y[i] <= pq4)]; badL = [i for i in idx if not (-pq4 <= Z[i] <= 0)]
        assert (len(badR) > 0) == (kR[0] > Fr(1, 4 * p)) and (len(badL) > 0) == (kL[0] > Fr(-1, 4 * p))
        # binding right class: w-support pattern
        k0 = p // q
        sup = []
        for (nm, cm, cs) in cR:
            if cm > 0 and Fr(-cs, cm) == kR[0] and nm != 'F-Etail':
                i = int(nm.split('E')[-1])
                if nm.startswith('F-'): e = [1] + [0] * N; e[i1] = 1; e[i] = 1
                else: e = [0] * (N + 1); e[i] = -1
                E = inv(ops, e); w = E[1 + n:]
                last = max([j for j in range(len(w)) if w[j]] or [-1])
                sup.append(last + 1 - k0)
        pat[min(sup)] += 1
    print('identities OK; right binding class: (last w-index used) - floor(a0) ->', dict(pat))
