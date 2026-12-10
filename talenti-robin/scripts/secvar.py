"""Second variation at the ball of Phi_s(Omega) = int_0^s psi_Omega^* (psi = Robin torsion function), R = 1, b = beta.
Perturbation r = 1 + eps Y_k + eps^2 g, volume kept equal to |B_1|, Y_k a degree-k spherical harmonic with spherical mean of Y_k^2 equal to 1.
Formal expansion: Phi_s(Omega_eps) - Phi_s(B_1) = eps^2 |B_r| E(r) + O(eps^3) for s = |B_r|, r < 1 fixed, with
    E(r) = c0 + (A^2 N^2 / 2) r^(2k-2),   A = (1+b)/(N(k+b)),   c0 = -Q/(N b),
    Q = k(1+b)(b-N+1)/(k+b) + (N - 1 + b(N-2) + k(k+N-2))/2.
for k >= 2, c0 is also the second-order change of max psi (for k = 1 the maximiser shifts and the change is 0), and P(r) = d(s E)/ds = c0 + (A^2 N^2/2) r^(2k-2) (N+2k-2)/N is the
second-order change of psi^*(s) (pointwise rearrangement).
usage: secvar.py            -> symbolic sign check
       secvar.py N beta n   -> finite-element check of the formula (k = 2)"""
import sys
import numpy as np
def formulas(N, k, b):
    A = (1 + b) / (N * (k + b)); Q = k * (1 + b) * (b - N + 1) / (k + b) + (N - 1 + b * (N - 2) + k * (k + N - 2)) / 2
    c0 = -Q / (N * b)
    E = lambda r: c0 + 0.5 * A * A * N * N * r ** (2 * k - 2)
    P = lambda r: c0 + 0.5 * A * A * N * N * r ** (2 * k - 2) * (N + 2 * k - 2) / N
    return c0, E, P
def symbolic():
    import sympy as sp
    N, k, b, r = sp.symbols('N k b r', positive=True)
    A = (1 + b) / (N * (k + b)); Q = k * (1 + b) * (b - N + 1) / (k + b) + (N - 1 + b * (N - 2) + k * (k + N - 2)) / 2
    c0 = -Q / (N * b)
    n, j = sp.symbols('n j', nonnegative=True)
    for name, expr in (('E(1)', c0 + A**2 * N**2 / 2), ('P(1)', c0 + A**2 * N**2 / 2 * (N + 2 * k - 2) / N)):
        num, den = sp.fraction(sp.factor(sp.together(expr)))
        print(name, '=', sp.factor(num), '/', sp.factor(den))
        # with N = 2 + n, k = 2 + j (n, j >= 0) every coefficient of -num/(k-1) is >= 0, and den > 0
        q = sp.expand(sp.cancel(-num / (k - 1)).subs({N: 2 + n, k: 2 + j}))
        neg = [t for t in q.as_ordered_terms() if t.as_coeff_Mul()[0] < 0]
        assert not neg and q != 0, neg
        print('  ', name, '< 0 for all N >= 2, k >= 2, beta > 0  (all', len(q.as_ordered_terms()), 'coefficients positive)')
    # E and P increase in r, so E(r) <= E(1) < 0 and P(r) <= P(1) < 0 for r < 1; k = 1 (translations) gives E = P = 0
    assert sp.simplify((c0 + A**2 * N**2 / 2).subs(k, 1)) == 0
    print('   k = 1 (translation): E = 0 identically')
def fem_check(N, beta, n, k=2):
    import axi
    from scipy.special import gamma
    from scipy.integrate import quad
    def Phi(ib, psi, s):
        v, w = axi.distribution(ib, psi, N); o = np.argsort(-v); v = v[o]; w = w[o]; cw = np.cumsum(w)
        i = np.searchsorted(cw, s); return (v[:i] * w[:i]).sum() + v[i] * (s - (cw[i - 1] if i else 0))
    wN = np.pi ** (N / 2) / gamma(N / 2 + 1)
    c = np.sqrt((N + 2) / (2 * N - 2)); Y = lambda th: c * (N * np.cos(th) ** 2 - 1)   # zonal, mean of Y^2 = 1
    sw = lambda th: np.sin(th) ** (N - 2)
    avg = lambda f: quad(lambda t: f(t) * sw(t), 0, np.pi)[0] / quad(sw, 0, np.pi)[0]
    assert abs(avg(lambda t: Y(t) ** 2) - 1) < 1e-10
    c0, E, P = formulas(N, k, beta)
    m0, ib0, p0 = axi.solve(lambda th: np.ones_like(th), N, beta, n)
    worst = 0
    for eps in (0.02, 0.04):
        lam = avg(lambda t: (1 + eps * Y(t)) ** N) ** (-1 / N)      # exact volume |B_1|
        m1, ib1, p1 = axi.solve(lambda th: lam * (1 + eps * Y(th)), N, beta, n)
        for r in (0.3, 0.6, 0.85):
            s = wN * r ** N; d = (Phi(ib1, p1, s) - Phi(ib0, p0, s)) / (eps**2 * s)
            print('N=%d beta=%g eps=%.2f r=%.2f  FEM %+.5f  formula E(r) %+.5f' % (N, beta, eps, r, d, E(r)))
            worst = max(worst, abs(d / E(r) - 1))
        d = (p1.max() - p0.max()) / eps**2
        print('N=%d beta=%g eps=%.2f max psi   FEM %+.5f  formula c0   %+.5f' % (N, beta, eps, d, c0))
        worst = max(worst, abs(d / c0 - 1))
    return worst
if __name__ == '__main__':
    if len(sys.argv) == 1:
        symbolic()
    else:
        w = fem_check(int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]))
        print('largest relative deviation %.3f' % w); assert w < 0.03
