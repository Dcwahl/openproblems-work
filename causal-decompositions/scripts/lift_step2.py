"""Step 2: peel b1, check U'' has C3 shape, lift D = A2⊗K3, assemble the full circuit, compare channels."""
import numpy as np
from qalg import *
import lift_step1 as L
from zigzag_example import U, psi, sp_in, sp_out, influence

Ut = np.load('Ut.npy')
spK = L.spK
dK1, dK3, dK0 = L.dK1, L.dK3, L.dK0
def mu(dd, x, y):
    m = np.zeros((dd, dd), dtype=complex); m[x, y] = 1; return m

# --- peel b1: Ũ1 on A3⊗K1 -> B1⊗R1
loc = {(x, y): local_part(L.T1[(x, y)], spK, ['A3', 'K1'])[0] for x in range(2) for y in range(2)}
U1, dR1 = implement_hom(lambda m: loc[tuple(a[0] for a in np.nonzero(m))], 2, 2 * dK1)
print('dim R1 =', dR1)
U1full = np.kron(np.kron(np.eye(4), U1), np.eye(dK3 * dK0))     # [A1,A2,A3,K1,K3,K0] -> [A1,A2,B1,R1,K3,K0]
V = Ut @ U1full.conj().T                                          # [A1,A2,B1,R1,K3,K0] -> [B1,B2,B3,F~]
sp_mid = Space([('A1', 2), ('A2', 2), ('B1', 2), ('R1', dR1), ('K3', dK3), ('K0', dK0)])
Vp = V @ perm_matrix(sp_mid, ['B1', 'A1', 'A2', 'R1', 'K3', 'K0']).conj().T
h = sp_mid.dim // 2
Upp = Vp[:h, :h]
print("V = 1_B1 ⊗ U'' err:", np.linalg.norm(Vp - np.kron(np.eye(2), Upp)))
dFt = Ut.shape[0] // 16
sp2_in = Space([('A1', 2), ('A2', 2), ('R1', dR1), ('K3', dK3), ('K0', dK0)])
sp2_out = Space([('B2', 2), ('B3', 4), ('Ft', dFt)])
for b in ['B2', 'B3']:
    print("U'' influence on", b, {a: round(influence(Upp, a, b, sp2_in, sp2_out), 8) for a in sp2_in.labels})

# --- C3 lifting with D = A2⊗K3. Reorder inputs to [A1, A2, K3, R1, K0]
sp3 = Space([('A1', 2), ('A2', 2), ('K3', dK3), ('R1', dR1), ('K0', dK0)])
Uq = Upp @ perm_matrix(sp3, sp2_in.labels)       # acts on sp3 ordering
dD = 2 * dK3
def Cq(b, x, y):
    return Uq.conj().T @ embed(mu(sp2_out.d(b), x, y), sp2_out, [b]) @ Uq
locL = {(x, y): local_part(Cq('B3', x, y), sp3, ['A1', 'A2', 'K3']) for x in range(4) for y in range(4)}
locR = {(x, y): local_part(Cq('B2', x, y), sp3, ['R1', 'K0', 'A2', 'K3']) for x in range(2) for y in range(2)}
print('locality errs', max(e for _, e in locL.values()), max(e for _, e in locR.values()))
spL = Space([('A1', 2), ('D', dD)]); spR = Space([('R1', dR1), ('K0', dK0), ('D', dD)])
TL = gen_algebra([s for (m, _) in locL.values() for s in slices(m, spL, ['A1'])])
TR = gen_algebra([s for (m, _) in locR.values() for s in slices(m, spR, ['R1', 'K0'])])
print('dim TL, TR', len(TL), len(TR), ' [TL,TR] =', max(np.linalg.norm(a @ b - b @ a) for a in TL for b in TR))
WL = wedderburn(TL, dD); WR = wedderburn(TR, dD)
print('TL blocks', [(b['k'], b['mult']) for b in WL], ' TR blocks', [(b['k'], b['mult']) for b in WR])
offL = np.cumsum([0] + [b['k'] for b in WL]); offR = np.cumsum([0] + [b['k'] for b in WR])
dKL, dKR = offL[-1], offR[-1]
base = {}
for j, bl in enumerate(WL):
    for l, br in enumerate(WR):
        pr = bl['units'][0][0] @ br['units'][0][0]
        w, v = np.linalg.eigh((pr + pr.conj().T) / 2)
        if (w > 0.5).sum(): base[(j, l)] = v[:, w > 0.5]
dK0p = max(v.shape[1] for v in base.values())
Phi2 = np.zeros((dKL * dKR * dK0p, dD), dtype=complex)
for (j, l), vecs in base.items():
    for i in range(WL[j]['k']):
        for k in range(WR[l]['k']):
            for r in range(vecs.shape[1]):
                ev = WL[j]['units'][i][0] @ WR[l]['units'][k][0] @ vecs[:, r]
                kv = np.zeros(dKL * dKR * dK0p, dtype=complex)
                kv[((offL[j] + i) * dKR + (offR[l] + k)) * dK0p + r] = 1
                Phi2 += np.outer(kv, ev.conj())
print("Phi' isometry err", np.linalg.norm(Phi2.conj().T @ Phi2 - np.eye(dD)), ' dims KL,KR,K0p =', dKL, dKR, dK0p)
piL = lambda s: L.pi(WL, offL, dKL, s)
piR = lambda s: L.pi(WR, offR, dKR, s)

def lift(m, do, pif, dk):
    Y = m.reshape(do, dD, do, dD)
    out = np.zeros((do * dk, do * dk), dtype=complex)
    for a in range(do):
        for c in range(do):
            out[a * dk:(a + 1) * dk, c * dk:(c + 1) * dk] = pif(Y[a, :, c, :])
    return out
ThL = {k: lift(m, 2, piL, dKL) for k, (m, _) in locL.items()}            # on A1⊗KL
ThR = {k: lift(m, dR1 * dK0, piR, dKR) for k, (m, _) in locR.items()}   # on R1⊗K0⊗KR
Ub3, dRL = implement_hom(lambda m: ThL[tuple(a[0] for a in np.nonzero(m))], 4, 2 * dKL)
Ub2, dRR = implement_hom(lambda m: ThR[tuple(a[0] for a in np.nonzero(m))], 2, dR1 * dK0 * dKR)
print('dims RL, RR =', dRL, dRR)

# --- assemble the whole circuit on a labelled state and compare channels
def apply(state, labs, gate, ins, outs):
    """state: tensor with axis labels labs; gate: matrix from ins (ordered) to outs (list of (label,dim))."""
    perm = [labs.index(l) for l in ins] + [i for i, l in enumerate(labs) if l not in ins]
    T = state.transpose(perm)
    din = int(np.prod([T.shape[i] for i in range(len(ins))]))
    rest_shape = T.shape[len(ins):]
    T = T.reshape(din, -1)
    T = gate @ T
    new_labs = [l for l, _ in outs] + [l for l in labs if l not in ins]
    return T.reshape([dd for _, dd in outs] + list(rest_shape)), new_labs

Omega = np.eye(8).reshape(2, 2, 2, 8) / np.sqrt(8)          # axes A1,A2,A3,R
st = np.einsum('abcr,e->abcre', Omega, psi); labs = ['A1', 'A2', 'A3', 'R', 'E']
st, labs = apply(st, labs, L.Phi, ['E'], [('K1', dK1), ('K3', dK3), ('K0', dK0)])
st, labs = apply(st, labs, U1, ['A3', 'K1'], [('B1', 2), ('R1', dR1)])
st, labs = apply(st, labs, Phi2, ['A2', 'K3'], [('KL', dKL), ('KR', dKR), ('K0p', dK0p)])
st, labs = apply(st, labs, Ub3, ['A1', 'KL'], [('B3', 4), ('RL', dRL)])
st, labs = apply(st, labs, Ub2, ['R1', 'K0', 'KR'], [('B2', 2), ('RR', dRR)])
keep = ['R', 'B1', 'B2', 'B3']
junk = [l for l in labs if l not in keep]
T = st.transpose([labs.index(l) for l in keep + junk]).reshape(8 * 16, -1)
J_circ = T @ T.conj().T
st0 = (U @ np.kron(np.eye(8), psi.reshape(2, 1))) @ np.eye(8) / np.sqrt(8)   # B(16) x R(8)
T0 = st0.reshape(2, 2, 4, 8).transpose(3, 0, 1, 2).reshape(8 * 16, 1)
J_orig = T0 @ T0.conj().T
print('FULL CIRCUIT vs original channel, Choi difference:', np.linalg.norm(J_circ - J_orig))
print('junk systems traced:', junk)
assert np.linalg.norm(J_circ - J_orig) < 1e-9, 'circuit does not reproduce the channel'
