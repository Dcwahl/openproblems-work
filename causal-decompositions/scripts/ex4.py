"""Test unitary for L-B Fig 38 (#4): b1<-{a3,a4}, b2<-{a2,a3,a4}, b3<-{a1,a2}, b4<-{a1,a2,a4}.
Clifford skeleton found by backtracking over Pauli strings, dressed with random local unitaries."""
import itertools
import numpy as np
from qalg import *

PAR = {'B1': [3, 4], 'B2': [2, 3, 4], 'B3': [1, 2], 'B4': [1, 2, 4]}
ORDER = ['B1', 'B3', 'B4', 'B2']
n = 4
def strings(sup):  # symplectic (x,z) tuples on qubits 1..4 supported in sup, nonidentity
    out = []
    for vals in itertools.product(range(4), repeat=len(sup)):
        if not any(vals): continue
        x = [0] * n; z = [0] * n
        for q, v in zip(sup, vals):
            x[q - 1] = v & 1; z[q - 1] = v >> 1
        out.append((tuple(x), tuple(z)))
    return out
def comm(p, q):  # 0 if commute, 1 if anticommute
    return (sum(a * b for a, b in zip(p[0], q[1])) + sum(a * b for a, b in zip(p[1], q[0]))) % 2
def supp(p): return {i + 1 for i in range(n) if p[0][i] or p[1][i]}
rng_s = np.random.default_rng(7)
def search():
    chosen = []
    def rec(k):
        if k == len(ORDER): return True
        b = ORDER[k]; cand = strings(PAR[b]); rng_s.shuffle(cand)
        for zp in cand:
            if any(comm(zp, q) for pair in chosen for q in pair): continue
            for xp in cand:
                if not comm(zp, xp): continue
                if any(comm(xp, q) for pair in chosen for q in pair): continue
                if supp(zp) | supp(xp) != set(PAR[b]): continue
                chosen.append((zp, xp))
                if rec(k + 1): return True
                chosen.pop()
        return False
    assert rec(0)
    return dict(zip(ORDER, chosen))
pre = search()
I2 = np.eye(2); X = np.array([[0, 1], [1, 0]], dtype=complex); Z = np.diag([1., -1]).astype(complex)
def mat(p):
    M = np.array([[1.]], dtype=complex)
    for i in range(n):
        f = I2
        if p[0][i] and p[1][i]: f = X @ Z
        elif p[0][i]: f = X
        elif p[1][i]: f = Z
        M = np.kron(M, f)
    return M
outs = ['B1', 'B2', 'B3', 'B4']
Zp = {b: mat(pre[b][0]) for b in outs}; Xp = {b: mat(pre[b][1]) for b in outs}
for b in outs:  # make Hermitian (XZ products may need a phase i)
    for D in (Zp, Xp):
        if np.linalg.norm(D[b] - D[b].conj().T) > 1e-9: D[b] = 1j * D[b]
Proj = np.eye(16, dtype=complex)
for b in outs: Proj = Proj @ (np.eye(16) + Zp[b]) / 2
w, v = np.linalg.eigh(Proj); assert abs(w[-1] - 1) < 1e-9 and abs(w[-2]) < 1e-9
v0 = v[:, -1]
cols = []
for idx in range(16):
    vec = v0.copy()
    for k, b in enumerate(outs):
        if (idx >> (3 - k)) & 1: vec = Xp[b] @ vec
    cols.append(vec)
Uc = np.array(cols).T.conj().T
sp_in = Space([('A1', 2), ('A2', 2), ('A3', 2), ('A4', 2)])
sp_out = Space([('B1', 2), ('B2', 2), ('B3', 2), ('B4', 2)])
for b in outs:
    for D, P in ((Zp, Z), (Xp, X)):
        assert np.linalg.norm(Uc.conj().T @ embed(P, sp_out, [b]) @ Uc - D[b]) < 1e-9
Vin = np.eye(1)
for l in sp_in.labels: Vin = np.kron(Vin, haar(2))
Uout = np.eye(1)
for l in sp_out.labels: Uout = np.kron(Uout, haar(2))
U = Uout @ Uc @ Vin
def influence(U, a, b, sp_in=sp_in, sp_out=sp_out):
    m = 0
    for Yb in full_basis(sp_out.d(b)):
        C = U.conj().T @ embed(Yb, sp_out, [b]) @ U
        for Xa in full_basis(sp_in.d(a)):
            Xf = embed(Xa, sp_in, [a]); m = max(m, np.linalg.norm(C @ Xf - Xf @ C))
    return m
if __name__ == '__main__':
    print({b: (pre[b]) for b in outs})
    print('unitary err', np.linalg.norm(U.conj().T @ U - np.eye(16)))
    for b in outs: print(b, {a: round(influence(U, a, b), 6) for a in sp_in.labels})
