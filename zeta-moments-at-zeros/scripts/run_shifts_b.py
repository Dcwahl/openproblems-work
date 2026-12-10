import numpy as np, sys, time
sys.path.insert(0, '.')
from offline import zeta_shift
import flint
from flint import acb, ctx
ctx.prec = 80
J = np.load('jets2M.npz'); g = J['gamma']
SHIFTS = [0.35, 0.5, 0.8, 1.2]
lo = np.searchsorted(g, 1000.0)
out = {}
for a in SHIFTS:
    t0 = time.time(); a = complex(a); z = np.zeros(len(g), complex)
    for i in range(lo):
        z[i] = complex(acb(0.5 + a.real, float(g[i]) + a.imag).zeta())
    for b in range(lo, len(g), 50000):
        z[b:b + 50000] = zeta_shift(g[b:b + 50000], a)
    out[f"{a.real:+.2f}{a.imag:+.2f}j"] = z
    print(a, '%.0f s' % (time.time() - t0), flush=True)
np.savez('shifts2M_b.npz', gamma=g, **out)
print('done')
