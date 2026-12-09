import numpy as np, gzip, time, sys, flint
from flint import acb, arb, acb_series, ctx
sys.path.insert(0, '.')
from rsjet import zeta_jet, Z_jet
ctx.prec = 80
gam = np.loadtxt(gzip.open(sys.argv[1], 'rt'))
print(len(gam), 'zeros; last', gam[-1], flush=True)
lo = np.searchsorted(gam, 1000.0)
out = np.zeros((4, len(gam)), dtype=np.complex128); newton = np.zeros(len(gam))
for i in range(lo):                       # low zeros: flint (exact zero + rigorous jet)
    g = acb.zeta_zero(i + 1).imag
    z = acb_series([acb(0.5, g), 1], prec=4).zeta().coeffs()
    out[:, i] = [complex(z[k]) * [1, 1, 2, 6][k] for k in range(4)]
    newton[i] = float(g.mid()) - gam[i]; gam[i] = float(g.mid())
t0 = time.time(); B = 20000
for b in range(lo, len(gam), B):
    g = gam[b:b + B]
    Zj = Z_jet(g); d = -Zj[0] / Zj[1]           # one Newton step
    g = g + d; newton[b:b + B] = d; gam[b:b + B] = g
    zj, _ = zeta_jet(g); out[:, b:b + B] = zj
    if (b // B) % 10 == 0: print(b, '%.0f s' % (time.time() - t0), 'max|newton| %.2e' % np.abs(d).max(), 'max|zeta(rho)| %.2e' % np.abs(zj[0]).max(), flush=True)
np.savez(sys.argv[2], gamma=gam, zeta=out[0], d1=out[1], d2=out[2], d3=out[3], newton=newton)
print('done', '%.0f s' % (time.time() - t0), 'max|newton| %.2e' % np.abs(newton).max(), 'max|zeta(rho)| %.2e' % np.abs(out[0]).max())
