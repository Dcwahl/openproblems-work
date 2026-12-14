"""Independent re-implementation (main session) of Prop Q: (L), (R), (Lt) for q=1 residual classes,
capacities from CGHMP (2.7) via ech_convex (not lp.py); H_p by direct lattice counting (not the closed form);
Wormleighton onset with the strict reading x0 > 6p-2, window 8p."""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _H)
import json, sys
import numpy as np
sys.path.insert(0, os.path.join(_H, '..', 'conj123'))
from ech import ech_convex
sys.path.insert(0, os.path.join(_H, '..', '..'))
from certify import watchdog
watchdog(2000)
def ehr_p(p, t):   # #{(m,n) >= 0 : 2m + 2pn <= t}, by direct count
    return sum(t // 2 - p * n + 1 for n in range(t // (2 * p) + 1))
def H(p, t):
    d = (-(-t // (4 * p))) if t % 2 == 0 else 0
    dl = 1 if (t % 2 == 0 and 0 < t % (4 * p) < 2 * p) else 0
    return ehr_p(p, t) - d + dl
def Nlist(p, K):   # ECH capacities of E(1,p) * 2 = E(2, 2p), i.e. 2(m + pn), sorted
    v = sorted(2 * (m + p * n) for n in range(K) for m in range(2 * K) if m + p * n <= 2 * K)
    return v[:K]
cls = json.load(open('classes26.json'))
allok = True
for key, c in [(k, v) for k, v in cls.items() if v['q'] == 1]:
    p, b, bs = c['p'], c['b'], c['bs']
    K = 3000
    ck = ech_convex(b, bs, K, slack=12)
    cmax = int(ck[-1]); TD = cmax - 1          # cap(t) exact for t < c_{K-1}
    cap = np.searchsorted(ck, np.arange(TD + 1), side='right')
    att = set(int(x) for x in ck)
    x0 = next(x for x in range(6 * p - 1, TD) if all((x + i) in att for i in range(8 * p)))
    assert x0 + 8 * p <= TD
    L = all(cap[t] <= H(p, t) for t in range(0, x0 + 4 * p + 1))
    S = lambda t: (t * t + (2 * p + 2) * t) / (8 * p)
    per = all(abs((cap[t] - S(t)) - (cap[t + 4 * p] - S(t + 4 * p))) < 1e-9 for t in range(x0, TD - 4 * p))
    R = int(ck[3 * p + 1]) <= 4 * p
    E = Nlist(p, 400)
    Lt = [m for m in range(1, 8) if ck[max(i for i, v in enumerate(E) if v == 2 * m)] <= 2 * m]
    ok = L and per and R and len(Lt) > 0
    allok &= ok
    print('%-30s p=%2d x0=%3d TD=%4d (L):%s periodic-on-[x0,TD]:%s (R):%s (Lt) m=%s' % (key, p, x0, TD, L, per, R, Lt[:3]), flush=True)
print('ALL OK', allok, sum(v['q'] == 1 for v in cls.values()))
