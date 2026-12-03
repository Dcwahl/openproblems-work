"""Checks for step 1 and construction of the lifted unitary Ũ."""
import numpy as np
from qalg import *
import lift_step1 as L
from zigzag_example import U, psi, sp_in, sp_out

spK, N, PhiF, P = L.spK, L.N, L.PhiF, L.P
T = {'B1': L.T1, 'B2': L.T2, 'B3': L.T3}
d = {'B1': 2, 'B2': 2, 'B3': 4}

def hom_err(Tb, db):
    e = 0
    e = max(e, np.linalg.norm(sum(Tb[(x, x)] for x in range(db)) - np.eye(N)))
    for x in range(db):
        for y in range(db):
            e = max(e, np.linalg.norm(Tb[(x, y)].conj().T - Tb[(y, x)]))
            for z in range(db):
                e = max(e, np.linalg.norm(Tb[(x, y)] @ Tb[(y, z)] - Tb[(x, z)]))
                for w in range(db):
                    if w != y:
                        e = max(e, np.linalg.norm(Tb[(x, w)] @ Tb[(y, z)]))
    return e

for b in T: print('hom/unital err', b, hom_err(T[b], d[b]))
for b1 in T:
    for b2 in T:
        if b1 < b2:
            m = max(np.linalg.norm(A @ B - B @ A) for A in T[b1].values() for B in T[b2].values())
            print('commute', b1, b2, m)

def locality(Tb, labs_allowed):
    m = {}
    for lab in spK.labels:
        if lab in labs_allowed: continue
        dl = spK.d(lab)
        m[lab] = max(np.linalg.norm(A @ embed(Xl, spK, [lab]) - embed(Xl, spK, [lab]) @ A)
                     for A in Tb.values() for Xl in full_basis(dl))
    return m
print('B1 locality (should be 0 off A3,K1):', locality(T['B1'], ['A3', 'K1']))
print('B3 locality (should be 0 off A1,A2,K3):', locality(T['B3'], ['A1', 'A2', 'K3']))
print('B2 locality (should be 0 off A2,A3,K*):', locality(T['B2'], ['A2', 'A3', 'K1', 'K3', 'K0']))

# intertwining Θ_b(Y)(1⊗Φ) = (1⊗Φ) U†(Y⊗1)U
def mu(dd, x, y):
    m = np.zeros((dd, dd), dtype=complex); m[x, y] = 1; return m
ie = max(np.linalg.norm(T[b][(x, y)] @ PhiF - PhiF @ (U.conj().T @ embed(mu(d[b], x, y), sp_out, [b]) @ U))
         for b in T for x in range(d[b]) for y in range(d[b]))
print('intertwining err', ie)

# combined hom and Ũ
dB = 16
def Theta(xy):
    x, y = np.nonzero(xy)
    x, y = x[0], y[0]
    x1, x2, x3 = x // 8, (x // 4) % 2, x % 4
    y1, y2, y3 = y // 8, (y // 4) % 2, y % 4
    return T['B1'][(x1, y1)] @ T['B2'][(x2, y2)] @ T['B3'][(x3, y3)]
Ut, dFt = implement_hom(Theta, dB, N)
print('Ũ unitary err', np.linalg.norm(Ut @ Ut.conj().T - np.eye(N)), ' dim F~ =', dFt)

# channel comparison via Choi states (A1A2A3 = 8-dim)
Omega = np.eye(8).reshape(-1) / np.sqrt(8)        # |Ω> on R⊗A
def choi_from_isometry(Viso, dOut, dJunk):
    # Viso: A(8) -> Out(dOut)⊗Junk(dJunk); return Choi on R⊗Out
    st = np.kron(np.eye(8), Viso) @ Omega
    st = st.reshape(8, dOut, dJunk)
    return np.einsum('ioj,kpj->iokp', st, st.conj()).reshape(8 * dOut, 8 * dOut)
Vorig = U @ np.kron(np.eye(8), psi.reshape(2, 1))            # A -> B(16)⊗F(1)
Vlift = Ut @ PhiF @ np.kron(np.eye(8), psi.reshape(2, 1))     # A -> B(16)⊗F~
J0 = choi_from_isometry(Vorig, 16, 1)
J1 = choi_from_isometry(Vlift, 16, dFt)
print('Choi difference (original vs lifted):', np.linalg.norm(J0 - J1))
np.save('Ut.npy', Ut)
assert np.linalg.norm(J0 - J1) < 1e-9, 'lifted unitary does not reproduce the channel'
