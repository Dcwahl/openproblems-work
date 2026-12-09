import numpy as np, flint, time, sys
from flint import acb, arb, acb_series, ctx
sys.path.insert(0, '.')
from rsjet import zeta_jet
ctx.prec = 80
rng = np.random.default_rng(1)
idx = np.unique(np.concatenate([[1000, 1001, 5000], rng.integers(1000, 2001052, 60)]))
gam = np.array([float(acb.zeta_zero(int(i)).imag.mid()) for i in idx])
t0 = time.time(); zj, Zj = zeta_jet(gam); print('rs time %.3f s' % (time.time() - t0))
worst = np.zeros(4)
for i, g in enumerate(gam):
    z = acb_series([acb(0.5, arb(float(g))), 1], prec=4).zeta().coeffs()
    ref = [complex(z[k]) * [1, 1, 2, 6][k] for k in range(4)]
    rel = [abs(zj[k, i] - ref[k]) / max(abs(ref[k]), 1e-300) for k in range(4)]
    worst = np.maximum(worst, [abs(zj[0, i] - ref[0])] + rel[1:])
print('worst |zeta| (abs), and rel err of zeta\', zeta\'\', zeta\'\'\':', worst)
