"""Pass-through instances near path8s with a prescribed SO(3) rotation angle of xi3 (others free).
usage: xi3family.py target_deg [target_deg ...]  -> saves xi3fam_<deg>.npy"""
import sys, numpy as np
from scipy.optimize import least_squares
from scipy.linalg import expm
X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1]).astype(complex)
dg = lambda u: u.conj().T
def su2(v): return expm(1j * (v[0] * X + v[1] * Y + v[2] * Z))
def logsu2(u):
    c = np.clip(np.real(np.trace(u)) / 2, -1, 1); th = np.arccos(c); s = np.sin(th)
    v = np.array([np.imag(np.trace(p @ u)) / 2 for p in (X, Y, Z)])
    return v * (th / s) if s > 1e-12 else v
def rotang(u): return 2 * np.arccos(np.clip(abs(np.real(np.trace(u))) / 2, 0, 1))
x0, y0, z0 = np.load('../data/instances/path8s_xyz.npy'); v0 = np.concatenate([logsu2(x0), logsu2(y0), logsu2(z0)])
assert np.linalg.norm(su2(v0[:3]) - x0) < 1e-8
REG = 1e-3
def res(v, tgt):
    x, y, z = su2(v[0:3]), su2(v[3:6]), su2(v[6:9])
    r1 = y @ x @ dg(y) @ z @ y - x @ z @ dg(x) @ y @ x; r2 = y @ x @ dg(y) @ z @ y - z @ y @ dg(z) @ x @ z
    xi3 = y @ dg(x) @ dg(y) @ x
    return np.concatenate([r1.ravel().real, r1.ravel().imag, r2.ravel().real, r2.ravel().imag,
                           [10 * (rotang(xi3) - tgt)], REG * (v - v0)])
v = v0.copy()
for t in sys.argv[1:]:
    tgt = np.radians(float(t)); REG = 1e-3
    sol = least_squares(res, v, args=(tgt,), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=20000); v = sol.x
    REG = 0.0; sol = least_squares(res, v, args=(tgt,), xtol=3e-16, ftol=3e-16, gtol=3e-16, max_nfev=20000, method='lm'); v = sol.x; x, y, z = su2(v[0:3]), su2(v[3:6]), su2(v[6:9])
    rel = max(np.linalg.norm(y @ x @ dg(y) @ z @ y - x @ z @ dg(x) @ y @ x), np.linalg.norm(y @ x @ dg(y) @ z @ y - z @ y @ dg(z) @ x @ z))
    xis = [np.degrees(rotang(u)) for u in (z @ dg(y) @ dg(z) @ y, x @ dg(z) @ dg(x) @ z, y @ dg(x) @ dg(y) @ x)]
    print(f'target {t} deg: relation residual {rel:.1e}, xi angles {np.round(xis, 5)}', flush=True)
    np.save(f'xi3fam_{t}.npy', np.array([x, y, z]))
