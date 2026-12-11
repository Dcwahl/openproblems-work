"""CI check for staircase-sums (about a minute).
1. walk.py's exact integer formula for q*S(n) agrees with 60-digit decimal arithmetic.
2. For several r, the certified recursions predict max/min of S(q t) over t <= h_j (h_j = length of the walk's
   excursion at the j-th period); these agree exactly with a brute-force walk.
3. Certificates for a set of r: unbounded above and below with lam+ > 0 > lam-."""
import sys, decimal, numpy as np
from fractions import Fraction as Fr
from walk import qS_chunk
from certify import certify
decimal.getcontext().prec = 60
print('1. exact walk vs 60-digit arithmetic')
for p, q in [(61, 9), (7, 2), (11, 3), (23, 7)]:
    D = p * p - 4 * q * q; sD = decimal.Decimal(D).sqrt(); a = (p + sD) / (2 * q); b = (p - sD) / (2 * q)
    k = np.arange(1, 2001, dtype=np.int64); fast = np.cumsum(qS_chunk(p, q, k)); S = decimal.Decimal(0)
    fl = lambda x: x - x.to_integral_value(rounding=decimal.ROUND_FLOOR)
    for kk in range(1, 2001):
        S += fl(kk * a) + fl(kk * b) - 1
        assert abs(S * q - int(fast[kk - 1])) < decimal.Decimal(10) ** -40
    print('   r = %d/%d: 2000 terms agree' % (p, q))
print('2. certified recursion vs brute force')
for p, q in [(7, 2), (11, 3), (9, 4), (11, 5), (13, 5), (17, 6), (23, 7)]:
    c = certify(p, q, debug=True)
    base, Wd, s, Wmax, Wmin, nc = c['base'], c['Wd'], c['s'], c['Wmax'], c['Wmin'], c['nc']
    h = [d[0] for d in base]; M = [d[2] for d in base]; m = [d[3] for d in base]; S = [d[1] for d in base]
    rows = []
    while True:
        rows.append((h[0], S[0], M[0], m[0]))
        h = [sum(h[i] for i in w) for w in Wd]
        if h[0] * q > 4 * 10 ** 6: break
        M = [max(pr + M[d] for d, pr in Wmax[cc].items()) for cc in range(nc)]
        m = [min(pr + m[d] for d, pr in Wmin[cc].items()) for cc in range(nc)]
        S = [sum(S[i] for i in w) for w in Wd]
    # walk from the start of level n0: the left cell's excursion always starts at 0
    N = rows[-1][0] * q
    k = np.arange(1, N + 1, dtype=np.int64); w = np.cumsum(qS_chunk(p, q, k))[q - 1::q]
    for hj, sj, Mj, mj in rows:
        seg = w[:hj]
        assert Fr(int(seg[-1]), q) == sj and Fr(int(seg.max()), q) == Mj and Fr(int(seg.min()), q) == mj, (p, q, hj)
    print('   r = %d/%d: %d periods agree (walk length %d), lam+ = %s, lam- = %s' % (p, q, len(rows), N, c['lp'], c['lm']))
print('3. certificates')
for p, q in [(7, 2), (9, 2), (7, 3), (8, 3), (9, 4), (11, 5), (17, 6), (15, 7), (17, 8), (19, 9)]:
    c = certify(p, q)
    assert c['status'] == 'certified' and Fr(c['lam_plus']) > 0 > Fr(c['lam_minus']) and c['primitive'], c
    print('   r = %s: L = %d, lam+ = %s, lam- = %s, rate = %+.4f / %+.4f per log n' % (c['r'], c['L'], c['lam_plus'], c['lam_minus'], c['rate_plus'], c['rate_minus']))
print('ok: all checks passed')
