"""Direct test of the CFZ ratios conjecture on the simplest mixed ratio
     I(T) = int_1^T zeta(1/2 - it + b) / zeta(1/2 + it + g) dt,   b real, g > 0.
CFZ recipe: I(T) = (T-1)/zeta(1+b+g) + O(T^{1/2+eps})  (one numerator factor on each side of the critical line is not
needed: no swap term survives).  Our prediction: an extra oscillating term from the zeros of zeta(w+b+g),
     P(T) = 2 pi sum_rho zeta(rho-b-g) x^(rho-b-g) / ((rho-b-g) zeta'(rho)),   x = T/2pi,   size x^(1/2-b-g).
Trapezoid rule with step h: the integrand is analytic in |Im t| < g, so the error is ~ exp(-2 pi g/h)."""
import numpy as np, sys, time, flint
sys.path.insert(0, '.')
from offline import zeta_shift
flint.ctx.prec = 64
T, h, g = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]); bs = [float(x) for x in sys.argv[4].split(',')]
t0 = time.time()
grid_step = 0.5; m = int(round(grid_step / h))
n = int((T - 1) / h) // m * m + 1
tt = 1 + h * np.arange(n)
cum = {b: [0j] for b in bs}; carry = {b: None for b in bs}
CH = 4000   # blocks of m points (2000 in t): keeps the RS temporaries near 200 MB
pos = 0
while pos < n - 1:
    hi = min(pos + CH * m, n - 1)
    t = tt[pos:hi + 1]
    lowm = t < 1000
    def zs(a):
        out = np.empty(t.size, complex)
        if lowm.any(): out[lowm] = [complex(flint.acb(0.5 + a, float(x)).zeta()) for x in t[lowm]]
        if (~lowm).any(): out[~lowm] = zeta_shift(t[~lowm], complex(a))
        return out
    den = zs(g)
    for b in bs:
        f = np.conj(zs(b)) / den
        seg = (f[:-1] + f[1:]) * h / 2
        blocks = seg.reshape(-1, m).sum(1)
        cum[b].extend(list(cum[b][-1] + np.cumsum(blocks)))
    pos = hi
    print(f"  t = {t[-1]:.0f}   {time.time() - t0:.0f} s", flush=True)
Tg = 1 + grid_step * np.arange(len(cum[bs[0]]))
np.savez(f'ratio_T{int(T)}_g{g}.npz', T=Tg, **{f'b{b:+.2f}': np.array(cum[b]) for b in bs}, h=h, g=g)
print("done", time.time() - t0)
