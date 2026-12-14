"""Numerical validation of Theorem G (eventual vol-periodicity of cap_X - S with explicit onset) on many
convex toric domains, monotone or not, including random lattice polygons.

For each domain (primitive integral weights (b; b_i)):
  * a priori onsets (no lattice search): gap0, L0ap, t1ap;
  * cap(t), 0 <= t <= Tmax = t1ap + 3 vol, from the identity (Prop 1);
  * phi(r) = F_unc(r) - S(r) by exhaustive lattice search (ball enumeration; the radius uses the lower bound
    phi >= F(L) - S(L) from orthant maxima F at levels L in the last period);
  * checks: C - gap0 <= phi <= C;  F(L) = F_unc(L) for L >= L0ap (Prop 3);  cap(t) - S(t) = phi(t mod vol)
    for all t in [t1ap, Tmax] and t in [t1sharp, Tmax] (Prop 4);  report the actual onset.
Small cases are cross-checked against ech_convex ((2.7) directly).
"""
import os, sys, time, random
_H = os.path.dirname(os.path.abspath(__file__))
SS = os.path.abspath(os.path.join(_H, '..', '..'))
sys.path.insert(0, _H)
sys.path.insert(0, os.path.join(SS, 'experiments', 'conj123'))
sys.path.insert(0, SS)
from certify import watchdog
watchdog(2000)
from fractions import Fraction as Fr
from math import gcd
from functools import reduce
import numpy as np
from ech import ech_convex, cap_from_seq, convex_weights, per_vol
from genweights import general_weights, pv
from capformula import (cap_identity, invariants, S, C_const, apriori_gap, apriori_onsets, onset,
                        F_unc_ball, F_orthant_levels, pmin_table)


def convex_hull(pts):
    pts = sorted(set(pts))
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]   # CCW


def check(name, b, bs, TMAX_CAP=4500, cross=False):
    t0 = time.time()
    per, vol = invariants(b, bs)
    C = C_const(b, bs)
    g0, L0ap, t1ap = apriori_onsets(b, bs)
    if t1ap + 3 * vol > TMAX_CAP:
        print('%-22s (%d;%s) per %d vol %d: t1ap = %d too large for this run, skipped' % (name, b, bs, per, vol, t1ap))
        return None
    Tmax = t1ap + 3 * vol
    cap, arg, Amax = cap_identity(b, bs, Tmax)
    # orthant maxima on the last period of levels
    Fl = F_orthant_levels(b, bs, Tmax, Amax)
    phi = []
    for r in range(vol):
        L = Tmax - ((Tmax - r) % vol)          # largest L <= Tmax with L = r mod vol
        lb = Fr(Fl[L]) - S(L, b, bs)
        assert C - lb <= g0
        f, _ = F_unc_ball(r, b, bs, C - lb)
        ph = Fr(f) - S(r, b, bs)
        assert ph == lb, (name, r, ph, lb)   # Prop 3: F(L) = F_unc(L) at L >= L0ap
        phi.append(ph)
    m, Mx = min(phi), max(phi)
    assert C - g0 <= m and Mx <= C
    # Prop 3 at every level L in [max(L0ap,0), Tmax]: F(L) = S(L) + phi(L mod vol)
    bad3 = [L for L in range(max(L0ap, 0), Tmax + 1) if Fr(Fl[L]) - S(L, b, bs) != phi[L % vol]]
    L0 = onset(b, bs, m)
    L0p = max(L0, 1)
    capprev = int(cap[L0p - 1])
    t1 = L0p
    while not (S(t1, b, bs) + m >= S(t1 - 1, b, bs) + Mx and S(t1, b, bs) + m >= capprev):
        t1 += 1
    dev = [t for t in range(Tmax + 1) if Fr(int(cap[t])) - S(t, b, bs) != phi[t % vol]]
    actual = (max(dev) + 1) if dev else 0
    ok = (not bad3) and all(t < t1 for t in dev) and all(t < t1ap for t in dev)
    xc = ''
    if cross:
        Kc = int(cap[min(Tmax, 300)]) + 5
        cc = ech_convex(b, bs, Kc, slack=8)
        T = min(Tmax, int(cc[-1]) - 1)
        xc = ' | (2.7) agrees t<=%d: %s' % (T, np.array_equal(cap[:T + 1], cap_from_seq(cc, T)))
    print('%-22s (%d;%s) per %d vol %d: C-m=%s; onsets apriori L0=%d t1=%d, sharp L0=%d t1=%d, actual %d; %s [%.1fs]%s'
          % (name, b, bs, per, vol, C - m, L0ap, t1ap, L0, t1, actual, 'OK' if ok else 'FAIL', time.time() - t0, xc))
    return ok


results = []
mono = {
    'P(1,1)': [(0, 1), (1, 1), (1, 0)], 'E(1,2)': [(0, 1), (2, 0)], 'E(3,4)': [(0, 3), (4, 0)],
    'P(1,2)': [(0, 2), (1, 2), (1, 0)], '(3;1)': [(0, 2), (1, 2), (3, 0)], 'pent': [(0, 2), (1, 2), (2, 1), (2, 0)],
    'q1': [(0, 3), (1, 3), (4, 0)], 'q2': [(0, 2), (2, 1), (4, 0)], 'hex': [(0, 3), (2, 3), (4, 2), (5, 0)],
    '5H_{1/5}': [(0, 1), (5, 1), (6, 0)],
}
for name, V in mono.items():
    b, bs = convex_weights(V)
    g = reduce(gcd, bs, b)
    b, bs = b // g, [w // g for w in bs]
    results.append(check('mono ' + name, b, bs, cross=True))
nonmono = {
    'refl (4,4)': [(0, 0), (1, 0), (2, 2), (0, 1)],
    '(6,8)': [(0, 0), (2, 0), (4, 2), (0, 1)],
    '(8,16)': [(0, 0), (5, 0), (1, 3), (0, 1)],
    '(12,36)': [(0, 0), (5, 0), (5, 3), (2, 5), (0, 1)],
    'tilted1': [(0, 0), (3, 0), (5, 3), (1, 2), (0, 1)],
}
for name, P in nonmono.items():
    b, bs = general_weights(P)
    results.append(check('nonmono ' + name, b, bs, cross=True))
# all residual weight classes with per <= 20 (classes20.json; monotone realisations), plus (6,8).
# For q = 1 also: (L) cap <= H_p on [0, t1ap + vol)  =>  (L) for all t by Theorem G + Lemma B
# (an independent replacement for Corollary P' / Wormleighton).
import json
from capformula import H
CL = json.load(open(os.path.join(SS, 'experiments', 'residual', 'classes20.json')))
CL['(6,8) nonmono'] = {'b': 4, 'bs': [2, 1, 1, 1, 1], 'p': 2, 'q': 1}
nq1 = 0
for key, d in CL.items():
    b, bs = d['b'], d['bs']
    ok = check('res ' + key, b, bs, TMAX_CAP=6000)
    results.append(ok)
    if d['q'] == 1 and ok is not None:
        p = d['p']
        per, vol = invariants(b, bs)
        g0, L0ap, t1ap = apriori_onsets(b, bs)
        cap, _, _ = cap_identity(b, bs, t1ap + vol)
        assert all(H(p, t + vol) - H(p, t) == S(t + vol, b, bs) - S(t, b, bs) for t in range(2 * vol))
        viol = [t for t in range(t1ap + vol) if cap[t] > H(p, t)]
        nq1 += 1
        print('      q=1, p=%d: (L) on [0, t1ap+vol) = [0, %d): %s' % (p, t1ap + vol, 'holds' if not viol else 'FAILS at %s' % viol[:5]))
print('q=1 classes certified for (L) via Theorem G:', nq1)

random.seed(20261214)
seen = set()
tries = 0
while len(seen) < 40 and tries < 4000:
    tries += 1
    a, c = random.randint(1, 5), random.randint(1, 5)
    pts = [(0, 0), (a, 0), (0, c)] + [(random.randint(0, 5), random.randint(0, 5)) for _ in range(random.randint(1, 4))]
    H = convex_hull(pts)
    if len(H) < 3:
        continue
    # need the origin to be a smooth corner with both axis edges: hull vertex (0,0), neighbours on the axes
    i = H.index((0, 0)) if (0, 0) in H else None
    if i is None:
        continue
    H = H[i:] + H[:i]
    if H[1][1] != 0 or H[-1][0] != 0:
        continue
    try:
        b, bs = general_weights(H)
    except Exception:
        continue
    per, vol = invariants(b, bs)
    if (per, vol) != pv(H) or vol <= 0:
        continue
    g = reduce(gcd, bs, b)
    if g != 1:
        continue
    key = (b, tuple(bs))
    if key in seen:
        continue
    monotone = all(H[j + 1][0] <= H[j][0] and H[j + 1][1] >= H[j][1] for j in range(1, len(H) - 1))
    seen.add(key)
    results.append(check('rand %s%s' % ('M ' if monotone else 'NM ', H), b, bs, cross=(len(seen) % 4 == 0)))
done = [r for r in results if r is not None]
print('\nSUMMARY: %d domains checked, %d OK, %d FAIL, %d skipped' %
      (len(done), sum(done), len(done) - sum(done), len(results) - len(done)))
