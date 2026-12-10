"""The information used in Alvino-Nitsch-Trombetti (CPAM 2023) for f = 1 -- inequality (3.2),
   gamma_N mu^alpha <= -mu' + J,  J >= 0,  alpha = 1 - 2/N,
together with Lemma 3.3, int_0^oo t J dt = |Omega| / (2 beta^2), and mu = |Omega| on [0, u_m] --
does not bound max u by max v when N >= 3.

Exhibited profile (R = 1, |Omega| = |B_1|): natural decay (J = 0) from t = 0 to t_a, then a hold at mu_a = mu(t_a)
with J = gamma mu_a^alpha, which spends the whole budget, then natural decay to 0. It ends at T = h + 1/(2N); the ball's
profile ends at v_m + 1/(2N), v_m = 1/(N beta). So the relaxed profile outlives the ball iff h > v_m, i.e.
    v_m ((M/m_a)^((N-2)/2) - 1) > 2 t_a,   m = mu^(2/N),  M = |B_1|^(2/N),
which holds for small m_a when N >= 3 and never when N = 2."""
import numpy as np
from scipy.special import gamma as G
def profile(N, beta, frac):
    """frac = m_a / M in (0, 1]: returns (h, v_m, end time of relaxed profile, end time of ball)"""
    wN = np.pi ** (N / 2) / G(N / 2 + 1); V = wN; M = V ** (2 / N); gam = N * N * wN ** (2 / N); c0 = 2 * gam / N
    al = 1 - 2 / N; C = V / (2 * beta * beta); vm = 1 / (N * beta)
    assert abs(gam * V ** al * vm * vm / 2 - C) < 1e-12 * C       # the ball spends exactly the budget on [0, v_m]
    ma = frac * M; ta = (M - ma) / c0; mua = ma ** (N / 2)
    h = np.sqrt(ta * ta + 2 * C / (gam * mua ** al)) - ta
    return h, vm, h + M / c0, vm + M / c0
if __name__ == '__main__':
    print('N  beta   m_a/M   hold h    v_m    relaxed end   ball end')
    for N in (2, 3, 4, 6):
        for beta in (0.5, 1.0, 4.0):
            for frac in (0.5, 0.1, 0.01):
                h, vm, Te, Tb = profile(N, beta, frac)
                print('%d  %4.1f  %5.2f  %8.4f  %7.4f  %10.4f  %9.4f  %s' % (N, beta, frac, h, vm, Te, Tb, 'OUTLIVES BALL' if Te > Tb * (1 + 1e-12) else ''))
        if N == 2:
            assert all(profile(2, b, f)[2] <= profile(2, b, f)[3] * (1 + 1e-12) for b in (0.1, 1, 10) for f in np.linspace(0.01, 1, 50))
    assert profile(3, 1.0, 0.01)[2] > profile(3, 1.0, 0.01)[3]
    print('ok: in N = 2 no such profile outlives the ball; in N >= 3 one does')
