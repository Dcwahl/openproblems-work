"""Compare the Reidemeister-Schreier presentation of H (rs8.py) with the pass-through relations.
H = <X = f2 t1, Y = f3 t2, Z = f1 t3> inside the right-angled Coxeter group W on the triangular-prism graph.
rs8.py returns six relators of length 10 in generators (f3_0, f1_2, f2_0); written in letters p, q, r
(capital = inverse) they are RELS below, with p = x, q = y^-1, r = z.
(a) every bundled instance (x, y, z satisfying the pass-through relations) satisfies the six relators;
(b) conversely, random SU(2) solutions of the six relators satisfy the pass-through relations.
usage: rs_relators_check.py INSTANCE.npy [...]"""
import sys, numpy as np
from scipy.optimize import least_squares
from scipy.linalg import expm
RELS = ["q r Q P q p R P Q p", "q r Q R P r q R Q p", "q r Q R p r q R Q P", "R P r q R p r P Q p",
        "R p r P q p R P r Q", "r P Q p q R Q P q p"]
dg = lambda u: u.conj().T
def word(w, m):
    out = np.eye(m['p'].shape[0], dtype=complex)
    for ch in w.split(): out = out @ (m[ch] if ch.islower() else dg(m[ch.lower()]))
    return out
def rs_resid(x, y, z):
    m = {'p': x, 'q': dg(y), 'r': z}; I = np.eye(x.shape[0])
    return max(np.linalg.norm(word(w, m) - I) for w in RELS)
def pt_resid(x, y, z):
    A = y @ x @ dg(y) @ z @ y; B = x @ z @ dg(x) @ y @ x; C = z @ y @ dg(z) @ x @ z
    return max(np.linalg.norm(A - B), np.linalg.norm(A - C))
worst = 0
for f in sys.argv[1:]:
    x, y, z = np.load(f); r = rs_resid(x, y, z); worst = max(worst, r)
    print(f'(a) {f}: K={x.shape[0]}  pass-through residual {pt_resid(x, y, z):.1e}  RS relator residual {r:.1e}')
P = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]
su2 = lambda v: expm(1j * sum(c * p for c, p in zip(v, P)))
def res(v):
    x, y, z = su2(v[0:3]), su2(v[3:6]), su2(v[6:9]); m = {'p': x, 'q': dg(y), 'r': z}
    return np.concatenate([np.concatenate([(word(w, m) - np.eye(2)).ravel().real, (word(w, m) - np.eye(2)).ravel().imag]) for w in RELS])
rng = np.random.default_rng(0); n_ok = 0; worst_b = 0
for t in range(40):
    v = least_squares(res, rng.normal(size=9) * 1.5, xtol=1e-15, ftol=1e-15, gtol=1e-15).x
    if np.linalg.norm(res(v)) > 1e-10: continue
    x, y, z = su2(v[0:3]), su2(v[3:6]), su2(v[6:9])
    if max(np.linalg.norm(a @ b - b @ a) for a, b in ((x, y), (y, z), (x, z))) < 0.1: continue   # skip abelian ones
    n_ok += 1; worst_b = max(worst_b, pt_resid(x, y, z))
print(f'(b) {n_ok} non-abelian SU(2) solutions of the six relators; max pass-through residual {worst_b:.1e}')
ok = worst < 1e-10 and worst_b < 1e-10 and n_ok > 0
print('OK' if ok else 'FAIL'); sys.exit(0 if ok else 1)
