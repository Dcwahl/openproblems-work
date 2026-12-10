"""Exact radial cases in R^N: (a) the spherical shell a < |x| < 1, (b) a union of two disjoint balls of radii 1 and x.
Compares the distribution function mu(t) = |{psi > t}| and H(t) = int (psi - t)_+ with the ball of equal volume.
Pointwise comparison (OP1 for f = 1) is mu_Omega <= mu_ball; Proposition 1's condition is H_Omega <= H_ball."""
import numpy as np
from scipy.optimize import brentq
from scipy.special import gamma
def shell_psi(N, a, beta):
    g = (lambda r: r ** (2 - N)) if N > 2 else np.log
    dg = (lambda r: (2 - N) * r ** (1 - N)) if N > 2 else (lambda r: 1 / r)
    M = np.array([[beta, dg(1) + beta * g(1)], [beta, -dg(a) + beta * g(a)]])   # outer: psi'+beta psi=0; inner: -psi'+beta psi=0
    rhs = np.array([1 / N + beta / (2 * N), -a / N + beta * a * a / (2 * N)])
    C1, C2 = np.linalg.solve(M, rhs)
    psi = lambda r: -r * r / (2 * N) + C1 + C2 * g(r)
    dpsi = lambda r: -r / N + C2 * dg(r)
    return psi, dpsi
def ball_mu_H(R, N, beta, t):
    rho = np.sqrt(np.clip(R * R + 2 * R / beta - 2 * N * t, 0, R * R)); c = R * R / (2 * N) + R / (N * beta) - t
    return rho ** N, c * rho ** N / N - rho ** (N + 2) / (2 * N * (N + 2))          # mu / omega_N, H / (N omega_N)
def shell_case(N, a, beta, nt=300):
    psi, dpsi = shell_psi(N, a, beta)
    rs = brentq(dpsi, a, 1) if dpsi(a) > 0 > dpsi(1) else (a if dpsi(a) <= 0 else 1.0)
    pmax, pmin = psi(rs), min(psi(a), psi(1.0)); R = (1 - a ** N) ** (1 / N)
    wm = wh = -1.0
    for t in np.linspace(pmin, pmax, nt + 2)[1:-1]:
        r2 = brentq(lambda r: psi(r) - t, rs, 1) if psi(1.0) < t else 1.0
        r1 = brentq(lambda r: psi(r) - t, a, rs) if (rs > a and psi(a) < t) else a
        mu = r2 ** N - r1 ** N
        from scipy.integrate import quad
        H = quad(lambda r: (psi(r) - t) * r ** (N - 1), r1, r2, epsabs=1e-14)[0]
        mB, HB = ball_mu_H(R, N, beta, t)
        wm = max(wm, mu / mB - 1); wh = max(wh, H / HB - 1)
    return wm, wh, pmax / (R * R / (2 * N) + R / (N * beta)) - 1
def balls_case(N, x, beta, nt=300):
    R = (1 + x ** N) ** (1 / N); top = 1 / (2 * N) + 1 / (N * beta)
    wm = wh = -1.0
    for t in np.linspace(0, top, nt + 2)[1:-1]:
        m1, h1 = ball_mu_H(1.0, N, beta, t); m2, h2 = ball_mu_H(x, N, beta, t); mB, HB = ball_mu_H(R, N, beta, t)
        wm = max(wm, (m1 + m2) / mB - 1); wh = max(wh, (h1 + h2) / HB - 1)
    return wm, wh
if __name__ == '__main__':
    tol = 1e-9; bad = 0
    for N in (2, 3, 4, 6, 10):
        W = []; V = []
        for beta in np.geomspace(0.03, 30, 9):
            for a in (0.01, 0.1, 0.3, 0.6):
                W.append(shell_case(N, a, beta) + (a, beta))
            for x in (0.1, 0.4, 0.7, 1.0):
                V.append(balls_case(N, x, beta) + (x, beta))
        wm = max(W, key=lambda r: r[0]); wh = max(W, key=lambda r: r[1]); vm = max(V, key=lambda r: r[0]); vh = max(V, key=lambda r: r[1])
        print('N=%2d shells: max(mu_O/mu_B - 1) = %+.2e, max(H_O/H_B - 1) = %+.2e | two balls: %+.2e, %+.2e' % (N, wm[0], wh[1], vm[0], vh[1]))
        bad += sum(r[0] > tol or r[1] > tol for r in W + V)
    assert bad == 0
    print('ok: pointwise comparison and Proposition 1 condition hold in all exact cases tested')
