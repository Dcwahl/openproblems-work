"""Finite computation for Theorem 68: (L) cap_X(t) <= H_2(t) for ALL t >= 0, X = (6,8), weights (4;2,1,1,1,1).

 [0] A priori onsets (Theorem G, no lattice search): L0, t1.
 [1] cap(t), 0 <= t <= 400, from the identity (Prop 1) and from ech_convex (2.7) (certified window); compared.
 [2] (L) directly for 0 <= t < t1 + vol.  With Theorem G and Lemma B this proves (L) for all t.
 [3] Sharp version: phi(r) = F_unc(r) - S(r) by exhaustive lattice search (r = 0..7); sharp onsets;
     cap(t) - S(t) = phi(t mod 8) checked for all t <= 400; per-residue margins H_2 - S - phi.
 [4] (R) c_7 <= 8 and (Lt) c_1 <= 2.
"""
import os, sys, time, math
_H = os.path.dirname(os.path.abspath(__file__))
SS = os.path.abspath(os.path.join(_H, '..', '..'))
sys.path.insert(0, _H)
sys.path.insert(0, os.path.join(SS, 'experiments', 'conj123'))
sys.path.insert(0, SS)
from certify import watchdog
watchdog(2000)
from fractions import Fraction as Fr
import numpy as np
from ech import ech_convex, cap_from_seq
from capformula import (cap_identity, invariants, S, C_const, apriori_gap, apriori_onsets, phi_period,
                        onset, F_unc, H, ehr_p, ehr_p_direct)

T0 = time.time()
b, bs, p = 4, [2, 1, 1, 1, 1], 2
per, vol = invariants(b, bs)
C = C_const(b, bs)
print('weights (%d;%s): per %d, vol %d, S(t) = (t^2+%dt)/%d, C = per^2/(8vol)+(n-1)/8 = %s'
      % (b, bs, per, vol, per, 2 * vol, C))

# [0]
g0, L0a, t1a = apriori_onsets(b, bs)
print('\n[0] a priori: gap0 = (1/8)sum(b^2-b_i^2) = %s, R^2 = 2b^2 gap0/vol = %s; L0 = %d; t1 = %d'
      % (g0, Fr(2 * b * b, vol) * g0, L0a, t1a))

# [1]
TC = 400
capI, arg, Amax = cap_identity(b, bs, TC)
K, slack = 4000, 12
c = ech_convex(b, bs, K, slack=slack)
Mw = K * slack
w2 = sum(x * x for x in bs)
lbM = math.sqrt(2 * Mw) * (b - math.sqrt(w2)) - 1.5 * b
assert lbM > c[-1]          # certified window, as in nonmono68.py
Tm = int(c[-1]) - 1
capA = cap_from_seq(c, Tm)
print('\n[1] cap(t): identity for t <= %d; ech_convex (K=%d, certified window) for t <= %d; agree: %s'
      % (TC, K, Tm, np.array_equal(capI[:Tm + 1], capA)))

# [2]
assert all(ehr_p(p, t) == ehr_p_direct(p, t) for t in range(300))
assert all(H(p, t + vol) - H(p, t) == S(t + vol, b, bs) - S(t, b, bs) for t in range(1000))  # Lemma B
viol = [t for t in range(TC + 1) if capI[t] > H(p, t)]
print('\n[2] (L) cap(t) <= H_2(t) for 0 <= t <= %d (needed: t < t1 + vol = %d): violations %s'
      % (TC, t1a + vol, viol))
print('    min_{t<=%d} (H_2 - cap) = %d, attained at t in %s'
      % (TC, min(H(p, t) - int(capI[t]) for t in range(TC + 1)),
         [t for t in range(60) if H(p, t) == capI[t]]))
gam = [Fr(int(capI[t])) - S(t, b, bs) for t in range(t1a, t1a + vol)]
print('    cap - S on [t1, t1+8): %s' % [str(x) for x in gam])

# [3] sharp
t0 = time.time()
ph = phi_period(b, bs, g0)
phis = [x[0] for x in ph]
for r, (f, am) in enumerate(ph):
    print('    r=%d  phi(r) = %-6s  C - phi = %-5s  #maximisers %2d, e.g. (D;e) = %s'
          % (r, f, C - f, len(am), am[0]))
m, Mx = min(phis), max(phis)
assert all(C - f <= g0 for f in phis)
ph2 = phi_period(b, bs, C - m)
assert [x[0] for x in ph2] == phis
for r in range(vol):
    for k in (-3, 2, 7):
        L = r + vol * k
        f, _ = F_unc(L, b, bs, g0)
        assert f - S(L, b, bs) == phis[r], (r, k)
print('[3] phi over one period [%.1fs]; m = %s, Mx = %s; re-run with gap C-m identical; '
      'F_unc(r+8k)-S = phi(r) for k=-3,2,7' % (time.time() - t0, m, Mx))
L0 = onset(b, bs, m)
capL0m1 = int(capI[L0 - 1]) if L0 >= 1 else 1
t1 = max(L0, 0)
while not (S(t1, b, bs) + m >= S(t1 - 1, b, bs) + Mx and S(t1, b, bs) + m >= capL0m1):
    t1 += 1
print('    sharp onsets: L0 = %d, t1 = %d' % (L0, t1))
dev = [t for t in range(TC + 1) if Fr(int(capI[t])) - S(t, b, bs) != phis[t % vol]]
print('    t <= %d with cap(t) - S(t) != phi(t mod 8): %s' % (TC, dev))
assert all(t < t1 for t in dev) and all(t < t1a for t in dev)
assert gam == [phis[t % vol] for t in range(t1a, t1a + vol)]
for r in range(vol):
    hs = Fr(H(p, r)) - S(r, b, bs)
    print('    r=%d: H_2(r) - S(r) = %-6s phi(r) = %-6s margin %s' % (r, hs, phis[r], hs - phis[r]))

# [4]
print('\n[4] (R) c_7 = %d <= 8: %s;  (Lt, m=1) c_1 = %d <= 2: %s' % (c[7], c[7] <= 8, c[1], c[1] <= 2))
ck = lambda k: next(t for t in range(TC) if capI[t] >= k + 1)
print('    from the identity: c_1 = %d, c_7 = %d' % (ck(1), ck(7)))
print('\nCONCLUSION: (L) holds for all t >= 0.   [total %.1fs]' % (time.time() - T0))
