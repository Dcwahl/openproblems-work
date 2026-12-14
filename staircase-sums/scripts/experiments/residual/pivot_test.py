"""Brute force for Lemma A_q (both ranges), Lemma B_q and 'H = lim_{z->a0+} ehr_z' on random parameters
(p, q coprime, p > q, line (m' + n' z)/c with c = 2(q m' + p n'), delta = n'p - m'q >= 0). Exact integers."""
import random, sys, os
from math import gcd
from fractions import Fraction as Fr
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
from certify import watchdog; watchdog(1500)
from pivq import H, S, ehr0
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from certify_q1_helpers import H as Hp

def ehr_int(p, q, mp, np_, t, P, Q):
    """#{(m,n): c(m + n P/Q) <= t(mp + np_ P/Q)} with integers only"""
    c = 2 * (q * mp + p * np_)
    rhs = t * (mp * Q + np_ * P)          # c (m Q + n P) <= rhs
    tot, n = 0, 0
    while c * n * P <= rhs:
        tot += (rhs - c * n * P) // (c * Q) + 1
        n += 1
    return tot

random.seed(7)
params = set()
while len(params) < 60:
    q = random.randint(1, 6); p = random.randint(q + 1, 14)
    if gcd(p, q) != 1: continue
    np_ = random.choice([1, 1, 1, 2, 3])
    mmax = (np_ * p) // q
    mp = random.randint(0, mmax)
    params.add((p, q, mp, np_))
params = sorted(params) + [(7, 2, 3, 1), (9, 2, 4, 1), (11, 2, 5, 1), (10, 3, 3, 1)]
nA1 = nA2 = nB = nL = 0; fails = []
for (p, q, mp, np_) in params:
    c = 2 * (q * mp + p * np_); d = np_ * p - mp * q
    a0P, a0Q = p, q
    t1 = (c * p * (q - 1) + d - 1) // d if d > 0 else (0 if q == 1 else None)
    s0 = Fr(d, 2 * q * q * (q - 1) * mp) if (q > 1 and mp > 0) else None
    Tm = 260
    Hs = [H(p, q, mp, np_, t) for t in range(Tm + 4 * p * q + 1)]
    # H = limit
    for t in range(Tm):
        z = Fr(p, q) + Fr(1, 10 ** 9)
        if ehr_int(p, q, mp, np_, t, z.numerator, z.denominator) != Hs[t]: fails.append(('lim', p, q, mp, np_, t))
        nL += 1
    # B_q
    for t in range(Tm):
        inc = (Hs[t + 4 * p * q] - S(p, q, t + 4 * p * q)) - (Hs[t] - S(p, q, t))
        if inc not in (0, 1) or (t % 2 == 1 and inc != 0): fails.append(('B', p, q, mp, np_, t, inc))
        nB += 1
    # A_q (ii): s <= s0, all t   (q=1 or mp=0: any s)
    for t in range(Tm):
        for _ in range(4):
            if s0 is None: s = Fr(random.randint(1, 10 ** 6), random.choice([10 ** 4, 10 ** 6, 10 ** 7]))
            else: s = s0 * Fr(random.randint(1, 10 ** 6), 10 ** 6)
            z = Fr(p, q) + s
            if ehr_int(p, q, mp, np_, t, z.numerator, z.denominator) < Hs[t]: fails.append(('A2', p, q, mp, np_, t, s))
            nA2 += 1
    # A_q (i): t >= t1, any s
    if t1 is not None:
        for t in list(range(t1, t1 + 40)) + [t1 + random.randint(40, 400) for _ in range(20)]:
            h = H(p, q, mp, np_, t)
            for s in [Fr(1, 10 ** 6), Fr(1, 97), Fr(1, 7), Fr(1, 2), Fr(1), Fr(3), Fr(25)] + [Fr(random.randint(1, 10 ** 5), 10 ** 4)]:
                z = Fr(p, q) + s
                if ehr_int(p, q, mp, np_, t, z.numerator, z.denominator) < h: fails.append(('A1', p, q, mp, np_, t, s))
                nA1 += 1
# q = 1 consistency with Theorem P's H_p
for p in range(2, 13):
    for t in range(0, 30 * p):
        if H(p, 1, p, 1, t) != Hp(p, t): fails.append(('Hp', p, t))
print('params', len(params), '| limit checks', nL, '| B_q checks', nB, '| A_q(ii) checks', nA2, '| A_q(i) checks', nA1)
print('failures:', len(fails), fails[:10])
