"""Finite certificate for Theorem P on every monotone q = 1 residual class with per <= 20.

For each class (representative monotone lattice domain V):
  * exact cap_X(t), t <= TD, from the convex-lattice-path DP (Theorem 91 = CG1 Cor. A.5), which is
    exhaustive over all convex lattice paths of Omega-length <= TD, hence exact;
  * cross-check against sequence subtraction (2.7) (ech_convex) on the same range;
  * Wormleighton onset: smallest x0 >= 6p - 1 such that the 8p values x0, ..., x0+8p-1 are all attained
    (conservative version of Thm 5.11 (i),(ii), valid under either reading of vol(Omega));
  * (L)  cap_X(t) <= H_p(t) for all t <= TD   (TD >= x0 + 4p - 1 is asserted);
  * (R)  c_{3p+1}(X) <= 4p, i.e. cap_X(4p) >= 3p + 2;
  * (Lt) some m >= 1 with c_k(X) <= 2m at the last index k of value m in N(p) (Proposition 5(a));
  * numerical corroboration beyond TD: cap_X - S periodic mod 4p and (L), from ech_convex with K = 3000.
usage: certify_ext.py classes26.json classes20.json  (only q = 1 classes not in the second file)"""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _H)
import sys, json, time
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.join(_H, '..', 'conj123'))
sys.path.insert(0, os.path.join(_H, '..', '..'))
sys.path.insert(0, _H)
from certify import watchdog
watchdog(2000)
from ech import ech_convex, cap_from_seq, per_vol
from lp import dp


def ehr_p(p, t):
    M, rho = divmod(t, 2 * p)
    return p * M * (M + 1) // 2 + (M + 1) * (rho // 2 + 1)


def H(p, t):
    d = -(-t // (4 * p)) if t % 2 == 0 else 0
    dl = 1 if (t % 2 == 0 and 0 < t % (4 * p) < 2 * p) else 0
    return ehr_p(p, t) - d + dl


def last_index_N(p, m):
    """last index k with N_k(p) = m (N(p) = sorted m' + n' p): k + 1 = #{m' + n'p <= m}"""
    return sum(m - p * n + 1 for n in range(m // p + 1)) - 1


C = json.load(open(sys.argv[1]))
OLD = json.load(open(sys.argv[2]))
rows = []
for key, d in sorted(C.items(), key=lambda t: (t[1]['p'], t[0])):
    if d['q'] != 1 or key in OLD:
        continue
    p = d['p']
    V = [tuple(v) for v in d['Vs'][0]]
    assert per_vol(V) == (2 * p + 2, 4 * p)
    t0 = time.time()
    TD = 24 * p + 40
    cap = np.asarray(dp(V, TD), dtype=np.int64)          # exact cap_X(t), t = 0..TD
    bad63 = [t for t in range(TD + 1) if cap[t] > ehr_p(p, t)]
    if bad63:
        print('%-30s p=%d  (6.3) FAILS (first at t=%d): no staircase' % (key, p, bad63[0]), flush=True)
        continue
    # cross-check with (2.7)
    K = int(cap[-1]) + 50
    c = ech_convex(d['b'], list(d['bs']), K, slack=12)
    capS = cap_from_seq(c, TD)
    agree = bool(np.array_equal(cap, capS))
    # onset
    att = [t for t in range(1, TD + 1) if cap[t] > cap[t - 1]]
    attained = set(att)
    x0 = next(x for x in range(6 * p - 1, TD) if all((x + i) in attained for i in range(8 * p)))
    assert x0 + 8 * p - 1 <= TD and x0 + 4 * p - 1 <= TD
    # (L)
    viol = [t for t in range(TD + 1) if cap[t] > H(p, t)]
    slackL = [H(p, t) - int(cap[t]) for t in range(TD + 1)]
    # (R)
    R = int(cap[4 * p]) >= 3 * p + 2
    # (Lt)
    Lt = [m for m in range(1, 3 * p) if int(cap[2 * m]) >= last_index_N(p, m) + 1]
    # corroboration with K = 3000
    c3 = ech_convex(d['b'], list(d['bs']), 3000, slack=12)
    Tm = int(c3[-1]) - 1
    cap3 = cap_from_seq(c3, Tm)
    S = [Fr(t * t + (2 * p + 2) * t, 8 * p) for t in range(Tm + 1)]
    per_ok = all(cap3[t] - S[t] == cap3[t + 4 * p] - S[t + 4 * p] for t in range(x0, Tm + 1 - 4 * p))
    viol3 = [t for t in range(Tm + 1) if cap3[t] > H(p, t)]
    res = dict(key=key, p=p, TD=TD, agree=agree, x0=x0, L=not viol, minslack=min(slackL), R=R, Lt=Lt[:6],
               Tm=Tm, per=per_ok, L3=not viol3)
    rows.append(res)
    print('%-26s p=%d  DP==(2.7) t<=%d: %s | onset x0=%d | (L) t<=%d: %s (min H-cap = %d) | (R): %s | (Lt) m in %s'
          ' | K=3000: cap-S periodic mod 4p on [x0,%d]: %s, (L) t<=%d: %s  [%.1fs]'
          % (key, p, TD, agree, x0, TD, not viol, min(slackL), R, Lt[:6], Tm, per_ok, Tm, not viol3, time.time() - t0),
          flush=True)
    if viol:
        print('   (L) violations at t =', viol[:20])
print('ALL PASS:', all(r['agree'] and r['L'] and r['R'] and r['Lt'] and r['per'] and r['L3'] for r in rows), len(rows), 'classes')
