"""Test unitary with causal structure inside G#_zigzag:
b1 <- {a3,e}, b2 <- {a2,a3,e}, b3 <- {a1,a2,e}, (f unconstrained).
Built from a GHZ-type Clifford, a non-Clifford E-controlled unitary, and random local unitaries."""
import numpy as np
from qalg import *

I2 = np.eye(2); X = np.array([[0, 1], [1, 0]], dtype=complex); Z = np.diag([1., -1]).astype(complex)

sp_in = Space([('A1', 2), ('A2', 2), ('A3', 2), ('E', 2)])
sp_out = Space([('B1', 2), ('B2', 2), ('B3', 4), ('F', 1)])
sp_out_q = Space([('B1', 2), ('B2', 2), ('B3a', 2), ('Fp', 2)])  # qubit view of the Clifford outputs

def P(ops):  # ops: dict label->2x2 on sp_in
    return embed_many(ops, sp_in)

def embed_many(ops, sp):
    M = np.eye(sp.dim, dtype=complex)
    for lab, op in ops.items():
        M = M @ embed(op, sp, [lab])
    return M

Zpre = {'B1': P({'E': Z, 'A3': Z}), 'B2': P({'E': Z}), 'B3a': P({'E': Z, 'A2': Z}), 'Fp': P({'A1': Z})}
Xpre = {'B1': P({'A3': X}), 'B2': P({'E': X, 'A3': X, 'A2': X}), 'B3a': P({'A2': X}), 'Fp': P({'A1': X})}

def clifford():
    # |v0>: joint +1 eigenvector of the Z-preimages
    Proj = np.eye(16, dtype=complex)
    for o in sp_out_q.labels:
        Proj = Proj @ (np.eye(16) + Zpre[o]) / 2
    w, v = np.linalg.eigh(Proj)
    v0 = v[:, -1]
    assert abs(w[-1] - 1) < 1e-9 and abs(w[-2]) < 1e-9
    cols = []
    labs = sp_out_q.labels
    for idx in range(16):
        bits = [(idx >> (3 - k)) & 1 for k in range(4)]
        vec = v0.copy()
        for k, b in enumerate(bits):
            if b: vec = Xpre[labs[k]] @ vec
        cols.append(vec)
    Udag = np.array(cols).T  # column x = U^dag |x>
    return Udag.conj().T

Uc = clifford()
# check the Clifford maps Paulis as intended
for o in sp_out_q.labels:
    for pre, pauli in ((Zpre, Z), (Xpre, X)):
        lhs = Uc.conj().T @ embed(pauli, sp_out_q, [o]) @ Uc
        assert np.linalg.norm(lhs - pre[o]) < 1e-9, o

# non-Clifford E-controlled unitaries on A3 and A2 (applied before Uc)
V = [haar(2), haar(2)]; W = [haar(2), haar(2)]
CU = sum(embed_many({'E': np.diag([1. if j == 0 else 0, 1. if j == 1 else 0]).astype(complex), 'A3': V[j], 'A2': W[j]}, sp_in) for j in range(2))
vloc = {l: haar(2) for l in sp_in.labels}
uloc = {'B1': haar(2), 'B2': haar(2), 'B3': haar(4)}
Vin = embed_many(vloc, sp_in)
# outputs: sp_out_q (B1,B2,B3a,Fp) == sp_out (B1,B2,B3=B3a⊗Fp,F trivial) as matrices
Uout = embed_many(uloc, Space([('B1', 2), ('B2', 2), ('B3', 4)]))
U = Uout @ Uc @ CU @ Vin
psi = rand_state(2)

def influence(U, a, b, sp_in=sp_in, sp_out=sp_out):
    """norm of [U^dag L(B_b) U, L(A_a)] (0 iff no influence a->b)."""
    db = sp_out.d(b); da = sp_in.d(a)
    m = 0
    for Yb in full_basis(db):
        C = U.conj().T @ embed(Yb, sp_out, [b]) @ U
        for Xa in full_basis(da):
            Xa_f = embed(Xa, sp_in, [a])
            m = max(m, np.linalg.norm(C @ Xa_f - Xa_f @ C))
    return m

if __name__ == '__main__':
    print('unitary err', np.linalg.norm(U.conj().T @ U - np.eye(16)))
    for b in ['B1', 'B2', 'B3']:
        print(b, {a: round(influence(U, a, b), 6) for a in sp_in.labels})
