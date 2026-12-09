"""k = 1 with a Gaussian window in log T (width sig): high zeros of the explicit formula are damped by exp(-(gamma*sig)^2/2),
so a few hundred zeros suffice at every height.  E uses the midpoint convention (half the jump at each zero)."""
import numpy as np, sys, flint
sys.path.insert(0, '.')
from mainshift import pieces, M
flint.ctx.prec = 80
D = np.load('shifts2M.npz'); g = D['gamma']; lg = np.log(g)
key = lambda a: f"{complex(a).real:+.2f}{complex(a).imag:+.2f}j"
sig, G = 0.02, 500
T0s = np.geomspace(3000, g[-1] * np.exp(-4 * sig), 40)
out = {}
for a in [complex(x) for x in sys.argv[1].split(',')]:
    v = D[key(a)]; C0, K = pieces([a]); E = np.cumsum(v) - v / 2 - M(g, [a], C0, K, True)
    zu = np.array([complex(flint.acb(0.5 - a.real, float(t) - a.imag).zeta()) for t in g[:G]])
    zd = np.array([complex(flint.acb(0.5 - a.real, -float(t) - a.imag).zeta()) for t in g[:G]])
    ru, rd = 0.5 + 1j * g[:G] - a, 0.5 - 1j * g[:G] - a
    p = 0.5 - a.real; rows = []
    for T0 in T0s:
        lo, hi = np.searchsorted(lg, [np.log(T0) - 4 * sig, np.log(T0) + 4 * sig]); idx = np.arange(lo, hi, max(1, (hi - lo) // 3000))
        w = np.exp(-((lg[idx] - np.log(T0)) / sig) ** 2 / 2); w /= w.sum()
        lx = np.log(g[idx] / 2 / np.pi)[:, None]
        P = (zu * np.exp(ru * lx) / ru).sum(1) + (zd * np.exp(rd * lx) / rd).sum(1)
        sc = (T0 / 2 / np.pi) ** p; rows.append(((w * E[idx]).sum() / sc, (w * P).sum() / sc))
    e, q = np.array(rows).T; out[str(a)] = (T0s, e, q)
    print(f"alpha = {a}:  RMS(E/x^p) = {np.sqrt(np.mean(abs(e)**2)):.4f}   RMS((E-P)/x^p) = {np.sqrt(np.mean(abs(e-q)**2)):.4f}   "
          f"corr(Re E, P) = {np.corrcoef(e.real, q.real)[0,1]:.3f}   [p = 1/2 - Re a = {p:.2f}]")
    print('   T0     E/x^p            P/x^p')
    for T0, ee, qq in list(zip(T0s, e, q))[::4]: print(f"   {T0:9.0f}  {ee.real:+.4f}{ee.imag:+.4f}i  {qq.real:+.4f}{qq.imag:+.4f}i")
np.save('explicit1s.npy', out, allow_pickle=True)
