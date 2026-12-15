"""CI check for staircase-sums (about a minute).
1. walk.py's exact integer formula for q*S(n) agrees with 60-digit decimal arithmetic.
2. For several r, the certified recursions predict max/min of S(q t) over t <= h_j (h_j = length of the walk's
   excursion at the j-th period); these agree exactly with a brute-force walk.
3. Certificates for a set of r: unbounded above and below with lam+ > 0 > lam-.
... 9. The residual family: Lemma A of Theorem P, and its certificate for two classes known from the literature.
... 13. The symmetry lam- = -lam+ (PROOF.md, Step 7): A_P = A(y) exactly, char-poly symmetry, controls, table vs eps0."""
import sys, decimal, numpy as np
from fractions import Fraction as Fr
from walk import qS_chunk
from certify import certify
from qd import QD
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
print('7. integer r (PROOF.md, Theorem 3): the step functions F_j against brute force, and exact certificates')
from intcase import setupF, uv, brute_d, certify_class
for per, vol, nmax in [(6, 4, 30), (10, 20, 20), (12, 18, 12)]:
    r, a, delta, beta, Fj = setupF(per, vol); u, v = uv(per, a)
    assert u + v == per and u * v == vol
    for j in range(per):
        F, pts, vals, mean, jumps = Fj(j)
        assert mean == 0, (per, vol, j)                                  # F_j has mean exactly 0
        assert (not jumps) == ((j * beta).denominator == 1), (per, vol, j)  # flat exactly when j beta is an integer
        dprev = brute_d(per, vol, j, u, v); y = QD(0)
        for n in range(nmax):
            dn = brute_d(per, vol, (n + 1) * per + j, u, v)
            assert dn - dprev == F(y), (per, vol, j, n)                  # Lemma I.2, exactly
            dprev = dn; y = (y + a).frac()
    print('   per %d vol %d (r = %d, beta = %s): Lemma I.2 exact for all j, n < %d' % (per, vol, r, beta, nmax))
for per, vol, lam in [(6, 4, 3), (10, 20, 1)]:
    c = certify_class(per, vol, 1)
    assert c['status'] == 'certified' and Fr(c['lam_plus']) == lam and Fr(c['lam_minus']) == -lam and abs(c['mu']) < 1e-9, c
    print('   per %d vol %d, class j = 1: lam+ = %s, lam- = %s, certified: d is unbounded below' % (per, vol, c['lam_plus'], c['lam_minus']))
print('8. rational a0 and Lemma E (PROOF_rational.md)')
from math import floor as ffloor
for per, p, q in [(12, 2, 1), (10, 3, 2), (6, 2, 1), (15, 3, 2)]:
    L = Fr(p + q, per); u = Fr(per * q, p + q); v = Fr(per * p, p + q); vol = u * v; worst = 0
    for T in range(1, 1200):
        cnt = sum(1 + ffloor((T - n * v) / u) for n in range(int(T / v) + 1))
        dT = cnt - Fr(T * T + per * T) / (2 * vol)
        worst = max(worst, abs(dT - L * T * (1 - 2 * ((L * T) % 1)) / (2 * p * q)))
    assert worst <= 1, (per, p, q, worst)
    print('   Lemma R, per %d, a0 = %d/%d: |d - L T (1 - 2{L T})/(2pq)| <= %s for T < 1200' % (per, p, q, worst))
sys.path.insert(0, 'experiments/conj123')
from ech import ech_convex, cap_from_seq
from genweights import cap_lower_bound
from residual import N_ell
# (name, weights, (u, v) of the ellipsoid at a0, whether (6.3) should hold)
for name, b, bs, uv, holds in [('(6,8) residual, non-monotone', 4, [2, 1, 1, 1, 1], (2, 4), True),
                               ('E(3,4) residual', 4, [1, 1, 1, 1], (2, 6), True),
                               ('(8,16) r = 2, non-monotone', 5, [2, 1, 1, 1, 1, 1], (4, 4), False)]:
    per = 3 * b - sum(bs); vol = b * b - sum(w * w for w in bs)
    c = ech_convex(b, bs, 1500, slack=4); Tm = int(c[-1]) - 1; cap = cap_from_seq(c, Tm)
    gaps = []
    for T in range(3 * vol, min(Tm, 9 * vol)):
        lb = cap_lower_bound(b, bs, T, span=2)
        assert lb <= cap[T], (name, T, lb, cap[T])                      # Lemma E's bound is valid
        gaps.append(Fr(lb) - Fr(T * T + per * T, 2 * vol))
    g1 = min(gaps[:3 * vol]); g2 = min(gaps[3 * vol:])
    assert g1 == g2, (name, g1, g2)                                      # LB - S(T) is bounded (periodic)
    cE = N_ell(uv[0], uv[1], 1500)
    assert bool((cE <= c).all()) == holds, name                          # (6.3), c_k(E(u,v)) <= c_k(X) for k < 1500
    print('   %s: weights (%d; %s), per %d, vol %d: Lemma E bound <= cap, LB - S(T) >= %s; (6.3) %s' % (name, b, ','.join(map(str, bs)), per, vol, g1, 'holds' if holds else 'fails'))
print('9. residual family: Proposition 5 and Theorem P (PROOF_rational.md 3b, 3c)')
sys.path.insert(0, 'experiments/residual')
from certify_q1_helpers import H, ehr_p, last_index_N
from math import floor as _fl
for p in (2, 3, 4):                          # Lemma A: ehr_z(t) >= H_p(t), brute force, exact
    for z in (Fr(p) + Fr(1, 7), Fr(p) + Fr(1, 2), Fr(p) + Fr(3, 2), Fr(3 * p) + Fr(1, 7)):
        for t in range(0, 20 * p):
            ez = sum(_fl(Fr(t) * (z + p) / (4 * p) - n * z) + 1 for n in range(int(Fr(t) * (z + p) / (4 * p * z)) + 1))
            assert ehr_p(p, t) == sum(t // 2 - p * n + 1 for n in range(t // (2 * p) + 1)) and ez >= H(p, t), (p, z, t)
    z = Fr(p) + Fr(1, 10 ** 6)                # Lemma A': equality for z close to p
    for t in range(0, 20 * p):
        assert sum(_fl(Fr(t) * (z + p) / (4 * p) - n * z) + 1 for n in range(int(Fr(t) * (z + p) / (4 * p * z)) + 1)) == H(p, t)
print('   Lemma A (ehr_z >= H_p) and its sharpness checked for p = 2, 3, 4, t < 20p')
# Theorem P's certificate (L), (R), (Lt) with the Wormleighton onset (doubled reading), for the two literature controls
for name, b, bs, p, onset in [('E(3,4) class', 4, [1, 1, 1, 1], 3, 17), ('5 H_{1/5} (BHMMMPW Thm 94)', 5, [1], 6, 42)]:
    c = ech_convex(b, bs, 1500, slack=12); Tm = int(c[-1]) - 1; cap = cap_from_seq(c, Tm)
    att = set(int(x) for x in c)
    x0 = next(x for x in range(6 * p - 1, Tm) if all((x + i) in att for i in range(8 * p)))
    assert x0 == onset and x0 + 8 * p < Tm, (name, x0)
    assert all(cap[t] <= H(p, t) for t in range(0, x0 + 4 * p)), name                       # (L) on the finite window
    S = lambda t: Fr(t * t + (2 * p + 2) * t, 8 * p)
    assert all(cap[t] - S(t) == cap[t + 4 * p] - S(t + 4 * p) for t in range(x0, Tm - 4 * p)), name  # periodicity beyond x0
    assert int(c[3 * p + 1]) <= 4 * p, name                                                  # (R)
    Lt = [m for m in range(1, 7) if int(c[last_index_N(p, m)]) <= 2 * m]; assert Lt, name   # (Lt)
    print('   %s: (L) on t < x0 + 4p with onset x0 = %d, cap - S is 4p-periodic up to %d, (R) c_%d = %d, (Lt) at m = %d: no staircase' % (name, x0, Tm, 3 * p + 1, int(c[3 * p + 1]), Lt[0]))
print('10. Theorem G and (6,8) (PROOF_rational.md 3d)')
from capformula import cap_identity, apriori_onsets, phi_period, C_const, invariants as _inv
for name, b, bs in [('E(3,4) class', 4, [1, 1, 1, 1]), ('5 H_{1/5}', 5, [1]), ('(6,8), non-monotone', 4, [2, 1, 1, 1, 1]),
                    ('(11;7,2,2,2,2)', 11, [7, 2, 2, 2, 2])]:
    c = ech_convex(b, bs, 1500, slack=12); Tm = min(int(c[-1]) - 1, 300)
    capI, _, _ = cap_identity(b, bs, Tm)
    assert (capI[:Tm + 1] == cap_from_seq(c, Tm)[:Tm + 1]).all(), name          # Proposition G1 = (2.7)
    print('   Proposition G1 (cap = max of Q over the orthant) agrees with (2.7) for t <= %d: %s' % (Tm, name))
b, bs, p = 4, [2, 1, 1, 1, 1], 2
g0, L0a, t1a = apriori_onsets(b, bs)
assert (g0, L0a, t1a) == (9, 49, 70)
per, vol = _inv(b, bs)
capI, _, _ = cap_identity(b, bs, t1a + vol)
assert all(capI[t] == H(p, t) for t in range(t1a + vol))                        # cap = H_2 on [0, t1 + vol)
assert all(H(p, t + vol) - H(p, t) == t + 3 * p + 1 for t in range(400))       # Lemma B
ph = [x[0] for x in phi_period(b, bs, g0)]
Cc = C_const(b, bs)
assert ph == [Fr(1), Fr(9, 16), Fr(1), Fr(5, 16), Fr(1, 2), Fr(9, 16), Fr(1, 2), Fr(5, 16)] and all(Cc - x <= g0 for x in ph)
assert next(t for t in range(99) if capI[t] >= 2) == 2 and next(t for t in range(99) if capI[t] >= 8) == 8   # c_1 = 2, c_7 = 8
print('   (6,8): a priori onset t1 = 70 (Theorem G), cap = H_2 on [0, 78), so cap = H_2 for all t; (R) c_7 = 8, (Lt) c_1 = 2: no staircase')
print('11. Theorem Q, q >= 2 (PROOF_rational.md 3e)')
import pivq
from certq import certify as _certq
pq = (7, 2, 3, 1)                                  # (11;7,2,2,2,2): a0 = 7/2, line (3 + z)/26, delta = 1
s0 = Fr(1, 24); t1 = 182
for t in range(0, 260):
    for s in ([s0, s0 / 3] if t < t1 else [Fr(1, 7), Fr(1, 2), Fr(5, 2), Fr(9)]):
        assert pivq.ehr_z(*pq, t, Fr(7, 2) + s) >= pivq.H(*pq, t), (t, s)            # Lemma Q2 (iii), (iv)
for t in range(0, 400):
    d = (pivq.H(*pq, t + 56) - pivq.H(*pq, t)) - (t + 2 * 7 * 2 + 7 + 2)            # Lemma Q3: H - S gains 0 or 1
    assert d in ((0,) if t % 2 else (0, 1)), (t, d)
r = _certq([(0, 4), (1, 4), (9, 2), (9, 0)], 11, [7, 2, 2, 2, 2], 7, 2, 3, 1, 10)
assert r['L'] and r['R'] and r['Lt'] and r['B'] and r['agree'] and r['delta'] == 1, r
print('   (11;7,2,2,2,2): Lemma Q2 checked for t < 260, Lemma Q3 for t < 400, certificate (L) (R) (Lt) with onset %d: no staircase' % r['x0'])
print('12. Theorem 6: every q = 1 residual domain (PROOF_rational.md 3f)')
import subprocess, tempfile, os as _os
for p in (2, 3, 5, 8):                             # Theorem W: cap_{W(p,j)} = H_p (Proposition G1)
    for j in (0, 1, 3):
        b, bs = p + j + 2, [p + j] + [2] * j + [1, 1, 1, 1]
        capW, _, _ = cap_identity(b, bs, 8 * p)
        assert all(capW[t] == H(p, t) for t in range(8 * p + 1)), (p, j)
print('   Theorem W: cap of W(p,j) = H_p for p = 2, 3, 5, 8, j = 0, 1, 3, t <= 8p')
QD = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'experiments', 'qone')
with tempfile.TemporaryDirectory() as td:          # Theorem C: referee's strip enumeration, all polygons with 2A <= 24
    out = subprocess.run([sys.executable, _os.path.join(QD, 'refW', 'strip_enum.py'), '24', '5'], cwd=td,
                         capture_output=True, text=True, check=True).stdout
want = {2: (11, 0), 3: (16, 7), 4: (21, 6), 5: (26, 2), 6: (31, 3)}
for I, (c2, nc) in want.items():
    assert '  I=%d: collinear-interior (width 2) classes %d; non-collinear classes %d' % (I, c2, nc) in out, I
assert 'by I: {1: 16, 2: 45, 3: 120, 4: 211, 5: 403,' in out
print('   Theorem C: polygons with I = p, B = 2p+2, p <= 6: width 2 (5p+1 classes) or one of 7+6+2+3 = 18 (Haase-Schicho gives p <= 6)')
out = subprocess.run([sys.executable, 'exc.py'], cwd=_os.path.join(QD, 'refW'), capture_output=True, text=True, check=True).stdout
assert 'all 18: F_unc <= H_p on a period, shift identity, refinement invariance, (Lt) witness: True' in out
print('   the 18 exceptions: toric F_unc <= H_p on a period, shift identity, refinement invariance, (Lt) witness')
print('13. symmetry lam- = -lam+ (PROOF.md, Step 7)')
import json as _json
SY = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'experiments', 'symmetry')
def _run(args):
    with tempfile.TemporaryDirectory() as td:
        return subprocess.run([sys.executable, _os.path.join(SY, args[0])] + args[1:], cwd=td, capture_output=True, text=True, check=True).stdout
for l in _run(['bridge_exact.py', '7/2', '9/4', '13/5', '11/5', '17/5']).split('\n'):
    if not l.strip(): continue
    d = _json.loads(l)
    assert d['AP_equals_direct_AR4'] and d['A3_midpoints'] and d['traces_palindromic_n_le_d'] and d['trace_formula_n_le_6'] and d['lam_match'], d['r']
    assert d['lam'][1] == '-' + d['lam'][0], d['r']
print('   A_P(y) (engine) = A(y) (orbits of eps0 * I_c), exactly, for r = 7/2, 9/4, 13/5, 11/5, 17/5; (A3) at all cell midpoints;')
print('   tr A(y)^n palindromic for n <= 2q; trace formula for n <= 6; Karp cycle means = table lam+, lam- = -lam+')
for l in _run(['symcheck.py', '29/12', '43/20', '27/13']).split('\n'):
    if l.strip(): d = _json.loads(l); assert d['charpoly_sym'] and d['nontrivial'] and d['n0'] == 0 and d['P'] == 1, d['r']
print('   det(xI - A(y)) = det(xI - A(1/y)) (mod 2^61 - 1, 3 random y) for r = 29/12, 43/20, 27/13')
out = _run(['negctl.py'])
assert 'golden, t=1/2 (contrast, lam+=1, lam-=0) cells 4 n0 0 L 8 charpoly_sym False' in out and 'charpoly_sym True' in out.split('Galois pair')[1]
print('   controls: the test fails for two one-sided contrast sums and passes for a Galois pair')
out = _run(['check_table.py', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'results', 'table_q12_r10_all.jsonl')])
assert 'rows 349 mismatches 0' in out
print('   all 349 table rows: 2q cells, n0 = 0, period = Rauzy period of delta, Perron root = 1/eps0 (selfsimilarity.md, Thms 2.2, 4.1)')
out = _run(['galois_ref/engine_rates.py'])
_rows = [_json.loads(l) for l in out.split('\n') if l.strip()]
assert len(_rows) == 12 and all(d['lam'][1] == '-' + d['lam'][0] and d['primitive'] for d in _rows)
_r3 = [d for d in _rows if d['D'] == 3 and d['u'] == '1/4' and d['v'] == '1/4'][0]
assert abs(_r3['c'][0] - 0.18983) < 1e-4, _r3      # brute force to 10^8 agrees (results/symmetry/galois/brute_growth.log)
print('   Galois pairs of other norms (symmetry/galois.md): lam- = -lam+ for 12 pairs; rate for alpha = (1+sqrt3)/4 is 0.18983 (the P >= 2 rate bug is fixed)')
print('14. the fibre frame: Lemma F, Theorem F, Proposition FAM, Conjecture T (A)-(B) (PROOF_rational.md 3g)')
FB = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'experiments', 'residual', 'fibre')
def _runf(args):
    with tempfile.TemporaryDirectory() as td:
        return subprocess.run([sys.executable, _os.path.join(FB, args[0])] + args[1:], cwd=td, capture_output=True, text=True, check=True).stdout
out = _runf(['fibre.py'])
assert "Counter({(False, False, 'neg'): 690, (True, True, 'fibre'): 127})" in out, out[-300:]
print('   Lemma F: (6.3) <=> W Cremona-reduces to F, on all 817 census classes with q >= 2 and per <= 32 (690 negative entry, 127 fibre)')
out = _runf(['run_frame.py'])
assert "Counter({('prop5', 'L<=0', 'R='): 117, ('thmQ', 'L<=0', 'R='): 10})" in out and 'BAD' not in out, out[-300:]
print('   Theorem F: kappa+ = census line slope, kappa- = 0, on all 127 classes with (6.3)')
out = _runf(['ref/run_kappa.py'])
assert "(True, 'neg'): 690" in out and "(False, 'F'): 127" in out and "('agree', True): 127" in out and "('strict both', True): 127" in out, out[-300:]
print("   the referee's independent code agrees: Lemma F, kappa+ > 1/4p and kappa- > -1/4p strictly, on all 127")
out = _runf(['tdata.py'])
assert 'identities OK' in out
print('   Conjecture T (A) Y-box <=> kappa+, (B) both identities, Z = Y - 4pq G, on all 127')
out = _runf(['family.py', '5', '60'])
assert 'family members checked 121 bad 0' in out and 'BAD' not in out, out[-200:]
print('   Proposition FAM: W ~ F, kappa+ = 1/(2(qM+p)) > 1/4p with binding class E_R, kappa- = 0, for all 121 members with q <= 5, p <= 60')
print('15. Theorem T: Conjecture T, hence no residual class with q >= 2 has a staircase (PROOF_rational.md 3h, PROOF_T.md)')
out = _runf(['conjT/verify_T.py'])
assert 'ALL CHECKS PASSED.' in out, out[-400:]
print("   Gemini's checker: Lemma 1 on 1778 pairs (p, q); Lemmas 2-5, D, D_L and Theorem T on 322 residual and 2056 abstract classes")
out = _runf(['conjT/refcheck.py', 'out.jsonl', _os.path.join(FB, '..', 'classes26.json'), _os.path.join(FB, '..', 'classes32.json')])
_nf = sum(int(l.split()[-1]) for l in out.split('\n') if l.startswith('(') and ', True)' in l)
assert _nf == 127 and 'min_gapR 1/1300' in out, out[-400:]
print("   the referee's checker (own Cremona reduction): D, D_L, every identity and kappa_+ > 1/4p, kappa_- = 0 on all 127 classes with (6.3), per <= 32")

print('16. The converse: exactly CGHMP\'s twelve polygons carry staircases (PROOF_rational.md 3j)')
_tw = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'experiments', 'conj123', 'twelve', 'twelve.py')
with tempfile.TemporaryDirectory() as td:
    out = subprocess.run([sys.executable, _tw], cwd=td, capture_output=True, text=True, check=True).stdout
assert 'reflexive polygons up to AGL(2,Z): 16' in out and 'with a smooth vertex: 13' in out, out[-400:]
assert out.count('equals the true cap_X for ALL t') == 12 and "(L) cap_X <= H_1 on [0,64): holds; (R) c_4 = 4 <= 4: True" in out, out[-400:]
assert 'footnote 9' in out and 'equals the (2.7) values: True' in out and 'RESULT: c_X(z) = (z + 1)/4 on [1, 2]' in out, out[-400:]
print('   16 reflexive polygons, 13 with a smooth vertex; Omega_4 = conv{(0,0),(1,0),(2,2),(0,1)}: cap_X = H_1, c_4 = 4, so c_X = (z+1)/4 on [1,2];')
print('   each of the twelve: the Theorem 1.19 vector has the true capacities for all t (Theorem G), hexagon included')
print('ok: all checks passed')
