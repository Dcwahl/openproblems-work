"""Where does Proposition 2 imply the conjecture?  Parallelogram with heights w <= h = 1 and angle theta (sigma = sin theta):
the conjecture's rectangle has a + b = (w + h)/sigma, ab = wh/sigma. Test f(w,h;m) <= f(a,b;m) on a grid of sigma and m.
Numerical only (a grid, not an interval-arithmetic proof)."""
import numpy as np
from dirac import f_ab
def ab(w, h, s):
    S, Pr = (w + h) / s, w * h / s; d = np.sqrt(max(S * S - 4 * Pr, 0)); return (S + d) / 2, (S - d) / 2
ms = np.concatenate([[0], np.geomspace(1e-3, 1e4, 120)])
ss = np.concatenate([np.linspace(0.02, 0.99, 50), 1 - np.geomspace(1e-2, 1e-6, 20)])
for r in (0.05, 0.1, 0.15, 0.2, 0.24, 0.25, 0.26, 0.3, 0.5, 1.0):
    fails = [(s, m) for s in ss for m in ms if f_ab(r, 1.0, m) > f_ab(*ab(r, 1.0, s), m) * (1 + 1e-12)]
    if not fails: print(f"w/h = {r}: implies the conjecture at every grid point"); continue
    print(f"w/h = {r}: fails at {len(fails)} of {len(ss) * len(ms)} grid points; largest failing m*sqrt(wh) = {max(m for s, m in fails) * np.sqrt(r):.3g}; smallest failing angle sin = {min(s for s, m in fails):.3f}")
