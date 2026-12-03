"""Step 1 of the zigzag proof, numerically: split E (Lemma 2), lift b1,b3, extend b2 (Lemma 3)."""
import numpy as np
from qalg import *
from zigzag_example import U, psi, sp_in, sp_out

def mu(d, x, y):
    m = np.zeros((d, d), dtype=complex); m[x, y] = 1; return m

dB = {'B1': 2, 'B2': 2, 'B3': 4}
def C_orig(b, x, y):
    return U.conj().T @ embed(mu(dB[b], x, y), sp_out, [b]) @ U

# local parts and E-supports
def local_gens(b, labs):
    out = []
    for x in range(dB[b]):
        for y in range(dB[b]):
            loc, err = local_part(C_orig(b, x, y), sp_in, labs)
            assert err < 1e-9, (b, err)
            out.append(loc)
    return out

loc1 = local_gens('B1', ['A3', 'E'])          # on A3⊗E
loc3 = local_gens('B3', ['A1', 'A2', 'E'])    # on A1⊗A2⊗E
sl1 = [s for g in loc1 for s in slices(g, sp_in.sub(['A3', 'E']), ['A3'])]
sl3 = [s for g in loc3 for s in slices(g, sp_in.sub(['A1', 'A2', 'E']), ['A1', 'A2'])]
S1 = gen_algebra(sl1); S3 = gen_algebra(sl3)
print('dim S1, S3:', len(S1), len(S3), ' [S1,S3] =', max(np.linalg.norm(a @ b - b @ a) for a in S1 for b in S3))

dE = 2
W1 = wedderburn(S1, dE); W3 = wedderburn(S3, dE)
print('S1 blocks', [(b['k'], b['mult']) for b in W1], ' S3 blocks', [(b['k'], b['mult']) for b in W3])

# Lemma 2: Phi : E -> K1 ⊗ K3 ⊗ K0
off1 = np.cumsum([0] + [b['k'] for b in W1]); off3 = np.cumsum([0] + [b['k'] for b in W3])
dK1, dK3 = off1[-1], off3[-1]
base = {}
for j, b1 in enumerate(W1):
    for l, b3 in enumerate(W3):
        pr = b1['units'][0][0] @ b3['units'][0][0]
        w, v = np.linalg.eigh((pr + pr.conj().T) / 2)
        vecs = v[:, w > 0.5]
        if vecs.shape[1]: base[(j, l)] = vecs
rmax = max(v.shape[1] for v in base.values())
dK0 = 2 * rmax   # multiple of d_B2 = 2
Phi = np.zeros((dK1 * dK3 * dK0, dE), dtype=complex)
cols = []
for (j, l), vecs in base.items():
    for i in range(W1[j]['k']):
        for k in range(W3[l]['k']):
            for r in range(vecs.shape[1]):
                e_vec = W1[j]['units'][i][0] @ W3[l]['units'][k][0] @ vecs[:, r]
                kv = np.zeros(dK1 * dK3 * dK0, dtype=complex)
                kv[((off1[j] + i) * dK3 + (off3[l] + k)) * dK0 + r] = 1
                Phi += np.outer(kv, e_vec.conj())
print('Phi isometry err', np.linalg.norm(Phi.conj().T @ Phi - np.eye(dE)), ' dims K1,K3,K0 =', dK1, dK3, dK0)

def pi(Wb, off, dK, s):
    out = np.zeros((dK, dK), dtype=complex)
    for j, bl in enumerate(Wb):
        u = bl['units']; tr = np.trace(u[0][0]).real
        for i in range(bl['k']):
            for i2 in range(bl['k']):
                out[off[j] + i, off[j] + i2] = np.trace(u[0][i] @ s @ u[i2][0]) / tr
    return out

pi1 = lambda s: pi(W1, off1, dK1, s)
pi3 = lambda s: pi(W3, off3, dK3, s)
K1 = np.kron(np.eye(dK1), np.eye(dK3 * dK0))
# intertwining checks Phi s = (pi(s)⊗1)Phi
e1 = max(np.linalg.norm(Phi @ s - np.kron(pi1(s), np.eye(dK3 * dK0)) @ Phi) for s in S1)
e3 = max(np.linalg.norm(Phi @ s - np.kron(np.kron(np.eye(dK1), pi3(s)), np.eye(dK0)) @ Phi) for s in S3)
print('intertwining errs', e1, e3)

spK = Space([('A1', 2), ('A2', 2), ('A3', 2), ('K1', dK1), ('K3', dK3), ('K0', dK0)])
N = spK.dim
PhiF = np.kron(np.eye(8), Phi)          # 1_{A1A2A3} ⊗ Phi : sp_in -> spK
P = PhiF @ PhiF.conj().T

def lift_local(x, sp_loc, outer, Elab, pifun):
    """x on sp_loc (= outer ⊗ E); apply 1⊗pi on the E factor -> operator on outer ⊗ K."""
    do = sp_loc.sub(outer).dim
    Y = x.reshape(do, dE, do, dE)
    dk = pifun(np.eye(dE)).shape[0]
    out = np.zeros((do * dk, do * dk), dtype=complex)
    for a in range(do):
        for c in range(do):
            out[a * dk:(a + 1) * dk, c * dk:(c + 1) * dk] = pifun(Y[a, :, c, :])
    return out

def Theta1(x, y):
    loc, _ = local_part(C_orig('B1', x, y), sp_in, ['A3', 'E'])
    return embed(lift_local(loc, sp_in.sub(['A3', 'E']), ['A3'], 'E', pi1), spK, ['A3', 'K1'])

def Theta3(x, y):
    loc, _ = local_part(C_orig('B3', x, y), sp_in, ['A1', 'A2', 'E'])
    return embed(lift_local(loc, sp_in.sub(['A1', 'A2', 'E']), ['A1', 'A2'], 'E', pi3), spK, ['A1', 'A2', 'K3'])

T1 = {(x, y): Theta1(x, y) for x in range(2) for y in range(2)}
T3 = {(x, y): Theta3(x, y) for x in range(4) for y in range(4)}
# relative commutant B = (T1 ∨ T3)' ∩ L(A2 A3 K)
basisW2K = [embed(m, spK, ['A2', 'A3', 'K1', 'K3', 'K0']) for m in full_basis(spK.sub(['A2', 'A3', 'K1', 'K3', 'K0']).dim)]
Brel = commutant_within(list(T1.values()) + list(T3.values()), basisW2K)
print('dim of relative commutant B:', len(Brel))
# P in B ?
cP = max(np.linalg.norm(P @ t - t @ P) for t in list(T1.values()) + list(T3.values()))
print('[P, lifted] =', cP)
Pp = np.eye(N) - P
corner = span_basis([Pp @ b @ Pp for b in Brel])
blocks = wedderburn(corner, N)
print('P^perp B P^perp blocks (size k, mult):', [(b['k'], b['mult']) for b in blocks])
assert all(b['k'] % 2 == 0 for b in blocks)

def theta(x, y):
    out = np.zeros((N, N), dtype=complex)
    for bl in blocks:
        t = bl['k'] // 2
        for s in range(t):
            out += bl['units'][x * t + s][y * t + s]
    return out

def Theta2(x, y):
    return PhiF @ C_orig('B2', x, y) @ PhiF.conj().T + theta(x, y)

T2 = {(x, y): Theta2(x, y) for x in range(2) for y in range(2)}
