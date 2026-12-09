"""Self-contained check for zeta-moments-at-zeros/README.md (about two minutes; no data files).
Zeros and zeta values come from python-flint (Arb ball arithmetic).
  1. Erratum 1: the main-term integrand g(L) for sum zeta'(rho)^2, recomputed from the paper's own definitions, and the
     integrated polynomial it implies, (T/2pi)[L^3/6 - 0.53622 L^2 + 3.19755 L - 5.72630]; the printed one differs.
  2. Lemma 1 (PROOF.md): the exact Laplace-transform identity behind Theorem 1, at the first 5800 zeros, for three shifts
     and four values of lambda. The remainder must be the same at every lambda (it is a bounded analytic function).
  3. Theorem 1 in action: for alpha = -0.2 the error E(T) of the conjectured formula tracks the zero sum P(T) of PROOF.md,
     which has size T^0.7, already for T <= 6000.
  4. Lemma 3 (PROOF.md): the same kind of identity for the ratio integral int_1^oo zeta(1/2-it+b)/zeta(1/2+it+g) e^(-lam t) dt,
     b = -0.2, g = 0.05, by quadrature up to t = 2000."""
import sys, os, time, numpy as np, mpmath as mp, flint
from flint import acb, ctx
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scripts'))
from mainterm import coeffs
ctx.prec = 64
t_start = time.time()
zeta = lambda s: complex(acb(s.real, s.imag).zeta())

def primes(K):
    s = np.ones(K + 1, bool); s[:2] = False
    for p in range(2, int(K**0.5) + 1):
        if s[p]: s[p*p::p] = False
    return np.nonzero(s)[0]

def smooth_compare(T, E, P, p, T0s, sig=0.02):
    """Gaussian means in log T (width sig) of E/x^p and P/x^p, x = T/2pi."""
    lT = np.log(T); rows = []
    for T0 in T0s:
        w = np.exp(-((lT - np.log(T0)) / sig) ** 2 / 2); w /= w.sum(); sc = (T0 / 2 / np.pi) ** p
        rows.append(((w * E).sum() / sc, (w * P).sum() / sc))
    return np.array(rows).T

# ---- 1. erratum for sum zeta'(rho)^2 -------------------------------------------------------------------------------
c = coeffs([1, 1]).real                      # integrand g(L) = c0 + c1 L + c2 L^2 + c3 L^3, L = log(t/2pi)
assert np.allclose(c, [-2.52789, 2.12487, -0.03621, 1 / 6], atol=2e-3), c     # the paper's integrand (1000 primes) is right
# (1/2pi) int_0^T g(log(t/2pi)) dt = (T/2pi) [c3 L^3 + (c2 - 3c3) L^2 + (c1 - 2c2 + 6c3) L + (c0 - c1 + 2c2 - 6c3)]
integ = [c[3], c[2] - 3 * c[3], c[1] - 2 * c[2] + 6 * c[3], c[0] - c[1] + 2 * c[2] - 6 * c[3]]
assert np.allclose(integ, [1 / 6, -0.53622, 3.19755, -5.72630], atol=2e-5), integ
print("1. sum zeta'(rho)^2: integrand g(L) = %.6f L^3 %+.6f L^2 %+.6f L %+.6f (agrees with the paper's)" % tuple(c[::-1]))
print("   so the integrated main term is (T/2pi)[L^3/6 %+.5f L^2 %+.5f L %+.5f]; the paper prints -0.52037, +2.95321, -4.65238"
      % tuple(integ[1:]))

Z = flint.acb.zeta_zeros(1, 5800)
gam = np.array([float(z.imag.mid()) for z in Z])
print(f"   [{len(gam)} zeros from flint, up to t = {gam[-1]:.1f}; {time.time() - t_start:.0f} s]")

# ---- 2. Lemma 1 ---------------------------------------------------------------------------------------------------------
def c_alpha(a, K):                           # c_a(k) = sum_{m | k} Lambda(m) m^{-a}
    out = np.zeros(K + 1, complex)
    for p in primes(K):
        m = p
        while m <= K:
            out[m::m] += np.log(p) * m ** (-a); m *= p
    return out
print("2. Lemma 1: F(lam) = sum_{gamma>0} zeta(rho+a) e^{-lam gamma} minus the right side of the identity (should not depend on lam)")
for a in [-0.2, 0.2, 0.1 + 0.3j]:
    a = complex(a); v = np.array([zeta(0.5 + a.real + 1j * (t + a.imag)) for t in gam]); rem = []
    for lam in [0.02, 0.01, 0.006, 0.006 + 0.002j]:
        F = (v * np.exp(-lam * gam)).sum()
        z = -2j * np.pi * (np.exp(1j * lam) - 1); K = int(50 / z.real); k = np.arange(K + 1)
        rhs = ((np.log(1 / (2 * np.pi * lam)) - np.euler_gamma) / (2 * np.pi * lam)
               - np.exp(1j * lam * (0.5 - a)) * (c_alpha(a, K) * np.exp(-k * z)).sum())
        rem.append((F, F - rhs))
    spread = max(abs(r - rem[0][1]) for _, r in rem)
    print(f"   a = {a}: |F| up to {max(abs(f) for f, _ in rem):.0f}; remainder {rem[0][1]:.4f}, the same at all four lam to {spread:.4f}")
    assert spread < 0.03

# ---- 3. Theorem 1 in action, a = -0.2 -------------------------------------------------------------------------------
a = -0.2; x = gam / (2 * np.pi)
v = np.array([zeta(0.5 + a + 1j * t) for t in gam])
C0 = float(mp.zeta(1 + a, derivative=1) / mp.zeta(1 + a)); K1 = float(mp.zeta(1 - a))
E = np.cumsum(v).real - v.real / 2 - (x * (np.log(x) - 1) + C0 * x - K1 * x ** (1 - a) / (1 - a))   # midpoint convention
G = 200; r = 0.5 - a + 1j * gam[:G]; zr = np.array([zeta(s) for s in r])
P = 2 * (zr[None, :] * np.exp(r[None, :] * np.log(x)[:, None]) / r[None, :]).sum(1).real
T0s = np.geomspace(1000, gam[-1] * np.exp(-4 * 0.02), 40)
e, q = smooth_compare(gam, E, P, 0.5 - a, T0s)
corr = np.corrcoef(e, q)[0, 1]; e0, q0 = e - e.mean(), q - q.mean()
print(f"3. a = -0.2, T in [1000, 6000], smoothed in log T: corr(E, P) = {corr:.3f}; "
      f"RMS of E/x^0.7 = {np.sqrt(np.mean(e0**2)):.4f}, of (E-P)/x^0.7 = {np.sqrt(np.mean((e0 - q0)**2)):.4f} (constants removed)")
assert corr > 0.85 and np.sqrt(np.mean((e0 - q0)**2)) < 0.6 * np.sqrt(np.mean(e0**2))

# ---- 4. Lemma 3, the ratio integral -----------------------------------------------------------------------------------
b, g, h, Tmax = -0.2, 0.05, 0.025, 2000.0
t = 1 + h * np.arange(int((Tmax - 1) / h) + 1)
f = np.array([zeta(0.5 + b - 1j * s) / zeta(0.5 + g + 1j * s) for s in t])
mu = np.ones(20001, int); sv = np.ones(20001, bool); sv[:2] = False; mu[0] = 0
for p in range(2, 20001):
    if sv[p]: sv[2*p::p] = False; mu[p::p] *= -1; mu[p*p::p*p] = 0
print(f"4. Lemma 3: L(lam) = int_1^oo zeta(1/2-it+b)/zeta(1/2+it+g) e^(-lam t) dt minus the right side (b = {b}, g = {g})")
rem = []
for lam in [0.04, 0.025, 0.018, 0.018 + 0.004j]:
    y = f * np.exp(-lam * t); L = h * (y.sum() - (y[0] + y[-1]) / 2)
    zp = 2j * np.pi * (np.exp(-1j * lam) - 1); K = int(50 / zp.real)
    B = np.zeros(K + 1)
    for dd in np.nonzero(mu[:K + 1])[0]: B[dd::dd] += mu[dd] * dd ** (-b - g)
    rhs = 2 * np.pi * np.exp(1j * lam * (b - 0.5)) * (B * np.exp(-np.arange(K + 1) * zp)).sum()
    rem.append((L, L - rhs))
spread = max(abs(r_ - rem[0][1]) for _, r_ in rem)
print("   L(lam) = " + ", ".join(f"{l:.3f}" for l, _ in rem) + f"; remainder {rem[0][1]:.4f}, the same at all four lam to {spread:.4f}")
assert spread < 0.03
print(f"all checks passed ({time.time() - t_start:.0f} s)")
