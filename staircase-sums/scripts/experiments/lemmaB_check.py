"""Check of the mean reciprocity (PROOF.md, Lemma B) and of its constant, int_0^1 F_x = x kappa(x), kappa(x) = 1/4 - (x + 1/x)/12:
    sum_{m=1}^{m_{N+1}-1} C_y(m) = -x sum_{n<=N} C_x(n) + sum_{n<=N} F_x(phi_n) + phi_{N+1} C_x(N) + P(floor x, 0),  y = 1/x, x > 1,
    F_x(phi) = -phi(phi - 1/2) + g psi(phi) + P(g, phi),  g = floor(x + phi).

1. The identity, exactly in Q(sqrt D) (scripts/qd.py) for x = a(7/2), a(43/7), sqrt 2, and at 60 digits (mpmath) for those and pi, e.
2. The integral. On [0, 1 - {x}) (g = a = floor x) and on [1 - {x}, 1) (g = a + 1), F_x is a quadratic polynomial in phi, so
   Simpson's rule on the two pieces is exact.
   (i)  Proof for all real x > 1: treat a and x as independent variables. Then x * (int_0^1 F_x - x kappa(x)) is a polynomial in
        (a, x) of degree <= 6 in a and <= 4 in x. It vanishes exactly on a 10 x 10 grid of rationals, hence identically.
   (ii) Exactly in Q(sqrt D) for the quadratic x, and at 60 digits (mpmath.quad on the two pieces) for all five x.
Lives in scripts/experiments/ and imports qd from scripts/. Part 1 at 60 digits and part 2(ii) for pi, e need mpmath."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fractions import Fraction as Fr
from qd import QD
try:
    import mpmath
except ImportError:
    mpmath = None
HALF = Fr(1, 2)

def parts(x, ix):
    """psi, P, F_x(phi, g) for any number type; ix = 1/x (QD has no reflected division)."""
    psi = lambda f: f * HALF + (f * f - f) * HALF * ix
    P = lambda g, f: Fr((g - 1) * g * (g + 1), 6) * ix - (f * ix + HALF) * Fr(g * (g - 1), 2)
    Fg = lambda f, g: -f * (f - HALF) + g * psi(f) + P(g, f)
    return psi, P, Fg

def integral(x, ix, a):
    """int_0^1 F_x with g = a on [0, b), g = a + 1 on [b, 1), b = 1 - (x - a); Simpson, exact for quadratics."""
    _, _, Fg = parts(x, ix)
    b = 1 - (x - a)
    simpson = lambda lo, hi, g: (hi - lo) * (Fg(lo, g) + 4 * Fg((lo + hi) * HALF, g) + Fg(hi, g)) * Fr(1, 6)
    return simpson(0 * b, b, a) + simpson(b, 0 * b + 1, a + 1)

def kappa_x(x, ix):
    return x * ((x + ix) * Fr(-1, 12) + Fr(1, 4))     # operand order: Fraction - mpf is unsupported

def identity_gap(x, ix, N, frac, floor):
    """lhs - rhs of Lemma B (exact for QD, 60 digits for mpf)."""
    _, P, Fg = parts(x, ix)
    Cx = [0 * x]
    for n in range(1, N + 2): Cx.append(Cx[-1] + frac(n * x) - HALF)
    mN1 = int(floor((N + 1) * x))
    Cy = 0 * x; lhs = 0 * x
    for m in range(1, mN1):
        Cy = Cy + frac(m * ix) - HALF; lhs = lhs + Cy
    rhs = -x * sum(Cx[1:N + 1], 0 * x) + frac((N + 1) * x) * Cx[N] + P(int(floor(x)), 0 * x)
    for n in range(1, N + 1):
        f = frac(n * x); rhs = rhs + Fg(f, int(floor(x + f)))
    return lhs - rhs

NS = (1, 2, 5, 17, 60, 150)
QUAD = [('a(7/2)', 33, Fr(7, 4), Fr(1, 4)), ('a(43/7)', 43 ** 2 - 196, Fr(43, 14), Fr(1, 14)), ('sqrt2', 2, 0, 1)]

if __name__ == '__main__':
    # 2(i): polynomial identity in (a, x)
    grid = [Fr(k, 3) for k in range(1, 11)]                  # 10 values of x (x != 0)
    avals = [Fr(k - 4, 1) + Fr(1, 7) for k in range(10)]    # 10 values of a
    bad = [(A, X) for A in avals for X in grid if X * (integral(X, 1 / X, A) - kappa_x(X, 1 / X)) != 0]
    print('integral, polynomial identity in (a, x) on a 10x10 grid:', 'holds identically' if not bad else 'FAILS at %s' % bad[:3])
    # 1 and 2(ii), exact in Q(sqrt D)
    for name, D, u, v in QUAD:
        QD.D = D; x = QD(u, v); ix = QD(1) / x; a = x.floor()
        gaps = [identity_gap(x, ix, N, lambda t: t.frac(), lambda t: t.floor()) for N in NS]
        ok = all(g.sign() == 0 for g in gaps)
        ig = integral(x, ix, a) - kappa_x(x, ix)
        print('%-8s exact in Q(sqrt %d): identity %s for N in %s; integral - x kappa(x) = %s'
              % (name, D, 'holds' if ok else 'FAILS', NS, repr(ig)))
    if mpmath is None:
        print('mpmath not installed: 60-digit checks skipped'); sys.exit(0)
    from mpmath import mp, mpf, sqrt, floor, pi, e
    mp.dps = 60
    fr = lambda t: t - floor(t)
    for name, x in [('a(7/2)', (7 + sqrt(33)) / 4), ('a(43/7)', (43 + sqrt(43 ** 2 - 196)) / 14), ('sqrt2', sqrt(2)), ('pi', +pi), ('e', +e)]:
        ix = 1 / x; a = int(floor(x)); b = 1 - (x - a)
        _, _, Fg = parts(x, ix)
        idg = max(abs(identity_gap(x, ix, N, fr, floor)) for N in NS)
        quad = mpmath.quad(lambda f: Fg(f, a), [0, b]) + mpmath.quad(lambda f: Fg(f, a + 1), [b, 1])
        print('%-8s 60 digits: identity gap %s; |quad int_0^1 F_x - x kappa(x)| = %s'
              % (name, mpmath.nstr(idg, 3), mpmath.nstr(abs(quad - kappa_x(x, ix)), 3)))
