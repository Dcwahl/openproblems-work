"""Independent check of the mean reciprocity (Lemma B) at 60 digits:
sum_{m=1}^{m_{N+1}-1} C_y(m) = -x sum_{n<=N} C_x(n) + sum_{n<=N} F(phi_n) + phi_{N+1} C_x(N) + P(floor x, 0),  y = 1/x, x > 1."""
from mpmath import mp, mpf, sqrt, floor, pi, e
mp.dps = 60
def check(x, N):
    y = 1 / x
    frac = lambda t: t - floor(t)
    psi = lambda f: f / 2 + (f * f - f) / (2 * x)
    P = lambda g, f: (g - 1) * g * (g + 1) / (6 * x) - (f / x + mpf(1) / 2) * g * (g - 1) / 2
    def F(f):
        g = floor(x + f); return -f * (f - mpf(1) / 2) + g * psi(f) + P(g, f)
    Cx = [mpf(0)]
    for n in range(1, N + 2): Cx.append(Cx[-1] + frac(n * x) - mpf(1) / 2)
    mN1 = int(floor((N + 1) * x))
    Cy = mpf(0); lhs = mpf(0)
    for m in range(1, mN1):
        Cy += frac(m * y) - mpf(1) / 2; lhs += Cy
    rhs = -x * sum(Cx[1:N + 1]) + sum(F(frac(n * x)) for n in range(1, N + 1)) + frac((N + 1) * x) * Cx[N] + P(floor(x), 0)
    return abs(lhs - rhs)
for name, x in [('a(7/2)', (7 + sqrt(33)) / 4), ('a(43/7)', (43 + sqrt(43**2 - 196)) / 14), ('sqrt2', sqrt(2)), ('pi', pi), ('e', e)]:
    print(name, max(check(x, N) for N in (1, 2, 5, 17, 60, 150)))
