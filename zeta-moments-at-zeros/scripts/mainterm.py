"""Main term of Hughes--Pearce-Crump Conjecture 1.1 (arXiv:2509.07792) for sum_{0<gamma<=T} prod_j zeta^{(n_j)}(rho).

Conjecture: sum_gamma prod_j zeta(rho+alpha_j) = (1/2pi) int_1^T d/d delta [ Z_{alpha;delta} + sum_j (t/2pi)^{-alpha_j-delta} Z_{alpha^(j); -alpha_j} ]_{delta=0} dt
            + (T/2pi) log(T/2pi) + O(T^{1/2+eps}),
alpha^(j) = alpha with alpha_j replaced by -delta;  Z_{a;d} = prod_j zeta(1+a_j+d)/zeta(1+a_j) * A_a(d),
A_a(d) = prod_p [1 + sum_m (-1)^m sum_{|J|=m} p^{-(m+(m-1)d+sum_J a_j)}] / prod_j (1-p^{-1-a_j})
       = prod_p [y - 1 + prod_j(1 - x_j y)] / [y prod_j (1-x_j)],   x_j = p^{-1-a_j}, y = p^{-d}.
Derivative moments: coefficient of prod alpha_j^{n_j} times prod n_j!; the (T/2pi)log term drops out when some n_j >= 1.
With L = log(t/2pi) the integrand is a polynomial g(L) = sum_m c_m L^m; we return c_m.
Taylor coefficients are extracted with Cauchy integrals (FFT) on a torus |alpha_j| = r_j, |delta| = r_d with distinct radii,
so that the individual terms' poles (alpha_i = alpha_j, alpha_j = -delta) avoid the torus; their sum is holomorphic."""
import numpy as np, mpmath as mp, itertools
from math import factorial

mp.mp.dps = 30
_NS = 45
_stj = [float(mp.stieltjes(n)) for n in range(_NS)]
def zeta1(z):           # zeta(1+z) = 1/z + sum_n (-1)^n gamma_n z^n / n!
    s = np.zeros_like(z)
    for n in reversed(range(_NS)): s = s * z + (-1)**n * _stj[n] / factorial(n)
    return 1 / z + s
_z2 = [float(mp.zeta(2, derivative=n)) / factorial(n) for n in range(60)]
def zeta2(z):           # zeta(2+z), Taylor about 2 (radius 1)
    s = np.zeros_like(z)
    for c in reversed(_z2): s = s * z + c
    return s
def primes_upto(P):
    s = np.ones(P + 1, bool); s[:2] = False
    for i in range(2, int(P**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0].astype(np.float64)
PR = primes_upto(20000)

def logA(a, d, chunk=64):
    """log A_a(d); a: list of k arrays, d: array (same shape). Euler product over p <= 20000 with the p^-2 part
    replaced by exact zeta(2+.) ratios (remaining product converges like p^-3)."""
    k = len(a); out = np.zeros(d.shape, complex)
    pairs = list(itertools.combinations(range(k), 2))
    for i, j in pairs:
        out += np.log(zeta2(a[i] + a[j])) - np.log(zeta2(a[i] + a[j] + d))
    lp = np.log(PR)
    for c0 in range(0, len(PR), chunk):
        l = lp[c0:c0 + chunk][:, None]
        x = [np.exp(-(1 + ai.ravel()[None, :]) * l) for ai in a]
        y = np.exp(-d.ravel()[None, :] * l)
        prod_xy = np.ones_like(y); prod_x = np.ones_like(y)
        for xi in x: prod_xy = prod_xy * (1 - xi * y); prod_x = prod_x * (1 - xi)
        f = np.log((y - 1 + prod_xy) / (y * prod_x))
        for i, j in pairs:
            q = np.exp(-(2 + (a[i] + a[j]).ravel()[None, :]) * l)
            f -= np.log(1 - q * y) - np.log(1 - q)
        out += f.sum(0).reshape(d.shape)
    return out

def Zfun(a, d):
    r = np.exp(logA(a, d))
    for ai in a: r = r * zeta1(ai + d) / zeta1(ai)
    return r

def coeffs(n, K=16, radii=None, rd=None, mmax=None):
    """c_m, m = 0..mmax, of g(L) for the moment sum prod_j zeta^{(n_j)}(rho)."""
    k = len(n)
    radii = radii or [0.10 + 0.045 * j for j in range(k)]
    rd = rd or 0.05
    mmax = mmax if mmax is not None else sum(n) + 1
    w = np.exp(2j * np.pi * np.arange(K) / K)
    grids = np.meshgrid(*([w] * (k + 1)), indexing='ij')
    al = [radii[j] * grids[j] for j in range(k)]; de = rd * grids[k]
    T0 = Zfun(al, de)
    Tj = []
    for j in range(k):
        aj = [(-de if i == j else al[i]) for i in range(k)]
        Tj.append(Zfun(aj, -al[j]))
    out = []
    for m in range(mmax + 1):
        G = (T0 if m == 0 else 0) + sum((-(al[j] + de))**m / factorial(m) * Tj[j] for j in range(k))
        F = np.fft.fftn(G) / K**(k + 1)        # F[idx] = coefficient of prod z^idx times r^idx
        idx = tuple(list(n) + [1])
        c = F[idx] / (np.prod([radii[j]**n[j] for j in range(k)]) * rd)
        out.append(c * np.prod([factorial(x) for x in n]))
    return np.array(out)

if __name__ == '__main__':
    import sys
    np.set_printoptions(precision=8, suppress=True, linewidth=150)
    # k=1 check against the theorem: g(L) = A_1 - gamma_1 + gamma_0 L + L^2/2 for zeta'(rho)
    c = coeffs([1]); print('k=1 n=1:', c)
    A1 = float(mp.taylor(lambda e: mp.zeta(1 + e, derivative=1) / mp.zeta(1 + e) + 1 / e, mp.mpf(1)/10**8, 1)[1])
    print('   theorem: ', [A1 - _stj[1], _stj[0], 0.5])
    for K, rr in [(16, None), (20, [0.08, 0.13]), (24, [0.12, 0.17])]:
        c = coeffs([1, 1], K=K, radii=rr); print(f'k=2 zeta\'^2 K={K} radii={rr}:', c.real, 'max|imag|', np.abs(c.imag).max())
    print('   paper (1000 primes): [-2.52789  2.12487 -0.03621  0.16667]')
