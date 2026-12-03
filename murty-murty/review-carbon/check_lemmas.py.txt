"""Finite sanity checks for the lemmas of ../upper-bound.md (not part of the proof).

Lemma 1 (Selberg weights): |rho_m|<=1, rho_1=1, the formula y_k^(d) = mu(k) S_k/(phi(k) G), and
           Q_d <= (d/phi(d))/G(xi), G(xi) >= log xi  -- exact rational arithmetic.
Lemma 2 (harmonic sums in progressions): |sum - log(X2/X1)/q| <= 1/X1.
Lemma 3 (remainder): Fourier expansion of R(d), the per-(m,q) bound V_{m,q} <= 4*4^w(m)(l'+1)^2/B1,
           sum|beta|^2 <= Xi/B1, and the large sieve bound for blocks of d.
Box inequality: Y_d <= sum_b Lambda^+(db+1)/b and Y_d <= l' Q_d + E1 + R(d) (pointwise in d).
"""
from fractions import Fraction as Fr
from math import log, gcd, pi, cos, sin, isqrt
import cmath, random, itertools

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def mu(n):
    f = factor(n); return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)
def phi(n):
    r = n
    for p in factor(n): r = r // p * (p - 1)
    return r
def omega(n): return len(factor(n))
def isprime(n): return n > 1 and all(n % p for p in range(2, isqrt(n) + 1))

def G(y, cop=1):
    return sum((Fr(1, phi(n)) for n in range(1, int(y) + 1) if mu(n) != 0 and gcd(n, cop) == 1), Fr(0))

def selberg(xi):
    Gx = G(xi); rho = {}
    for m in range(1, int(xi) + 1):
        if mu(m) != 0:
            rho[m] = mu(m) * Fr(m, phi(m)) * G(Fr(xi) / m, m) / Gx
    return rho, Gx

# ---------- Lemma 1 ----------
for xi in [2, 3, 5, 7.5, 10, 20, 31]:
    rho, Gx = selberg(xi)
    assert rho[1] == 1 and all(abs(r) <= 1 for r in rho.values())
    assert Gx >= log(xi) - 1e-12
    for d in range(1, 121):
        Q = Fr(0)
        for m1, r1 in rho.items():
            if gcd(m1, d) != 1: continue
            for m2, r2 in rho.items():
                if gcd(m2, d) != 1: continue
                Q += r1 * r2 * Fr(gcd(m1, m2), m1 * m2)
        assert Q <= Fr(d, phi(d)) / Gx, (xi, d)
        assert Q >= 0
        # y_k^(d) formula
        for k in rho:
            if gcd(k, d) != 1: continue
            y = sum((rho[m] / m for m in rho if m % k == 0 and gcd(m, d) == 1), Fr(0))
            S = sum((Fr(1, phi(u)) for u in range(1, d + 1) if d % u == 0 and mu(u) != 0 and k * u <= xi), Fr(0))
            assert y == mu(k) * S / (phi(k) * Gx), (xi, d, k)
print("Lemma 1 checks passed")

# ---------- Lemma 2 ----------
random.seed(1)
for _ in range(3000):
    X1 = random.uniform(0.05, 60); X2 = X1 * random.uniform(1.0001, 50); q = random.randint(1, 80); t = random.randint(0, q - 1)
    c0 = int(X1) - 2
    s = sum(1 / c for c in range(max(c0, 1), int(X2) + 2) if X1 <= c < X2 and c % q == t)
    assert abs(s - log(X2 / X1) / q) <= 1 / X1 + 1e-12
print("Lemma 2 checks passed")

# ---------- Lemma 3 and the pointwise box inequality ----------
def e(x): return cmath.exp(2j * pi * x)
def lemma3(B1, B2, xi, dlo, N):
    rho, Gx = selberg(xi); rho = {m: float(r) for m, r in rho.items()}; Gx = float(Gx)
    lam = {}
    for m1, r1 in rho.items():
        for m2, r2 in rho.items():
            m = m1 * m2 // gcd(m1, m2); lam[m] = lam.get(m, 0.0) + r1 * r2
    I = list(range(B1, B2)); lp = log(B2 / B1)
    ell_m = {m: sum(1 / b for b in I if gcd(b, m) == 1) for m in lam}
    def f(m, d): return sum(1 / b for b in I if (d * b + 1) % m == 0)
    def r(m, d): return f(m, d) - (ell_m[m] / phi(m) if gcd(d, m) == 1 else 0.0)
    def R(d): return sum(l * r(m, d) for m, l in lam.items())
    # Fourier coefficients beta(c/q) and the per-(m,q) bound
    beta = {}
    for m, l in lam.items():
        for q in range(2, m + 1):
            if m % q: continue
            F = {t: sum(1 / b for b in I if gcd(b, m) == 1 and b % q == t) for t in range(q) if gcd(t, q) == 1}
            Fbar = ell_m[m] / phi(q)
            assert abs(sum(F.values()) - ell_m[m]) < 1e-12
            V = sum((F[t] - Fbar) ** 2 for t in F)
            assert V <= 4 * 4 ** omega(m) * (lp + 1) ** 2 / B1 + 1e-12, (m, q, V)
            for c in range(1, q):
                if gcd(c, q) != 1: continue
                rhat = sum((F[t] - Fbar) * e(c * pow(t, -1, q) / q) for t in F) / m
                beta[(q, c)] = beta.get((q, c), 0) + l * rhat
    def P(k): return sum(3 ** 0 * k ** omega(n) / n for n in range(1, int(xi * xi) + 1) if mu(n) != 0)
    Xi = 4 * (lp + 1) ** 2 * P(3) * P(12) * P(36)
    S2 = sum(abs(v) ** 2 for v in beta.values())
    assert S2 <= Xi / B1
    tot = 0.0; maxdev = 0.0
    for d in range(dlo, dlo + N):
        Rd = R(d)
        Rf = sum(v * e(c * d / q) for (q, c), v in beta.items())
        maxdev = max(maxdev, abs(Rd - Rf))
        tot += Rd * Rd
        # pointwise box inequality
        Y = sum(1 / b for b in I if isprime(d * b + 1))
        Lp = sum(1 / b * sum(rr for mm, rr in rho.items() if (d * b + 1) % mm == 0) ** 2 for b in I)
        Qd = sum(r1 * r2 * gcd(m1, m2) / (m1 * m2) for m1, r1 in rho.items() for m2, r2 in rho.items()
                 if gcd(m1 * m2, d) == 1)
        E1 = sum(abs(l) * 2 ** omega(m) / (phi(m) * B1) for m, l in lam.items())
        if d * B1 + 1 > xi:
            assert Y <= Lp + 1e-12
        assert Lp <= lp * Qd + E1 + Rd + 1e-9
        assert Qd <= d / phi(d) / Gx + 1e-12
    Q = int(xi * xi)
    assert maxdev < 1e-12, maxdev
    assert tot <= (pi * N + Q * Q) * S2 + 1e-9
    return maxdev, tot, (pi * N + Q * Q) * S2, S2, Xi / B1

for (B1, B2, xi, dlo, N) in [(5, 40, 3, 50, 60), (10, 30, 4.5, 200, 50), (3, 100, 5, 30, 40), (20, 25, 6, 400, 30)]:
    print("Lemma 3", (B1, B2, xi, dlo, N), "-> maxdev %.1e, sum|R|^2 %.4f <= LS %.4f ; sum|beta|^2 %.4f <= Xi/B1 %.1f" % lemma3(B1, B2, xi, dlo, N))
print("ALL CHECKS PASSED")
