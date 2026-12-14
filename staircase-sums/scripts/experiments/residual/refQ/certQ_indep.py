"""Referee: independent Theorem Q certificates for the 5 claimed classes (own capacities caps.cap_dp, own H,
own index k, own eps1, own onset).  Also an exact sweep (own code) of c_X <= lambda on (a0, a0 + eps1] for t < t1.

Per class:
  k    : index with N_k(z) = m' + n' z for z just right of a0  (#values strictly below at z = a0 + tiny)
  eps1 : sup s with N_k(z) = m' + n'z on (a0, a0 + s)  (first z > a0 where another m + n z meets m' + n' z)
  x0   : doubled reading of [W] Thm 5.11: least x0 >= 2 vol - per + 1 (vol = 4pq) with all of x0..x0+2vol-1 attained
  (L)  : cap <= H on [0, TD], TD >= x0 + 2 vol - 1
  (L3) : (H - S)(t + vol) - (H - S)(t) in {0,1}, = 0 for t odd, on [0, TD]
  (per): cap(t + vol) - cap(t) = S(t + vol) - S(t) on [x0, TD - vol]  (consistency with period 4pq)
  (R)  : cap(c) >= k + 1
  (Lt) : cap(2q m) >= j_m + 1, j_m = last index of value m in N(a0), some m
  sweep: for every t < t1 and every z in (a0, a0 + eps1]: ehr_z(t) >= cap(t)  (piecewise-constant in z:
         evaluate at all breakpoints, all midpoints, and a0 + tiny)
"""
import os, sys, json, time
from fractions import Fraction as F
from math import floor, ceil
import numpy as np
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, R)
from certify import watchdog; watchdog(2000)
from caps import cap_dp
from lemma2_bf import H, S, ehr


def index_right(p, q, mp, np_):
    a0 = F(p, q); z = a0 + F(1, 10 ** 9)
    v = mp + np_ * z
    return sum(1 for n in range(0, int(v / a0) + 2) for m in range(0, int(v) + 2) if m + n * z < v)


def eps1(p, q, mp, np_):
    a0 = F(p, q); best = None
    v1 = mp + np_ * (a0 + 2)
    for n in range(0, int(v1 / a0) + 3):
        for m in range(0, int(v1) + 3):
            if n == np_:
                continue
            z = F(mp - m, n - np_)
            if z > a0 and (best is None or z < best):
                best = z
    return best - a0


def last_index(p, q, v):
    a0 = F(p, q)
    return sum(1 for n in range(0, int(v / a0) + 1) for m in range(0, int(v) + 1) if m + n * a0 <= v) - 1


def sweep(p, q, mp, np_, t, zhi, capt):
    """min over z in (a0, zhi] of ehr_z(t) >= capt ?  Breakpoints: row n has x_z(n) = t(m'+n'z)/c - n z,
    linear in z; it crosses integer m at z = (t m' - c m)/(c n - t n')."""
    c = 2 * (q * mp + p * np_); a0 = F(p, q)
    bps = {zhi}
    nmax = int(F(t) * (mp + np_ * zhi) / c / a0) + 2
    mmax = int(F(t) * (mp + np_ * zhi) / c) + 2
    for n in range(nmax + 1):
        den = c * n - t * np_
        if den == 0:
            continue
        for m in range(mmax + 1):
            z = F(t * mp - c * m, den)
            if a0 < z <= zhi:
                bps.add(z)
    pts = sorted(bps)
    cand = set(pts)
    prev = a0
    for z in pts:
        cand.add((prev + z) / 2)
        prev = z
    P = np.array([z.numerator for z in cand], dtype=object); Q = np.array([z.denominator for z in cand], dtype=object)
    P = P.astype(np.int64); Q = Q.astype(np.int64)
    tot = np.zeros(len(cand), dtype=np.int64)
    for n in range(nmax + 2):
        num = t * (mp * Q + np_ * P) - c * n * P          # c Q (m + n z) <= t Q (m' + n' z)  <=>  m <= num / (c Q)
        tot += np.where(num >= 0, num // (c * Q) + 1, 0)
    worst = int(tot.min())
    # spot-check the vectorised count against the exact Fraction count
    zz = sorted(cand)[len(cand) // 2]
    assert ehr(p, q, mp, np_, t, zz) == int(tot[list(cand).index(zz)])
    return worst >= capt, worst


CASES = [('(11;7,2,2,2,2)', 7, 2, 3, 1), ('(13;9,2,2,2,2)', 9, 2, 4, 1), ('(15;11,2,2,2,2)', 11, 2, 5, 1),
         ('(17;13,4,2,2,2,2)', 11, 2, 5, 1), ('(16;10,3,3,3,3)', 10, 3, 3, 1)]

if __name__ == '__main__':
    Cl = json.load(open(os.path.join(R, 'experiments/residual/classes26.json')))
    do_sweep = '--nosweep' not in sys.argv
    for key, p, q, mp, np_ in CASES:
        t0 = time.time()
        d = Cl[key]; V = [tuple(v) for v in d['Vs'][0]]
        per, vol = d['per'], d['vol']
        assert (per, vol, d['p'], d['q']) == (2 * (p + q), 4 * p * q, p, q)
        c = 2 * (q * mp + p * np_); delta = p * np_ - q * mp
        k = index_right(p, q, mp, np_); e1 = eps1(p, q, mp, np_)
        t1 = ceil(F(c * p * (q - 1), delta)); s0 = F(delta, 2 * q * q * (q - 1) * mp)
        TD = (2 * vol - per + 1) + 5 * vol
        cap = cap_dp(V, TD)
        att = [t for t in range(1, TD + 1) if cap[t] > cap[t - 1]]
        atts = set(att)
        x0 = next(x for x in range(2 * vol - per + 1, TD) if all(x + i in atts for i in range(2 * vol)))
        assert x0 + 2 * vol - 1 <= TD
        Hs = [H(p, q, mp, np_, t) for t in range(TD + 1)]
        L = all(int(cap[t]) <= Hs[t] for t in range(TD + 1))
        nslack0 = sum(int(cap[t]) == Hs[t] for t in range(TD + 1))
        L3 = all(((Hs[t + vol] - S(p, q, t + vol)) - (Hs[t] - S(p, q, t))) in ((0,) if t % 2 else (0, 1)) for t in range(TD + 1 - vol))
        perok = all(int(cap[t + vol]) - int(cap[t]) == S(p, q, t + vol) - S(p, q, t) for t in range(x0, TD + 1 - vol))
        Rok = int(cap[c]) >= k + 1
        Lt = [m for m in range(1, 6) if 2 * q * m <= TD and int(cap[2 * q * m]) >= last_index(p, q, m) + 1]
        print('%-20s a0=%s line (%d+%dz)/%d delta=%d k=%d eps1=%s t1=%d s0=%s | x0=%d TD=%d (L)=%s [cap=H at %d t] (L3)=%s period-4pq=%s (R)=%s c_k<=%d (Lt) m=%s'
              % (key, F(p, q), mp, np_, c, delta, k, e1, t1, s0, x0, TD, L, nslack0, L3, perok, Rok, c, Lt), flush=True)
        if do_sweep:
            zhi = F(p, q) + e1
            bad = [t for t in range(t1) if not sweep(p, q, mp, np_, t, zhi, int(cap[t]))[0]]
            print('    sweep t < %d over z in (a0, a0+eps1]: ehr_z(t) >= cap(t) everywhere: %s %s [%.1fs]'
                  % (t1, not bad, bad[:5], time.time() - t0), flush=True)
