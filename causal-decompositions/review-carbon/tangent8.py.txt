"""Local dimension of the pass-through variety Hom(H,SU(2)) at given points (Jacobian nullity minus conjugation)."""
import memguard, sys, glob, numpy as np
from passthru import su2
from scipy.linalg import expm
I2 = np.eye(2); Pa = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]
rels = ["q r Q P q p R P Q p", "q r Q R P r q R Q p", "q r Q R p r q R Q P", "R P r q R p r P Q p", "R p r P q p R P r Q", "r P Q p q R Q P q p"]
def ev(word, m):
    out = np.eye(2, dtype=complex)
    for ch in word.split():
        out = out @ (m[ch.lower()] if ch.islower() else m[ch.lower()].conj().T)
    return out
def res(xyz):
    x, y, z = xyz; m = {'p': x, 'q': y.conj().T, 'r': z}
    return np.concatenate([np.concatenate([(ev(w, m) - I2).ravel().real, (ev(w, m) - I2).ravel().imag]) for w in rels])
def pert(xyz, d):
    return [u @ expm(1j * sum(d[3 * k + i] * Pa[i] for i in range(3))) for k, u in enumerate(xyz)]
def local_dim(xyz, h=1e-6):
    r0 = res(xyz)
    J = np.array([(res(pert(xyz, h * e)) - res(pert(xyz, -h * e))) / (2 * h) for e in np.eye(9)]).T
    s = np.linalg.svd(J, compute_uv=False)
    return int((s < 1e-6 * s[0]).sum()), np.linalg.norm(r0), s
if __name__ == '__main__':
  pts = {}
  for k, v in enumerate(np.load('passthru_sols_0.npy') if glob.glob('passthru_sols_0.npy') else []):
      pts[f'generic{k}'] = [su2(v[0:3]), su2(v[3:6]), su2(v[6:9])]
  for f in sys.argv[1:]:
      if '.U.' in f: continue
      pts[f] = list(np.load(f))
  pts['pauli'] = [1j * Pa[0], 1j * Pa[1], 1j * Pa[2]]
  for name, xyz in pts.items():
      nul, r, s = local_dim(xyz)
      print(f'{name:22s} resid {r:.1e}  Jacobian nullity {nul}  (dim mod conj <= {nul - 3})  sv tail {np.round(s[-4:], 6)}')
