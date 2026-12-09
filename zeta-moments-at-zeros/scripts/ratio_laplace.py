"""Exact Laplace identity for the ratio f(t) = zeta(1/2+b-it)/zeta(1/2+g+it) (derivation as in the zero-sum case):
   L(lam) := int_1^inf f(t) e^{-lam t} dt = 2 pi e^{i lam (b - 1/2)} sum_n B(n) e^{-n z'} + O(1),   z' = 2 pi i (e^{-i lam} - 1),
   B(n) = sum_{d | n} mu(d) d^{-b-g}   (Dirichlet series zeta(w)/zeta(w+b+g))."""
import numpy as np, sys
R = np.load(sys.argv[1]); Tg = R['T']; g = float(R['g'])
for kb in [k for k in R.files if k.startswith('b')]:
    b = float(kb[1:]); I = R[kb]
    for lam in [2e-3, 1e-3, 5e-4, 3e-4]:
        w = np.exp(-lam * Tg); L = lam * np.trapezoid(I * w, Tg)
        zp = 2j * np.pi * (np.exp(-1j * lam) - 1); K = int(60 / zp.real)
        mu = np.ones(K + 1, int); mu[0] = 0; s = np.ones(K + 1, bool); s[:2] = False
        for p in range(2, K + 1):
            if s[p]: s[2*p::p] = False; mu[p::p] *= -1; mu[p*p::p*p] = 0
        B = np.zeros(K + 1)
        for d in np.nonzero(mu)[0]: B[d::d] += mu[d] * d ** (-b - g)
        n = np.arange(K + 1); rhs = 2 * np.pi * np.exp(1j * lam * (b - 0.5)) * (B * np.exp(-n * zp)).sum()
        print(f"b={b:+.2f} lam={lam}: L = {L:.3f}   rhs = {rhs:.3f}   L - rhs = {L - rhs:.3f}")
