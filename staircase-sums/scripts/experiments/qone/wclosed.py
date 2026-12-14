"""Conjecture W, closed form.  For W(p,j) = (p+j+2; p+j, 2^j, 1^4) (and any j >= 0, p >= 2):
  (a) Func(L) := max{Q(D,e) : (D,e) in Z^{1+n} (NO sign condition), level = L}
      equals 1 + max_k Phi_L(k),  Phi_L(k) = [(k+1)(L-pk)+k]/2 - eps,  eps = 0 if k,L both even else 1/2,
      and this equals H_p(L) for every L >= 0, the max being attained at k = M = floor(L/(2p)).
  (b) the explicit orthant point  k = M, f_a = M (weight-2 coords), e_i balanced around M/2 (weight-1 coords),
      D = (L - (p+j)M + 2jM + s)/2, e_0 = D - M  is in the orthant, has level exactly L and Q = H_p(L).
  (c) orthant points of negative level have Q <= 0.
Checks: (a) against an exhaustive grouped search (capformula.F_unc_grouped, a-priori gap: rigorous region);
        (b),(c) exactly; plus the 1-variable formula vs H_p for many p, L."""
import os, sys, time
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'residual'))
from certify import watchdog
watchdog(2000)
from fractions import Fraction as Fr
from itertools import product
from capformula import F_unc_grouped, apriori_gap, H, Q, invariants

t0 = time.time()


def Phi_max(p, L):
    best, arg = None, None
    for k in range(-3, L // p + 4):           # Phi is concave-ish; the window contains the max (checked below)
        eps = Fr(0) if (k % 2 == 0 and L % 2 == 0) else Fr(1, 2)
        v = Fr((k + 1) * (L - p * k) + k, 2) - eps
        if best is None or v > best:
            best, arg = v, k
    return 1 + best, arg


# 1-variable formula vs H_p; argmax = M; increments monotone so window suffices
bad = 0
for p in range(2, 41):
    for L in range(0, 30 * p):
        F, k = Phi_max(p, L)
        if F != H(p, L) or Phi_max(p, L)[0] != 1 + max(
                Fr((kk + 1) * (L - p * kk) + kk, 2) - (0 if (kk % 2 == 0 and L % 2 == 0) else Fr(1, 2))
                for kk in (L // (2 * p),)):
            bad += 1
print('(a1) 1 + max_k Phi_L(k) == H_p(L), argmax k = floor(L/2p): p=2..40, 0<=L<30p:', 'OK' if bad == 0 else 'FAIL %d' % bad)

# (a) exhaustive unconstrained search vs H_p
bad = 0; n = 0
for p in range(2, 9):
    for j in range(0, 6):
        b, bs = p + j + 2, [p + j] + [2] * j + [1] * 4
        per, vol = invariants(b, bs)
        assert per == 2 * p + 2 and vol == 4 * p
        g = apriori_gap(b, bs)
        for L in range(0, 4 * p + 3):
            n += 1
            if F_unc_grouped(L, b, bs, g) != H(p, L):
                bad += 1
                print('  mismatch', p, j, L)
print('(a2) Func^{W(p,j)}(L) (exhaustive, rigorous ball) == H_p(L): p=2..8, j=0..5, 0<=L<4p+3: %d cases, %s'
      % (n, 'OK' if bad == 0 else 'FAIL %d' % bad))


def orthant_point(p, j, L):
    M = L // (2 * p)
    if M % 2 == 0:
        e = [M // 2] * 4
        if L % 2 == 1:
            e[0] += 1
    else:
        # need s = sum e with L - (p+j)M + s even; e_i in {(M-1)/2, (M+1)/2}
        lo = (M - 1) // 2
        need = (L - (p + j) * M) % 2      # parity of s required
        u = 0 if (4 * lo) % 2 == need else 1
        e = [lo + 1] * u + [lo] * (4 - u)
    s = sum(e)
    num = L - (p + j) * M + 2 * j * M + s
    assert num % 2 == 0
    D = num // 2
    e0 = D - M
    vec = [e0] + [M] * j + e
    return D, vec


bad = 0; n = 0
for p in range(2, 31):
    for j in range(0, 11):
        b, bs = p + j + 2, [p + j] + [2] * j + [1] * 4
        for L in range(0, 16 * p):
            n += 1
            D, e = orthant_point(p, j, L)
            lev = b * D - sum(w * x for w, x in zip(bs, e))
            if not (D >= 0 and min(e) >= 0 and lev == L and Q(D, e) == H(p, L)):
                bad += 1
print('(b) explicit orthant point at level L with Q = H_p(L): p=2..30, j=0..10, 0<=L<16p: %d cases, %s'
      % (n, 'OK' if bad == 0 else 'FAIL %d' % bad))

# (c) orthant points with negative level: Q <= 0 (small exhaustive box)
bad = 0; n = 0
for p in range(2, 7):
    for j in range(0, 3):
        b, bs = p + j + 2, [p + j] + [2] * j + [1] * 4
        R = 7
        for D in range(0, R + 1):
            for e0 in range(0, R + 2):
                for f in product(range(0, R), repeat=j):
                    for e in product(range(0, 5), repeat=4):
                        lev = b * D - (p + j) * e0 - 2 * sum(f) - sum(e)
                        if lev < 0:
                            n += 1
                            if Q(D, [e0] + list(f) + list(e)) > 0:
                                bad += 1
print('(c) orthant points of negative level have Q <= 0: %d points (p=2..6, j=0..2, box), %s'
      % (n, 'OK' if bad == 0 else 'FAIL %d' % bad))
print('[%.1fs]' % (time.time() - t0))
