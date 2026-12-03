"""Qudit pass-through instances with x = shift X, y = clock Z (so xi3 = y x^+ y^+ x = scalar), z solved from the relations.
usage: quditgen.py k seed -> qudit_k{k}_s{seed}.npy (array [x,y,z] of k x k unitaries)"""
import sys, numpy as np
from scipy.optimize import least_squares
from scipy.linalg import expm
k, seed = int(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed)
w = np.exp(2j * np.pi / k); X = np.roll(np.eye(k), 1, axis=0).astype(complex); Z = np.diag(w ** np.arange(k))
dg = lambda u: u.conj().T
def herm(v):
    H = np.zeros((k, k), complex); iu = np.triu_indices(k, 1)
    H[iu] = v[:len(iu[0])] + 1j * v[len(iu[0]):2 * len(iu[0])]; H = H + dg(H); H[np.diag_indices(k)] = v[2 * len(iu[0]):]
    return H
def rel(x, y, z):
    A = y @ x @ dg(y) @ z @ y; B = x @ z @ dg(x) @ y @ x; C = z @ y @ dg(z) @ x @ z
    return [A - B, A - C]
def res(v):
    z = expm(1j * herm(v)); return np.concatenate([np.concatenate([r.ravel().real, r.ravel().imag]) for r in rel(X, Z, z)])
best = None
for t in range(40):
    v = least_squares(res, rng.normal(size=k * k) * 1.5, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=20000).x
    r = np.linalg.norm(res(v))
    if best is None or r < best[0]: best = (r, v)
    if r < 1e-12: break
z = expm(1j * herm(best[1])); x, y = X, Z
xi1 = z @ dg(y) @ dg(z) @ y; xi2 = x @ dg(z) @ dg(x) @ z; xi3 = y @ dg(x) @ dg(y) @ x
def nonscalar(u): return np.linalg.norm(u - np.trace(u) / k * np.eye(k))
print('relation residual', best[0], '| non-scalar part of xi1, xi2, xi3:', [round(float(nonscalar(u)), 4) for u in (xi1, xi2, xi3)],
      '| z eigenphases/2pi', np.round(np.sort(np.angle(np.linalg.eigvals(z)) / (2 * np.pi)), 4))
np.save(f'qudit_k{k}_s{seed}.npy', np.array([x, y, z]))
