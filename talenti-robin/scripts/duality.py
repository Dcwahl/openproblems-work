"""Numerical check of the identity behind Proposition 1: for f >= 0, int u_f = int f psi, psi the Robin torsion function
(both sides equal the Robin form a(u_f, psi)). Checked on a prolate spheroid in R^3 and R^5 with a non-radial source."""
import numpy as np, axi
def check(N, beta, n=40):
    R = lambda th: 1 / np.sqrt(np.cos(th) ** 2 / 1.7 ** 2 + np.sin(th) ** 2)
    f = lambda x, rho: np.exp(-3 * (x - 0.6) ** 2 - rho ** 2) * (1 + np.cos(5 * x))
    m, ib, u = axi.solve(R, N, beta, n, f=f)
    m, ib, psi = axi.solve(R, N, beta, n)
    vu, w = axi.distribution(ib, u, N); vp, _ = axi.distribution(ib, psi, N)
    X = ib.global_coordinates().value; fv = f(X[0], X[1]).ravel()
    lhs = (vu * w).sum(); rhs = (fv * vp * w).sum()
    print('N=%d beta=%g  int u_f = %.10f   int f psi = %.10f   rel diff %.1e' % (N, beta, lhs, rhs, abs(lhs / rhs - 1)))
    return abs(lhs / rhs - 1)
if __name__ == '__main__':
    assert max(check(3, 0.7), check(5, 2.0)) < 1e-8
    print('ok')
