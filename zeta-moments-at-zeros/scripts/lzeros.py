"""Zeros of L(s, psi) for all primitive psi with conductor 3 <= q0 <= Q and |t| <= H (sign changes of the Hardy Z-function,
refined by bisection), plus tau(conj psi), the character table, and L(rho_psi - a1, psi).  Saved to lzeros_Q{Q}_H{H}.npz."""
import numpy as np, flint, sys, time
from flint import acb, arb, ctx
from math import gcd, pi
ctx.prec = 64
Q, H, a1, h = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), 0.01
rows = []; tables = {}; t_start = time.time()
for q0 in range(3, Q + 1):
    for l in range(1, q0 + 1):
        if gcd(l, q0) != 1: continue
        chi = flint.dirichlet_char(q0, l)
        if not chi.is_primitive(): continue
        tab = np.array([complex(chi(a)) if gcd(a, q0) == 1 else 0j for a in range(q0)])
        tau = sum(np.conj(tab[a]) * np.exp(2j * pi * a / q0) for a in range(q0))
        Z = lambda t: float(chi.hardy_z(arb(t)).real.mid())
        ts = np.arange(-H, H + h / 2, h); zs = np.array([Z(t) for t in ts])
        idx = np.nonzero(np.sign(zs[:-1]) * np.sign(zs[1:]) < 0)[0]
        for i in idx:
            lo, hi, flo = ts[i], ts[i + 1], zs[i]
            for _ in range(40):
                mid = (lo + hi) / 2; fm = Z(mid)
                if np.sign(fm) == np.sign(flo): lo, flo = mid, fm
                else: hi = mid
            g = (lo + hi) / 2
            Lv = complex(chi.l(acb(0.5 - a1, g)))
            rows.append((q0, l, chi.parity(), g, Lv, tau))
        tables[(q0, l)] = tab
    print(f"q0 = {q0}: {len(rows)} zeros so far, {time.time() - t_start:.0f} s", flush=True)
q0s, ls, par, gs, Ls, taus = map(np.array, zip(*rows))
np.savez(f'lzeros_Q{Q}_H{int(H)}.npz', q0=q0s, l=ls, parity=par, gamma=gs, L=Ls, tau=taus, a1=a1,
         tab_keys=np.array(list(tables.keys())), tab_vals=np.array([np.pad(v, (0, Q - len(v))) for v in tables.values()]))
# sanity: first zeros of chi_{-4} (6.0209...) and chi_{-3} (8.0397...)
for q0 in (3, 4, 5):
    sel = (q0s == q0) & (gs > 0); print(q0, np.sort(gs[sel])[:3])
