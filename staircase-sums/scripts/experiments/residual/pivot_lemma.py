"""Sanity checks (exact arithmetic) of the two elementary lemmas behind Theorem P.

ehr_z(t) := #{(m,n) in Z_{>=0}^2 : 4p(m + n z) <= t (z + p)}   (= cap of E(4p/(z+p), 4pz/(z+p)))
ehr_p(t)  = #{2m + 2pn <= t}                                      (= cap of E(2, 2p))
d(t)      = [t even] * ceil(t/(4p))
delta(t)  = [t even and 0 < t mod 4p < 2p]
H(t)      = ehr_p(t) - d(t) + delta(t)

Lemma A (pivot):    ehr_z(t) >= H(t) for every real z > p and every integer t >= 0.
Lemma A' (sharp):   ehr_z(t) = H(t) for z in (p, p + eps_t).
Lemma B (period):   H(t + 4p) - H(t) = S(t + 4p) - S(t), S(t) = (t^2 + (2p+2) t)/(8p).
Closed form:        ehr_p(2pM + rho) = p M(M+1)/2 + (M+1)(floor(rho/2) + 1), 0 <= rho < 2p.
"""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _H)
import sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(_H, '..', '..'))
from certify import watchdog
watchdog(2000)


def ehr_z(p, z, t):
    # count n >= 0, m >= 0 with 4p m <= t(z+p) - 4p z n
    tot = 0
    n = 0
    while True:
        rhs = t * (z + p) - 4 * p * z * n
        if rhs < 0:
            break
        tot += int(rhs // (4 * p)) + 1   # floor(rhs/(4p)) + 1, rhs a Fraction >= 0
        n += 1
    return tot


def ehr_p(p, t):
    return sum((t - 2 * p * n) // 2 + 1 for n in range(t // (2 * p) + 1))


def ehr_p_closed(p, t):
    M, rho = divmod(t, 2 * p)
    return p * M * (M + 1) // 2 + (M + 1) * (rho // 2 + 1)


def H(p, t):
    d = -(-t // (4 * p)) if t % 2 == 0 else 0
    dl = 1 if (t % 2 == 0 and 0 < t % (4 * p) < 2 * p) else 0
    return ehr_p(p, t) - d + dl


def S(p, t):
    return Fr(t * t + (2 * p + 2) * t, 8 * p)


bad = 0
for p in range(2, 13):
    T = 40 * p
    zs = [p + Fr(1, 10 ** 6), p + Fr(1, 997), p + Fr(1, 13), p + Fr(1, 3), p + Fr(7, 5), p + Fr(5), 3 * p + Fr(1, 7)]
    for t in range(T + 1):
        h = H(p, t)
        assert ehr_p(p, t) == ehr_p_closed(p, t)
        for z in zs:
            e = ehr_z(p, z, t)
            if e < h:
                bad += 1
                print('Lemma A FAILS p=%d t=%d z=%s: ehr_z=%d < H=%d' % (p, t, z, e, h))
        # sharpness: z = p + 1/(10^6) is below every breakpoint for t <= 40p, p <= 12
        if ehr_z(p, p + Fr(1, 10 ** 6), t) != h:
            bad += 1
            print('Lemma A\' fails p=%d t=%d' % (p, t))
        if t + 4 * p <= T and (H(p, t + 4 * p) - H(p, t)) != S(p, t + 4 * p) - S(p, t):
            bad += 1
            print('Lemma B fails p=%d t=%d' % (p, t))
    print('p=%2d: Lemma A (7 values of z), A\' and B checked for t <= %d' % (p, T), flush=True)
print('failures:', bad)
