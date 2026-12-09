"""Check of the exact Laplace identity (Gemini's Lemma 1): for Re lam > 0 small,
  F(lam) = sum_{gamma>0} zeta(rho+a) e^{-lam gamma}
         = (1/(2 pi lam)) (log(1/(2 pi lam)) - gamma_E) - e^{i lam (1/2 - a)} sum_{k>=2} c_a(k) e^{-k z},  z = -2 pi i (e^{i lam} - 1),
  up to O_a(1), where c_a(k) = sum_{m | k} Lambda(m) m^{-a}."""
import numpy as np, sys
D = np.load('shifts2M.npz'); g = D['gamma']
key = lambda a: f"{complex(a).real:+.2f}{complex(a).imag:+.2f}j"
def cvec(a, K):
    c = np.zeros(K + 1, complex); s = np.ones(K + 1, bool); s[:2] = False
    for p in range(2, int(K**0.5) + 1):
        if s[p]: s[p*p::p] = False
    for p in np.nonzero(s)[0]:
        m = p
        while m <= K:
            c[m::m] += np.log(p) * m ** (-a); m *= p
    return c
for a in [-0.2, 0.2, 0.1 + 0.3j]:
    v = D[key(a)]; a = complex(a)
    for lam in [1e-3, 3e-4, 1e-4, 1e-4 + 2e-5j]:
        F = (v * np.exp(-lam * g)).sum()
        z = -2j * np.pi * (np.exp(1j * lam) - 1); K = int(60 / z.real)
        c = cvec(a, K); k = np.arange(K + 1)
        rhs = (np.log(1 / (2 * np.pi * lam)) - np.euler_gamma) / (2 * np.pi * lam) - np.exp(1j * lam * (0.5 - a)) * (c * np.exp(-k * z)).sum()
        print(f"a={a}, lam={lam}: F = {F:.4f}   rhs = {rhs:.4f}   F - rhs = {F - rhs:.4f}")
