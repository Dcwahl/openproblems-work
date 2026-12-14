"""Referee: Corollary Q' via Theorem G (onset68/capformula.py) instead of Wormleighton, for the 5 Theorem Q classes.
Mirrors onset68/certify_q1_G.py, with the referee's own H (lemma2_bf.H) for q >= 2.  Also compares the exact
capacities from the identity (Prop 1) with the referee's DP (caps.cap_dp) on [0, t1 + vol)."""
import os, sys, time, json
O68 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, O68)
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')))
from certify import watchdog; watchdog(2000)
from fractions import Fraction as Fr
import numpy as np
from capformula import cap_identity, invariants, S, C_const, apriori_gap, onset, F_unc_grouped, F_orthant_levels
from lemma2_bf import H
from caps import cap_dp
from certQ_indep import CASES
Cl = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'classes26.json')))
for key, p, q, mp, np_ in CASES:
    t0 = time.time()
    d = Cl[key]; b, bs = d['b'], d['bs']
    per, vol = invariants(b, bs)
    assert (per, vol) == (2 * (p + q), 4 * p * q)
    C = C_const(b, bs); g0 = apriori_gap(b, bs)
    Lm = 12 * vol
    Amax = int(2 * (Lm + 4 * b) * (sum(w * w for w in bs) / vol + 1)) + 50 * b
    Fl = F_orthant_levels(b, bs, Lm + vol, Amax)
    phi = []
    for r in range(vol):
        lb = Fr(Fl[Lm + r]) - S(Lm + r, b, bs)
        assert lb <= C and C - lb <= g0
        f = F_unc_grouped(r, b, bs, C - lb)
        phi.append(Fr(f) - S(r, b, bs))
        assert phi[-1] >= lb
    m, Mx = min(phi), max(phi)
    L0 = onset(b, bs, m); L0p = max(L0, 1)
    capL, _, _ = cap_identity(b, bs, L0p + 2 * vol)
    prev = int(capL[L0p - 1]); t1 = L0p
    while not (S(t1, b, bs) + m >= S(t1 - 1, b, bs) + Mx and S(t1, b, bs) + m >= prev):
        t1 += 1
    TL = t1 + vol
    cap, _, _ = cap_identity(b, bs, TL)
    per_ok = all(Fr(int(cap[t])) - S(t, b, bs) == phi[t % vol] for t in range(t1, TL + 1))
    mine = cap_dp([tuple(v) for v in d['Vs'][0]], TL)
    same = np.array_equal(np.asarray(cap), np.asarray(mine))
    viol = [t for t in range(TL + 1) if cap[t] > H(p, q, mp, np_, t)]
    print('%-20s vol=%d  C-m=%s  L0=%d  t1(ThmG)=%d  cap-S = phi on [t1,t1+vol]: %s  identity==own DP on [0,%d]: %s  (L) on [0,%d]: %s  [%.1fs]'
          % (key, vol, C - m, L0, t1, per_ok, TL, same, TL, 'holds' if not viol else viol[:4], time.time() - t0), flush=True)
