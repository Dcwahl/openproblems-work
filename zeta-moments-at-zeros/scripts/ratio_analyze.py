"""Compare I(T) - (T-1)/zeta(1+b+g) with the explicit zero term P(T) (see ratio_test.py), Gaussian-smoothed in log T."""
import numpy as np, sys, flint
flint.ctx.prec = 80
R = np.load(sys.argv[1]); Tg = R['T']; g = float(R['g'])
J = np.load('jets2M.npz'); G = 500; gam = J['gamma'][:G]; zp = J['d1'][:G]
sig = 0.02; lT = np.log(Tg)
for kb in [k for k in R.files if k.startswith('b')]:
    b = float(kb[1:]); I = R[kb]
    main = (Tg - 1) / complex(flint.acb(1 + b + g).zeta())
    E = I - main
    z = np.array([complex(flint.acb(0.5 - b - g, float(t)).zeta()) for t in gam]); r = 0.5 - b - g + 1j * gam
    p = 0.5 - b - g; rows = []
    for T0 in np.geomspace(float(sys.argv[2]) if len(sys.argv) > 2 else 200, Tg[-1] * np.exp(-4 * sig), 36):
        lo, hi = np.searchsorted(lT, [np.log(T0) - 4 * sig, np.log(T0) + 4 * sig]); idx = np.arange(lo, hi, max(1, (hi - lo) // 4000))
        w = np.exp(-((lT[idx] - np.log(T0)) / sig) ** 2 / 2); w /= w.sum()
        lx = np.log(Tg[idx] / 2 / np.pi)[:, None]
        P = 2 * np.pi * 2 * (z * np.exp(r * lx) / (r * zp)).sum(1).real
        sc = (T0 / 2 / np.pi) ** p; rows.append((T0, (w * E[idx]).sum() / sc, (w * P).sum() / sc, np.sqrt((w * abs(E[idx])**2).sum()) / T0**0.5))
    T0, e, q, rawh = map(np.array, zip(*rows))
    print(f"\nb = {b:+.2f}, g = {g}:  predicted exponent 1/2-b-g = {p:.2f};  CFZ allows 1/2+eps")
    print(f"  RMS(E/x^p) = {np.sqrt(np.mean(abs(e)**2)):.4f}   RMS((E-P)/x^p) = {np.sqrt(np.mean(abs(e-q)**2)):.4f}   corr(Re E, P) = {np.corrcoef(e.real, q.real)[0,1]:.3f}")
    print(f"  |E| / T^(1/2) (local RMS, unsmoothed) at T = {T0[0]:.0f}, {T0[len(T0)//2]:.0f}, {T0[-1]:.0f}:  {rawh[0]:.3f}, {rawh[len(T0)//2]:.3f}, {rawh[-1]:.3f}")
    for i in range(0, len(T0), 3): print(f"   T={T0[i]:9.0f}  E/x^p {e[i].real:+.4f}{e[i].imag:+.4f}i   P/x^p {q[i].real:+.4f}")
