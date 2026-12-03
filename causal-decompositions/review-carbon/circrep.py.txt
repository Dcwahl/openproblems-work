"""Circuit representation: random ring-local gates on 6 sites of dim d give X = phi2^+ tau1, Y = phi3^+ tau2, Z = phi1^+ tau3.
Check the H relations hold identically and whether triple commutators of the xi's act trivially. usage: circrep.py d seed"""
import sys, numpy as np
d = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); n = 6; D = d ** n
assert D <= 4096, 'too big'
dg = lambda u: u.conj().T
def haar(m):
    z = (rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))) / np.sqrt(2); q, r = np.linalg.qr(z); return q * (np.diag(r) / abs(np.diag(r)))
def two_site(u, a, b):
    """embed 2-site unitary u (on sites a,b, 1-indexed, in that order) into the 6-site space"""
    T = np.eye(D, dtype=complex).reshape([d] * n + [D])
    ax = [a - 1, b - 1]
    T = np.moveaxis(T, ax, [0, 1]); sh = T.shape
    T = (u @ T.reshape(d * d, -1)).reshape(sh)
    return np.moveaxis(T, [0, 1], ax).reshape(D, D)
g = {nm: haar(d * d) for nm in ['tau1', 'tau2', 'tau3', 'phi1', 'phi2', 'phi3']}
sup = {'tau1': (6, 1), 'phi2': (1, 2), 'tau3': (2, 3), 'phi1': (3, 4), 'tau2': (4, 5), 'phi3': (5, 6)}
G = {nm: two_site(g[nm], *sup[nm]) for nm in g}
X = dg(G['phi2']) @ G['tau1']; Y = dg(G['phi3']) @ G['tau2']; Z = dg(G['phi1']) @ G['tau3']
R1 = Y @ X @ dg(Y) @ Z @ Y; R2 = X @ Z @ dg(X) @ Y @ X; R3 = Z @ Y @ dg(Z) @ X @ Z
print('relations:', np.linalg.norm(R1 - R2), np.linalg.norm(R1 - R3))
comm = lambda a, b: a @ b @ dg(a) @ dg(b)
xi1 = Z @ dg(Y) @ dg(Z) @ Y; xi2 = X @ dg(Z) @ dg(X) @ Z; xi3 = Y @ dg(X) @ dg(Y) @ X
I = np.eye(D)
print('||xi_k - 1||:', [round(np.linalg.norm(m - I), 3) for m in (xi1, xi2, xi3)])
print('||[xi1,xi2]-1||, ||[xi2,xi3]-1||, ||[xi3,xi1]-1||:', [round(np.linalg.norm(comm(a, b) - I), 3) for a, b in ((xi1, xi2), (xi2, xi3), (xi3, xi1))])
t = comm(comm(xi1, xi2), xi3)
print('||[[xi1,xi2],xi3] - 1|| =', np.linalg.norm(t - I), ' (spectral radius of t-1: %.3f)' % max(abs(np.linalg.eigvals(t) - 1)))
for (p, q, r) in [(xi2, xi3, xi1), (xi3, xi1, xi2), (xi2, xi1, xi3)]:
    print('  other ordering:', np.linalg.norm(comm(comm(p, q), r) - I))
assert np.linalg.norm(R1 - R2) < 1e-9 and np.linalg.norm(R1 - R3) < 1e-9, 'H relations fail'
assert np.linalg.norm(t - I) > 1, 'triple commutator unexpectedly trivial for this seed'
