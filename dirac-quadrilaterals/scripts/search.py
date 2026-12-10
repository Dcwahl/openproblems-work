"""Local maximisation (Nelder-Mead, random starts) over convex quadrilaterals, for a fixed mass m, of
   rel(Q) = E(Q) / E(R)   where R is the rectangle with the same area and perimeter as Q,
restricted to P^2/A <= cap. Also prints E(Q)/bound(Q). Usage: python search.py m seed trials cap"""
import numpy as np, sys
from scipy.optimize import minimize
from dirac import E_upper, conj_bound, rect_of, area_perimeter, is_convex_ccw
def Qof(p): return np.array([[0, 0], [1, 0], [p[0], p[1]], [p[2], p[3]]], float)
def rect(Q): a, b = rect_of(Q); return np.array([[0, 0], [a, 0], [a, b], [0, b]])
def rel(Q, m, n): return E_upper(Q, m, n) / E_upper(rect(Q), m, n)
m, seed, trials, cap = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
def obj(p):
    Q = Qof(p)
    if not is_convex_ccw(Q, 1e-6): return 2.0
    A, P = area_perimeter(Q)
    return 2.0 if P * P / A > cap else -rel(Q, m, 12)
rng = np.random.default_rng(seed)
for trial in range(trials):
    while True:
        h = np.exp(rng.uniform(np.log(0.2), np.log(2)))
        p = np.array([rng.uniform(0.3, 1.7), h * rng.uniform(0.3, 1.7), rng.uniform(-0.7, 0.7), h * rng.uniform(0.3, 1.7)])
        if obj(p) < 2.0: break
    start = -obj(p)
    r = minimize(obj, p, method='Nelder-Mead', options={'xatol': 1e-4, 'fatol': 1e-7, 'maxiter': 500})
    Q = Qof(r.x); A, P = area_perimeter(Q); v = np.roll(Q, -1, 0) - Q
    cosmax = max(abs(np.dot(v[i], v[(i + 1) % 4])) / np.linalg.norm(v[i]) / np.linalg.norm(v[(i + 1) % 4]) for i in range(4))
    print(f"m={m} seed={seed} trial {trial}: rel {start:.5f} -> {-r.fun:.6f} (n=32: {rel(Q, m, 32):.6f}); E/bound {E_upper(Q, m, 32) / conj_bound(Q, m):.6f}; "
          f"P^2/A {P * P / A:.3f}; max |cos angle| {cosmax:.1e}", flush=True)
