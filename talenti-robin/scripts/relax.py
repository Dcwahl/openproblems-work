"""Remark 3: the information ANT's proof uses for f = 1 does not bound max u by max v when N >= 3.

For mu(t) = |{u > t}| and J(t) = beta^-1 int_{x in dOmega, u(x) > t} u^-1 dH^{N-1}, ANT (CPAM 2023, Section 3) use
  (3.2)  gamma_N mu^al <= -mu' + J,   al = 1 - 2/N,   gamma_N = N^2 omega_N^(2/N),
  (3.11) int_0^oo t J dt = |Omega| / (2 beta^2),
and the definition of J gives
  (J1) J >= 0 is non-increasing,
  (J2) int_0^oo J dt = |dOmega| / beta >= |dOmega^#| / beta   (isoperimetric inequality),
  (J3) J(0) = beta^-1 int_dOmega u^-1 >= |dOmega|^2 / |Omega|  (Cauchy-Schwarz and beta int_dOmega u = |Omega|).
N = 2: (3.2) and (3.11) alone force the end time T <= T_ball = max v (bathtub argument, README Section 3);
        checked here on random profiles.
N >= 3: the profile below satisfies (3.2), (3.11), (J1)-(J3) and ends after T_ball once mu_a is small.
Profile (R = 1, |Omega| = |B_1|): J = J0 = K/u0 on [0, u0) with K = |dB_1|/beta; J = c_a = gamma mu_a^al on
[u0, t_a + h); J = 0 afterwards. mu = |B_1| on [0, u0], natural decay (-mu' = gamma mu^al) on [u0, t_a] down to
mu_a, constant on [t_a, t_a + h], natural decay to 0 afterwards. h is fixed by (3.11)."""
import numpy as np
from scipy.special import gamma as G
def consts(N, beta):
    wN = np.pi ** (N / 2) / G(N / 2 + 1); V = wN; M = V ** (2 / N); gam = N * N * wN ** (2 / N)
    c0 = 2 * gam / N                      # m = mu^(2/N) falls at rate c0 under natural decay
    vm = 1 / (N * beta); Tball = vm + M / c0; C = V / (2 * beta * beta)
    assert abs(gam * V ** (1 - 2 / N) * vm * vm / 2 - C) < 1e-12 * C   # the ball spends the budget on [0, v_m]
    return wN, V, M, gam, c0, vm, Tball, C
def profile(N, beta, frac, u0=1e-6):
    """frac = m_a / M. Returns (end time, T_ball, checks dict) or None if the hold length h would be negative."""
    wN, V, M, gam, c0, vm, Tball, C = consts(N, beta); al = 1 - 2 / N
    K = N * wN / beta; J0 = K / u0
    ma = frac * M; mua = ma ** (N / 2); ca = gam * mua ** al
    ta = u0 + (M - ma) / c0
    X2 = u0 * u0 + 2 * (C - J0 * u0 * u0 / 2) / ca
    if X2 < ta * ta: return None
    X = np.sqrt(X2); h = X - ta; T = X + ma / c0
    intJ = K + ca * (X - u0); intTJ = J0 * u0 * u0 / 2 + ca * (X * X - u0 * u0) / 2
    chk = {'(3.11)': abs(intTJ - C) <= 1e-9 * C,
           '(3.2) on [0,u0]': J0 >= gam * V ** al,
           '(J1)': J0 >= ca >= 0,
           '(J2)': intJ >= N * wN / beta,
           '(J3)': J0 >= (beta * intJ) ** 2 / V}
    return T, Tball, chk
def latest_end_N2(beta, J):
    """N = 2: for a step function J >= 0 on a grid (rescaled to satisfy (3.11)), the slowest decay allowed by (3.2) is
    -mu' = max(0, 4 pi - J); return its end time and T_ball."""
    wN, V, M, gam, c0, vm, Tball, C = consts(2, beta)
    dt = 4 * Tball / len(J); t = (np.arange(len(J)) + 0.5) * dt
    J = J * C / np.sum(t * J * dt)
    rate = np.maximum(0.0, gam - J); cum = np.cumsum(rate * dt)
    k = np.searchsorted(cum, V)
    T = np.inf if k >= len(J) else (k + (V - (cum[k - 1] if k else 0)) / (rate[k] * dt)) * dt
    return T, Tball
if __name__ == '__main__':
    print('N  beta   m_a/M   profile end   ball end   all constraints')
    for N in (2, 3, 4, 6, 10):
        for beta in (0.5, 1.0, 4.0):
            for frac in (0.5, 0.1, 0.01):
                r = profile(N, beta, frac)
                if r is None: print('%2d  %4.1f  %5.2f   (hold length would be negative)' % (N, beta, frac)); continue
                T, Tb, chk = r
                print('%2d  %4.1f  %5.2f  %11.4f  %9.4f   %s %s' % (N, beta, frac, T, Tb, all(chk.values()), 'OUTLIVES BALL' if T > Tb * (1 + 1e-9) else ''))
                assert all(chk.values()), chk
    assert profile(3, 1.0, 0.01)[0] > profile(3, 1.0, 0.01)[1]
    assert all(profile(2, b, f) is None or profile(2, b, f)[0] <= profile(2, b, f)[1] * (1 + 1e-9) for b in (0.1, 1, 10) for f in np.linspace(0.01, 1, 50))
    rng = np.random.default_rng(1); worst = 0
    for trial in range(2000):
        beta = 10 ** rng.uniform(-1.5, 1.5); n = 4000
        J = np.zeros(n); k = rng.integers(1, 6)
        for _ in range(k):
            a, b = sorted(rng.integers(0, n, 2)); J[a:b + 1] += rng.exponential() * 10 ** rng.uniform(-1, 2)
        T, Tb = latest_end_N2(beta, J); worst = max(worst, T / Tb)
    print('N = 2, 2000 random boundary terms J (any shape, rescaled to satisfy (3.11)): max end time / T_ball = %.4f' % worst)
    assert worst <= 1 + 2e-3
    print('ok: N = 2 profiles never outlive the ball; for N >= 3 the profile satisfies (3.2), (3.11), (J1)-(J3) and outlives it')
