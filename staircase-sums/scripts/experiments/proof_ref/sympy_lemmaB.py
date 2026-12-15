"""Symbolic checks (sympy) for the written proof of int_0^1 F_x = x kappa(x) and the block sum in Lemma B."""
import sys, os
import sympy as sp
x, f, g, a, t, s, r = sp.symbols('x phi g a t s r', real=True)
psi = lambda u: u / 2 + (u**2 - u) / (2 * x)
P = lambda G, u: (G - 1) * G * (G + 1) / (6 * x) - (u / x + sp.Rational(1, 2)) * G * (G - 1) / 2
H = lambda G, u: G * psi(u) + P(G, u)
kappa = sp.Rational(1, 4) - (x + 1 / x) / 12
# (1) P(g, phi) is the block sum sum_{r=0}^{g-1} [r(r+1)/(2x) - r(phi/x + 1/2)]
blk = sp.summation(r * (r + 1) / (2 * x) - r * (f / x + sp.Rational(1, 2)), (r, 0, g - 1))
print('(1) P(g,phi) == block sum:', sp.simplify(blk - P(g, f)) == 0)
# (2) H(g+1, phi) - H(g, phi) = psi(phi - g), H(0, phi) = 0
print('(2) H(g+1)-H(g) == psi(phi-g):', sp.simplify(H(g + 1, f) - H(g, f) - psi(f - g)) == 0, '; H(0) == 0:', sp.simplify(H(0, f)) == 0)
# (3) direct piecewise integral, a = floor x symbolic, alpha = x - a
alpha = x - a
I = sp.integrate(-f * (f - sp.Rational(1, 2)) + H(a, f), (f, 0, 1 - alpha)) + sp.integrate(-f * (f - sp.Rational(1, 2)) + H(a + 1, f), (f, 1 - alpha, 1))
print('(3) int_0^1 F_x - x kappa(x) =', sp.simplify(I - x * kappa))
# (4) the short route: int_0^1 phi(phi - 1/2) = 1/12 and int_{1-x}^1 psi = x/4 - x^2/12
print('(4) int phi(phi-1/2) =', sp.integrate(f * (f - sp.Rational(1, 2)), (f, 0, 1)), '; int_{1-x}^1 psi - (x/4 - x^2/12) =',
      sp.simplify(sp.integrate(psi(t), (t, 1 - x, 1)) - (x / 4 - x**2 / 12)))
# (5) negative control: a wrong kappa is detected
print('(5) control, kappa + 1/100:', sp.simplify(I - x * (kappa + sp.Rational(1, 100))) != 0)
