"""Finite certificate for Theorem Q (general pivot) on one residual class.

Inputs: monotone lattice domain V (upper boundary), a0 = p/q, right-side line (mp + np_ z)/c,
c = 2(q mp + p np_), and the ECH index k with N_k(z) = mp + np_ z just right of a0.

Checks (all exact integer arithmetic):
  cap_X(t), t <= TD, from lp.dp (exhaustive convex-lattice-path DP; exact), cross-checked with (2.7);
  onset x0: smallest x0 >= 2 vol - per + 1 (doubled reading of Wormleighton Thm 5.11 (i)) such that the
            2 vol values x0 .. x0 + 2vol - 1 are all attained (doubled window), TD >= x0 + 2vol - 1;
  (L)  cap_X(t) <= H(t) for 0 <= t <= TD   (H = ehr0 - L0, see pivq.py);
  (R)  c_k(X) <= c, i.e. cap_X(c) >= k + 1;
  (Lt) Proposition 5(a): some m with c_j(X) <= 2qm at the last index j of value m in N(a0);
  (B)  Lemma B_q, brute: (H - S)(t + vol) - (H - S)(t) in {0, 1} for t <= TD.
"""
import os, sys, time
from fractions import Fraction as Fr
import numpy as np
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(R, 'experiments', 'residual'))
sys.path.insert(0, os.path.join(R, 'experiments', 'conj123'))
sys.path.insert(0, R)
from lp import dp
from ech import ech_convex, cap_from_seq, per_vol
from pivq import H, S, ehr0


def last_index_val(p, q, num, den):
    """last index j with N_j(a0) = num/den, i.e. j + 1 = #{(m,n): m + n p/q <= num/den}"""
    v = Fr(num, den); a0 = Fr(p, q)
    return sum(int(v - n * a0) + 1 for n in range(int(v / a0) + 1)) - 1


def certify(V, b, bs, p, q, mp, np_, k, Kseq=None, TD=None):
    t0 = time.time()
    per, vol = per_vol(V)
    assert (per, vol) == (2 * (p + q), 4 * p * q)
    c = 2 * (q * mp + p * np_)
    delta = np_ * p - mp * q
    x0min = 2 * vol - per + 1
    TD = TD or x0min + 4 * vol + 40
    cap = np.asarray(dp(V, TD), dtype=np.int64)
    att = set(t for t in range(1, TD + 1) if cap[t] > cap[t - 1])
    x0 = next((x for x in range(x0min, TD) if all((x + i) in att for i in range(2 * vol))), None)
    assert x0 is not None and x0 + 2 * vol - 1 <= TD, (x0, TD)
    Hs = [H(p, q, mp, np_, t) for t in range(TD + 1)]
    viol = [t for t in range(TD + 1) if cap[t] > Hs[t]]
    slack = [Hs[t] - int(cap[t]) for t in range(TD + 1)]
    # cross-check with (2.7)
    Kc = min(int(cap[-1]) + 50, 3000)                      # K <= 3000 rule
    cs = ech_convex(b, list(bs), Kc, slack=12)
    TDc = min(TD, int(cs[-1]) - 1)
    agree = bool(np.array_equal(cap[:TDc + 1], cap_from_seq(cs, TDc)))
    Rok = c <= TD and int(cap[c]) >= k + 1
    Lt = []
    for m in range(1, 4 * p):
        j = last_index_val(p, q, m, 1)
        if 2 * q * m <= TD and int(cap[2 * q * m]) >= j + 1:
            Lt.append(m)
            if len(Lt) >= 3:
                break
    Bok = all((Hs[t + vol] - S(p, q, t + vol)) - (Hs[t] - S(p, q, t)) in (0, 1) for t in range(TD + 1 - vol))
    # (6.3) on [0, TD] is implied by (L) since H <= ehr0; record min ehr0 - cap too
    return dict(per=per, vol=vol, c=c, delta=delta, TD=TD, x0=x0, L=not viol, viol=viol[:10],
                minslack=min(slack), argmin=[t for t in range(TD + 1) if slack[t] == min(slack)][:8],
                agree=agree, R=Rok, Lt=Lt, B=Bok, secs=round(time.time() - t0, 1))


if __name__ == '__main__':
    sys.path.insert(0, os.path.join(R, '..', 'scripts'))
    from certify import watchdog
    watchdog(2000)
    V = [(0, 4), (1, 4), (9, 2), (9, 0)]
    r = certify(V, 11, [7, 2, 2, 2, 2], 7, 2, 3, 1, 10)
    print('(11;7,2,2,2,2) V=%s' % V)
    for kk, vv in r.items():
        print('  %s: %s' % (kk, vv))
