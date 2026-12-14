"""Cross-check of Proposition 1 (counting-function form of CGHMP (2.7)):
   cap_X(t) = max_{A>=0} [ Tri(floor((t+A)/b)) - Pmin[A] ]
against (i) the referee's ech_convex (direct (2.7) with truncated window), and (ii) the lattice-path DP
(CGHMP Thm 2.15) for monotone domains, on (6,8) and on a batch of other domains (monotone and not)."""
import os, sys, time
_H = os.path.dirname(os.path.abspath(__file__))
SS = os.path.abspath(os.path.join(_H, '..', '..'))
sys.path.insert(0, _H)
sys.path.insert(0, os.path.join(SS, 'experiments', 'conj123'))
sys.path.insert(0, SS)
from certify import watchdog
watchdog(2000)
import numpy as np
from ech import ech_convex, cap_from_seq, cap_lattice_paths, convex_weights, per_vol
from genweights import general_weights, pv
from capformula import cap_identity, invariants

t0 = time.time()
# (6,8), larger K than nonmono68.py
b, bs = 4, [2, 1, 1, 1, 1]
K, slack = 4000, 12
c = ech_convex(b, bs, K, slack=slack)
Tm = int(c[-1]) - 1
capA = cap_from_seq(c, Tm)
capI, arg, Amax = cap_identity(b, bs, Tm)
print('(6,8): ech_convex K=%d -> t <= %d; identity agrees: %s  (max A used %d of %d)  [%.1fs]'
      % (K, Tm, np.array_equal(capA, capI), arg.max(), Amax, time.time() - t0))
# note: ech_convex truncates the inf at l < K*slack, so it gives upper bounds on c_k, i.e. lower
# bounds on cap; nonmono68.py certifies the window. Agreement here is equality.

# other domains: monotone (upper boundary vertex lists) -> also lattice-path DP
mono = {
    'B(1)': [(0, 1), (1, 0)], 'P(1,1)': [(0, 1), (1, 1), (1, 0)], 'E(1,2)': [(0, 1), (2, 0)],
    'E(3,4)': [(0, 3), (4, 0)], 'P(1,2)': [(0, 2), (1, 2), (1, 0)], '(3;1)': [(0, 2), (1, 2), (3, 0)],
    'pent': [(0, 2), (1, 2), (2, 1), (2, 0)], 'q1': [(0, 3), (1, 3), (4, 0)], 'q2': [(0, 2), (2, 1), (4, 0)],
    '5H': [(0, 1), (1, 1), (6, 0)][::1],
    'hex': [(0, 3), (2, 3), (4, 2), (5, 0)], 'big': [(0, 4), (1, 4), (3, 3), (5, 1), (6, 0)],
}
for name, V in mono.items():
    try:
        b, bs = convex_weights(V)
    except Exception as ex:
        print(name, 'skip', ex); continue
    per, vol = invariants(b, bs)
    assert (per, vol) == per_vol(V), (name, (per, vol), per_vol(V))
    Tm = 30
    capI, _, _ = cap_identity(b, bs, 120)
    capB = cap_lattice_paths(V, Tm)
    Kc = int(capI[120]) + 5
    cc = ech_convex(b, bs, Kc, slack=6)
    capA = cap_from_seq(cc, min(120, int(cc[-1]) - 1))
    print('%-7s (%d;%s) per %d vol %d: identity==LP-DP (t<=%d): %s, identity==ech_convex (t<=%d): %s'
          % (name, b, bs, per, vol, Tm, np.array_equal(capI[:Tm + 1], capB), len(capA) - 1,
             np.array_equal(capI[:len(capA)], capA)))

# non-monotone general-position polygons (weights from genweights.general_weights)
nonmono = {
    'refl quad (4,4)': [(0, 0), (1, 0), (2, 2), (0, 1)],
    '(6,8)': [(0, 0), (2, 0), (4, 2), (0, 1)],
    '(8,16)': [(0, 0), (5, 0), (1, 3), (0, 1)],
    '(12,36)': [(0, 0), (5, 0), (5, 3), (2, 5), (0, 1)],
    'tilted1': [(0, 0), (3, 0), (5, 3), (1, 2), (0, 1)],
    'tilted2': [(0, 0), (2, 0), (6, 3), (3, 4), (0, 2)],
}
for name, P in nonmono.items():
    b, bs = general_weights(P)
    per, vol = invariants(b, bs)
    assert (per, vol) == pv(P), (name, per, vol, pv(P))
    capI, _, _ = cap_identity(b, bs, 300)
    Kc = int(capI[300]) + 5
    cc = ech_convex(b, bs, Kc, slack=8)
    T = min(300, int(cc[-1]) - 1)
    capA = cap_from_seq(cc, T)
    print('%-16s (%d;%s) per %d vol %d: identity==ech_convex for t<=%d: %s'
          % (name, b, bs, per, vol, T, np.array_equal(capI[:T + 1], capA)))
print('done [%.1fs]' % (time.time() - t0))
