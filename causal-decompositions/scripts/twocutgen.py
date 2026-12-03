"""Random pass-through instances on the two-cut locus xi_k = -1 (one pair anticommuting), generic otherwise.
usage: twocutgen.py k seed  (k=1,2,3) -> twocut_k{k}_s{seed}.npy"""
import sys, numpy as np
from scipy.optimize import least_squares
from scipy.linalg import expm
X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1]).astype(complex)
dg = lambda u: u.conj().T
def su2(v): return expm(1j * (v[0] * X + v[1] * Y + v[2] * Z))
k, seed = int(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); vr = rng.normal(size=9)
def xis(x, y, z): return [z @ dg(y) @ dg(z) @ y, x @ dg(z) @ dg(x) @ z, y @ dg(x) @ dg(y) @ x]
def res(v, reg):
    x, y, z = su2(v[0:3]), su2(v[3:6]), su2(v[6:9])
    r1 = y @ x @ dg(y) @ z @ y - x @ z @ dg(x) @ y @ x; r2 = y @ x @ dg(y) @ z @ y - z @ y @ dg(z) @ x @ z
    r3 = xis(x, y, z)[k - 1] + np.eye(2)
    return np.concatenate([np.concatenate([r.ravel().real, r.ravel().imag]) for r in (r1, r2, r3)] + [reg * (v - vr)])
v = least_squares(res, vr, args=(1e-2,), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=20000).x
v = least_squares(res, v, args=(0.0,), xtol=3e-16, ftol=3e-16, gtol=3e-16, max_nfev=20000, method='lm').x
x, y, z = su2(v[0:3]), su2(v[3:6]), su2(v[6:9])
ang = lambda u: round(float(np.degrees(2 * np.arccos(np.clip(abs(np.real(np.trace(u))) / 2, 0, 1)))), 4)
print('relation/constraint residual', np.linalg.norm(res(v, 0.0)), ' xi angles', [ang(u) for u in xis(x, y, z)], ' x,y,z angles', [ang(u) for u in (x, y, z)])
np.save(f'twocut_k{k}_s{seed}.npy', np.array([x, y, z]))
