"""Lemma (parallelograms): if the opposite sides of a parallelogram are at distances w and h, then for every m >= 0
    lambda_1^2 - m^2 <= min{(nu1(mw)/w)^2 + (pi/h)^2, (pi/w)^2 + (nu1(mh)/h)^2},
the paper's rectangle bound with sides replaced by heights. Trial spinor, in coordinates x = (s + t cot(th), t):
    u = sin(pi t / h) * diag(1, e^{i(th - pi/2)}) phi(s),  phi = ground state of the 1D operator on an interval of length l
with mass m sin(th) (so that w = l sin(th)). Checks: (1) the Rayleigh quotient of u, interpolated into the conforming P2 space,
converges to the formula; (2) the FEM eigenvalue lies below the lemma's bound."""
import numpy as np
from dirac import DiracFEM, nu1, f_ab

def check(l, h, th, m, ns=(16, 32)):
    Q = np.array([[0, 0], [l, 0], [l + h / np.tan(th), h], [h / np.tan(th), h]])
    w = l * np.sin(th); mu = m * np.sin(th)
    nu = nu1(mu * l); k = nu / l; lam = np.sqrt(k * k + mu * mu)
    quot = []
    for n in ns:
        fem = DiracFEM(Q, n)
        X, Y = fem.basis.doflocs; s = X - Y / np.tan(th) - l / 2
        p1 = np.cos(k * s); p2 = 1j * k * np.sin(k * s) / (lam + mu)          # 1D ground state, phi2 = +-i phi1 at the ends
        g = np.sin(np.pi * Y / h)
        u = np.concatenate([g * p1, g * np.exp(1j * (th - np.pi / 2)) * p2])
        quot.append((np.vdot(u, fem.H2(m) @ u) / np.vdot(u, fem.Mf @ u)).real - m * m)
    term = (nu1(m * w) / w) ** 2 + (np.pi / h) ** 2
    E = DiracFEM(Q, 32).upper_E(m)
    return quot, term, E, f_ab(w, h, m)

if __name__ == '__main__':
    worst = 0
    for (l, h, th) in [(1.0, 1.0, np.pi / 3), (2.0, 0.7, 1.0), (1.0, 2.0, 0.5), (1.5, 1.0, 1.3)]:
        for m in (0.0, 1.0, 5.0):
            quot, term, E, lem = check(l, h, th, m)
            rel = abs(quot[-1] - term) / term; worst = max(worst, rel)
            print(f"l={l} h={h} theta={th:.3f} m={m}: trial quotient {quot[0]:.6f} -> {quot[1]:.6f}, formula {term:.6f} (rel diff {rel:.1e}); FEM E {E:.6f} <= lemma {lem:.6f}")
            assert E <= lem
    assert worst < 1e-5, worst
    print("parallelogram lemma checks passed")
