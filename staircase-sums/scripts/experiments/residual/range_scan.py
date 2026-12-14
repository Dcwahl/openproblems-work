"""Exact range on which c_X(z) <= (m' + n'z)/c, within (a0, a0 + eps1], for the Theorem Q classes.
For t >= t1 = c p (q-1)/delta, Lemma A_q(i) + (L) give ehr_z(t) >= H(t) >= cap_X(t) for every z > a0.
For t < t1: exact sweep of ehr_z(t) over z in (a0, zhi]: as z grows, a point (m,n) of a row n < n* enters
at z_b (inclusive), a point of a row n > n* leaves after z_b, where z_b (c n - t n') = t m' - c m.
The value just right of a0 is H(t). Reports the infimum of z where cap_X(t) > ehr_z(t) for some t < t1."""
import sys, os
from fractions import Fraction as Fr
from collections import defaultdict
import numpy as np
from certq import R
from lp import dp
from pivq import H
sys.path.insert(0, R)
from certify import watchdog; watchdog(2000)

def first_bad(p, q, mp, np_, t, zhi, capt):
    c = 2 * (q * mp + p * np_); a0 = Fr(p, q)
    ev = defaultdict(lambda: [0, 0])          # z_b -> [entries, exits]
    nmax = int(Fr(t) * (mp + np_ * zhi) / (c * a0)) + 2
    mmax = int(Fr(t) * (mp + np_ * zhi) / c) + 2
    for n in range(nmax + 1):
        den = c * n - t * np_
        if den == 0: continue
        for m in range(mmax + 1):
            zb = Fr(t * mp - c * m, den)
            if a0 < zb <= zhi:
                ev[zb][0 if den < 0 else 1] += 1
    val = H(p, q, mp, np_, t)
    if val < capt: return a0
    for zb in sorted(ev):
        e, x = ev[zb]
        if val + e < capt: return zb            # value at zb itself
        val += e - x
        if val < capt and zb < zhi: return zb   # open interval just after zb
    return None

cases = [((0,4),(1,4),(9,2),(9,0)), 7,2,3,1, Fr(1,2), '(11;7,2,2,2,2)'], \
        [((0,4),(1,4),(11,2),(13,0)), 9,2,4,1, Fr(1,2), '(13;9,2,2,2,2)'], \
        [((0,13),(2,13),(4,5),(4,0)), 11,2,5,1, Fr(1,2), '(15;11,2,2,2,2)'], \
        [((0,4),(1,4),(13,2),(17,0)), 11,2,5,1, Fr(1,2), '(17;13,4,2,2,2,2)'], \
        [((0,6),(1,6),(13,3),(13,0)), 10,3,3,1, Fr(2,3), '(16;10,3,3,3,3)']
for V, p, q, mp, np_, e1, name in cases:
    c = 2 * (q * mp + p * np_); d = np_ * p - mp * q; assert d >= 1; t1 = -(-c * p * (q - 1) // d)
    cap = np.asarray(dp(list(V), t1))
    zhi = Fr(p, q) + e1
    worst = None
    for t in range(t1):
        zb = first_bad(p, q, mp, np_, t, zhi, int(cap[t]))
        if zb is not None and (worst is None or zb < worst[0]): worst = (zb, t)
    s0 = Fr(d, 2 * q * q * (q - 1) * mp)
    print('%-20s a0=%s line=(%d+%dz)/%d t1=%d s0=%s eps1=%s | c_X <= line on (a0, a0+eps1]: %s'
          % (name, Fr(p, q), mp, np_, c, t1, s0, e1, 'YES' if worst is None else 'NO, first bad z=%s (%.5f) at t=%d' % (worst[0], float(worst[0]), worst[1])), flush=True)
