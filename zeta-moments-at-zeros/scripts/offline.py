"""zeta(1/2 + a + i t) for complex shift a and many t, by analytically continuing the Riemann-Siegel formula in tau = t - i a.
zeta(1/2+i tau) = sum_{n<=N} n^{-1/2-i tau} + e^{-2i theta(tau)} sum_{n<=N} n^{-1/2+i tau} + e^{-i theta(tau)} R(tau),
R(tau) = (-1)^{N-1} (tau/2pi)^{-1/4} sum_k C_k(p) (2pi/tau)^{k/2},  p = sqrt(tau/2pi) - N,  N = floor(sqrt(Re tau/2pi)).
theta(tau) = theta(t') + sum_j theta^{(j)}(t') (-i a_r)^j / j!  with t' = t + Im a, a_r = Re a (Taylor about the real point)."""
import numpy as np, sys
from math import pi, factorial
sys.path.insert(0, '.')
from rsjet import theta_jet, C

def zeta_shift(t, a, chunk_terms=64):
    t = np.asarray(t, dtype=np.float64) + a.imag; ar = a.real
    N = np.floor(np.sqrt(t / (2 * pi))).astype(np.int64)
    th, th1, th2, th3 = theta_jet(t)
    tau = t - 1j * ar
    dth = th1 * (-1j * ar) + th2 * (-1j * ar)**2 / 2 + th3 * (-1j * ar)**3 / 6
    thm = np.mod(th, 2 * pi)
    S1 = np.zeros(t.size, complex); S2 = np.zeros(t.size, complex)
    nmax = int(N.max())
    for n0 in range(1, nmax + 1, chunk_terms):
        n = np.arange(n0, min(n0 + chunk_terms, nmax + 1))[:, None].astype(np.float64)
        mask = n <= N[None, :]; ln = np.log(n)
        ph = np.mod(t[None, :] * ln, 2 * pi)
        e = np.exp(-1j * ph)
        S1 += np.where(mask, n**(-0.5 - ar) * e, 0).sum(0)          # n^{-1/2-a_r-it}
        S2 += np.where(mask, n**(-0.5 + ar) * np.conj(e), 0).sum(0)  # n^{-1/2+a_r+it}
    chi = np.exp(-2j * (thm + dth))
    u = np.sqrt(tau / (2 * pi)); p = u - N; ia = 1 / u
    c0, c1, c2, c3 = C(p)
    sign = np.where(N % 2 == 1, 1.0, -1.0)
    R = sign * np.sqrt(ia) * (c0 + c1 * ia + c2 * ia**2 + c3 * ia**3)
    return S1 + chi * S2 + np.exp(-1j * (thm + dth)) * R

if __name__ == '__main__':
    import flint
    from flint import acb, arb, ctx
    ctx.prec = 80
    rng = np.random.default_rng(3)
    ts = np.concatenate([[1000.5, 5000.25], rng.uniform(2000, 1.1e6, 40)])
    for a in [0.2, -0.2, 0.1 + 0.3j, -0.15 - 0.7j, 0.25]:
        z = zeta_shift(ts, complex(a))
        worst = 0
        for i, t in enumerate(ts):
            ref = complex(acb(0.5 + complex(a).real, float(t) + complex(a).imag).zeta())
            worst = max(worst, abs(z[i] - ref) / abs(ref))
        print(f"a = {a}: max rel err over {len(ts)} heights = {worst:.2e}")
