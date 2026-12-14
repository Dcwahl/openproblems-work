"""Referee: Theorem G route for the family (p+4; p, 2^4), p odd 7..23, line ((p-1)/2 + z)/(4p-2):
t1(Thm G), cap - S = phi on [t1, t1+vol], (L) on [0, t1+vol] with exact cap from the identity (Prop 1)."""
import os, sys, time
O68 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, O68)
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')))
from certify import watchdog; watchdog(2000)
from fractions import Fraction as Fr
from capformula import cap_identity, invariants, S, C_const, apriori_gap, onset, F_unc_grouped, F_orthant_levels
from lemma2_bf import H
for p in range(7, 25, 2):
    t0 = time.time(); q, mp, np_ = 2, (p - 1) // 2, 1
    b, bs = p + 4, [p, 2, 2, 2, 2]
    per, vol = invariants(b, bs); assert (per, vol) == (2 * (p + q), 4 * p * q)
    C = C_const(b, bs); g0 = apriori_gap(b, bs); Lm = 12 * vol
    Amax = int(2 * (Lm + 4 * b) * (sum(w * w for w in bs) / vol + 1)) + 50 * b
    Fl = F_orthant_levels(b, bs, Lm + vol, Amax)
    phi = []
    for r in range(vol):
        lb = Fr(Fl[Lm + r]) - S(Lm + r, b, bs); assert lb <= C and C - lb <= g0
        phi.append(Fr(F_unc_grouped(r, b, bs, C - lb)) - S(r, b, bs)); assert phi[-1] >= lb
    m, Mx = min(phi), max(phi)
    L0p = max(onset(b, bs, m), 1)
    capL, _, _ = cap_identity(b, bs, L0p + 2 * vol)
    prev = int(capL[L0p - 1]); t1 = L0p
    while not (S(t1, b, bs) + m >= S(t1 - 1, b, bs) + Mx and S(t1, b, bs) + m >= prev):
        t1 += 1
    TL = t1 + vol
    cap, _, _ = cap_identity(b, bs, TL)
    per_ok = all(Fr(int(cap[t])) - S(t, b, bs) == phi[t % vol] for t in range(t1, TL + 1))
    viol = [t for t in range(TL + 1) if cap[t] > H(p, q, mp, np_, t)]
    c = 2 * (q * mp + p * np_); k = (3 * p - 1) // 2
    R = int(cap[c]) >= k + 1; Lt = int(cap[2 * q]) >= 2
    print('(%d;%d,2,2,2,2) vol=%d t1(ThmG)=%d periodic=%s (L) on [0,%d]: %s (R) c_%d<=%d: %s (Lt m=1): %s [%.1fs]'
          % (b, p, vol, t1, per_ok, TL, 'holds' if not viol else viol[:4], k, c, R, Lt, time.time() - t0), flush=True)
