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
        h = [sum(w.cnt[d] * h[d] for d in range(nc)) for w in Wd]
        if h[0] * q > 4 * 10 ** 6: break
        M = [max(pr + M[d] for d, pr in Wmax[cc].items()) for cc in range(nc)]
        m = [min(pr + m[d] for d, pr in Wmin[cc].items()) for cc in range(nc)]
        S = [sum(w.cnt[d] * S[d] for d in range(nc)) for w in Wd]
    # walk from the start of level n0: the left cell's excursion always starts at 0
    N = rows[-1][0] * q
    k = np.arange(1, N + 1, dtype=np.int64); w = np.cumsum(qS_chunk(p, q, k))[q - 1::q]
    for hj, sj, Mj, mj in rows:
        seg = w[:hj]
        assert Fr(int(seg[-1]), q) == sj and Fr(int(seg.max()), q) == Mj and Fr(int(seg.min()), q) == mj, (p, q, hj)
    print('   r = %d/%d: %d periods agree (walk length %d), lam+ = %s, lam- = %s' % (p, q, len(rows), N, c['lp'], c['lm']))
print('3. certificates')
for p, q in [(7, 2), (9, 2), (7, 3), (8, 3), (9, 4), (11, 5), (17, 6), (15, 7), (17, 8), (19, 9), (35, 4), (39, 4), (61, 9)]:
    c = certify(p, q)
    assert c['status'] == 'certified' and Fr(c['lam_plus']) > 0 > Fr(c['lam_minus']) and c['primitive'], c
    print('   r = %s: L = %d, lam+ = %s, lam- = %s, rate = %+.4f / %+.4f per log n' % (c['r'], c['L'], c['lam_plus'], c['lam_minus'], c['rate_plus'], c['rate_minus']))
print('4. contrast: S = sum ({k alpha} - {k alpha - k t}) with t NOT the trace of alpha can be one-sided; Galois pairs are not')
import renorm
from fractions import Fraction as Fr2
for name, gen, (p, q), want in [('alpha = (sqrt5 - 1)/2, t = 1/2', (5, Fr2(-1, 2), Fr2(1, 2)), (1, 2), ('1', '0')),
                                ('alpha = sqrt2 - 1, t = 1/2', (2, -1, 1), (1, 2), ('0', '-3/2')),
                                ('alpha = 1/4 + sqrt2, t = trace = 1/2 (Galois pair, norm -31/16)', (2, Fr2(1, 4), 1), (1, 2), ('7', '-7'))]:
    renorm.GEN = gen
    c = certify(p, q)
    assert (c['lam_plus'], c['lam_minus']) == want, (name, c)
    print('   %s: lam+ = %s, lam- = %s' % (name, c['lam_plus'], c['lam_minus']))
renorm.GEN = None
# brute force for the first: S(n) >= 0 for all n <= 10^6 (exact integer arithmetic, alpha = (sqrt5 - 1)/2)
N = 10 ** 6; k = np.arange(1, N + 1, dtype=np.int64)
def isq(x):
    s_ = np.floor(np.sqrt(x.astype(np.float64))).astype(np.int64)
    for _ in range(3):
        s_ = np.where(s_ * s_ > x, s_ - 1, s_); s_ = np.where((s_ + 1) * (s_ + 1) <= x, s_ + 1, s_)
    return s_
fa = (isq(5 * k * k) - k) // 2                       # floor(k alpha)
fb = (isq(20 * k * k) - 2 * k - 2 * k) // 4          # floor(k alpha - k/2) = floor((2 k sqrt5 - 2k - 2k)/4)
w = np.cumsum(2 * (fb - fa) + k)                     # 2 S(n)
assert w.min() == 0 and w.max() >= 10
print('   brute force, alpha = (sqrt5 - 1)/2, t = 1/2: min S = %s, max S = %s over n <= 10^6' % (w.min() / 2, w.max() / 2))
print('5. Cesaro means: recursion vs brute force, and the drift mu (0 for our sums, nonzero for a one-sided contrast case)')
from mean_drift import drift
for p, q in [(7, 2), (11, 3), (9, 4), (11, 5), (13, 5), (17, 6), (23, 7)]:
    c = drift(p, q, debug=True); base, Wd, nc = c['base'], c['Wd'], c['nc']
    h = [d[0] for d in base]; P = [d[4] for d in base]; rows = []
    while True:
        rows.append((h[0], P[0]))
        P = [sum(w.cnt[d] * P[d] + w.psd[d] * h[d] for d in range(nc)) for w in Wd]
        h = [sum(w.cnt[d] * h[d] for d in range(nc)) for w in Wd]
        if h[0] * q > 4 * 10 ** 6: break
    N = rows[-1][0] * q
    k = np.arange(1, N + 1, dtype=np.int64); w = np.cumsum(qS_chunk(p, q, k))[q - 1::q]
    for hj, Pj in rows: assert Fr(int(w[:hj].sum()), q) == Pj, (p, q, hj)
    mu = drift(p, q); assert abs(mu) < 1e-9, (p, q, mu)
    print('   r = %d/%d: Cesaro sums agree over %d periods; mean of S over the walk: %s; mu = %.1e' % (p, q, len(rows), ', '.join('%.3f' % float(Pj / hj) for hj, Pj in rows), mu))
renorm.GEN = (5, Fr2(-1, 2), Fr2(1, 2)); mu = drift(1, 2); renorm.GEN = None
assert abs(mu - 0.5) < 1e-9, mu
print('   alpha = (sqrt5 - 1)/2, t = 1/2 (bounded below): mu = %.4f, strictly between lam- = 0 and lam+ = 1' % mu)
print('6. mean reciprocity (PROOF.md, Lemma B) at 60 digits, and its constant')
from mpmath import mp, mpf, floor as mfloor, sqrt as msqrt, quad, pi as mpi, ceil as mceil
mp.dps = 60
def lemma_b_gap(x, N):
    y = 1 / x; frac = lambda t: t - mfloor(t); half = mpf(1) / 2
    psi = lambda f: f / 2 + (f * f - f) / (2 * x)
    Pg = lambda g, f: (g - 1) * g * (g + 1) / (6 * x) - (f / x + half) * g * (g - 1) / 2
    Fb = lambda f: -f * (f - half) + mfloor(x + f) * psi(f) + Pg(mfloor(x + f), f)
    Cx = [mpf(0)]
    for n in range(1, N + 2): Cx.append(Cx[-1] + frac(n * x) - half)
    lhs = mpf(0); Cy = mpf(0)
    for m in range(1, int(mfloor((N + 1) * x))): Cy += frac(m * y) - half; lhs += Cy
    rhs = -x * sum(Cx[1:N + 1]) + sum(Fb(frac(n * x)) for n in range(1, N + 1)) + frac((N + 1) * x) * Cx[N] + Pg(mfloor(x), 0)
    integral = quad(Fb, [0, mceil(x) - x, 1]) - x * (mpf(1) / 4 - (x + 1 / x) / 12)
    return abs(lhs - rhs), abs(integral)
for name, x in [('a(7/2)', (7 + msqrt(33)) / 4), ('a(11/5)', (11 + msqrt(21)) / 10), ('sqrt 2', msqrt(2)), ('pi', mpi)]:
    g = [lemma_b_gap(x, N) for N in (1, 7, 40, 120)]
    assert max(u for u, _ in g) < mpf(10) ** -45 and max(v for _, v in g) < mpf(10) ** -30, (name, g)
    print('   x = %s: identity holds to %s, integral of F = x kappa(x) to %s' % (name, mp.nstr(max(u for u, _ in g), 3), mp.nstr(max(v for _, v in g), 3)))
print('ok: all checks passed')
