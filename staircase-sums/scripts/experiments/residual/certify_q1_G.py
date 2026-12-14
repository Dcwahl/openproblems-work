"""Re-certify (L) cap_X <= H_p for ALL t >= 0 for every q = 1 residual class (classes20.json, classes26.json)
and the non-monotone (6,8), using Theorem G (sharp onset) instead of Wormleighton's Thm 5.11.

Per class (primitive integral weights (b; b_i), p = a0):
 1. phi_lb(r) := F(L) - S(L) for one level L = r mod vol, L ~ 12 vol (F = orthant maximum, knapsack): phi_lb <= phi.
 2. phi(r) exactly: exhaustive search (equal weights grouped, F_unc_grouped) of the region containing the ball
    |e - e*|^2 <= 2b^2 (C - phi_lb(r))/vol on level r (Lemma 2).
 3. m = min phi, Mx = max phi, L0 = onset(m) (Prop 4), t1 (Thm G (b)) using cap(max(L0,1) - 1).
 4. cap(t) for 0 <= t < t1 + vol from the identity (Prop 1); (L) there.  Then (L) for all t by Thm G + Lemma B.
 5. also (R) c_{3p+1} <= 4p and (Lt) for some m' <= 5 (Prop 5(a)), as in certify_q1.py.
"""
import os, sys, time, json
_H = os.path.dirname(os.path.abspath(__file__))
SS = os.path.abspath(os.path.join(_H, '..', '..'))
sys.path.insert(0, _H)
sys.path.insert(0, SS)
from certify import watchdog
watchdog(2000)
from fractions import Fraction as Fr
import numpy as np
from capformula import (cap_identity, invariants, S, C_const, apriori_gap, onset, F_unc_grouped,
                        F_orthant_levels, H)


def last_index_N(p, m):
    return sum(m - p * n + 1 for n in range(m // p + 1)) - 1


def certify(key, b, bs, p):
    t0 = time.time()
    per, vol = invariants(b, bs)
    assert per == 2 * p + 2 and vol == 4 * p
    C = C_const(b, bs)
    g0 = apriori_gap(b, bs)
    Lm = 12 * vol
    Amax = int(2 * (Lm + 4 * b) * (sum(w * w for w in bs) / vol + 1)) + 50 * b
    Fl = F_orthant_levels(b, bs, Lm + vol, Amax)
    phi = []
    for r in range(vol):
        L = Lm + r
        lb = Fr(Fl[L]) - S(L, b, bs)
        assert lb <= C and C - lb <= g0
        f = F_unc_grouped(r, b, bs, C - lb)
        phi.append(Fr(f) - S(r, b, bs))
        assert phi[-1] >= lb
    m, Mx = min(phi), max(phi)
    L0 = onset(b, bs, m)
    L0p = max(L0, 1)
    capL, _, _ = cap_identity(b, bs, L0p + 2 * vol)
    prev = int(capL[L0p - 1])
    t1 = L0p
    while not (S(t1, b, bs) + m >= S(t1 - 1, b, bs) + Mx and S(t1, b, bs) + m >= prev):
        t1 += 1
    TL = t1 + vol
    cap, _, _ = cap_identity(b, bs, max(TL, 8 * p + 8))
    assert all(H(p, t + vol) - H(p, t) == S(t + vol, b, bs) - S(t, b, bs) for t in range(3 * vol))  # Lemma B
    # sanity: cap - S = phi on [t1, TL)
    assert all(Fr(int(cap[t])) - S(t, b, bs) == phi[t % vol] for t in range(t1, TL))
    viol = [t for t in range(TL) if cap[t] > H(p, t)]
    # c_k from cap: c_k = min{t : cap(t) >= k+1}
    ck = lambda k: next(t for t in range(len(cap)) if cap[t] >= k + 1)
    R = ck(3 * p + 1) <= 4 * p
    Lt = [mm for mm in range(1, 6) if 2 * mm < len(cap) and int(cap[2 * mm]) >= last_index_N(p, mm) + 1]
    tight = sum(1 for t in range(TL) if cap[t] == H(p, t))
    ok = (not viol) and R and bool(Lt)
    print('%-34s p=%d per=%d vol=%d  C-m=%-6s L0=%-4d t1=%-4d (L) on [0,%d): %s  cap=H_p at %d/%d t;'
          ' (R) c_%d=%d: %s; (Lt) m=%s  -> %s [%.1fs]'
          % (key, p, per, vol, C - m, L0, t1, TL, 'holds' if not viol else 'FAIL %s' % viol[:4], tight, TL,
             3 * p + 1, ck(3 * p + 1), R, Lt, 'CERTIFIED' if ok else 'NOT certified', time.time() - t0))
    return ok


out = []
seen = set()
for fn in ('classes20.json', 'classes26.json'):        # classes26.json contains classes20.json
    CL = json.load(open(os.path.join(SS, 'experiments', 'residual', fn)))
    for key, d in CL.items():
        if d['q'] != 1 or key in seen:
            continue
        seen.add(key)
        out.append(certify(key, d['b'], d['bs'], d['p']))
out.append(certify('(6,8) non-monotone (4;2,1,1,1,1)', 4, [2, 1, 1, 1, 1], 2))
print('\n%d q=1 classes (incl. (6,8)): %d certified for (L),(R),(Lt) for all t via Theorem G' % (len(out), sum(out)))
