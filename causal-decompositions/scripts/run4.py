"""Fig 38 (#4): three lifts + peels, then assemble the circuit and compare channels."""
import numpy as np
from qalg import *
from liftlib import *
from ex4 import U, sp_in, sp_out

print('step 1')
r1 = lift(U, sp_in, sp_out, ['A4'], 'B1', ['A3'], 'B4', ['A1', 'A2'], other='B2', Wo=['A2', 'A3'], names=('K1', 'K4', 'K0'))
Ub1, dR1, U2, si2, so2 = peel(r1['Ut'], r1['sp_L'], r1['sp_outL'], 'B1', ['A3', 'K1'], 'R1')
print('  influences after peel:', influences(U2, si2, so2))
print('step 2')
r2 = lift(U2, si2, so2, ['A2'], 'B3', ['A1'], 'B2', ['R1', 'K4', 'K0'], other='B4', Wo=['A1', 'K4'], free=('F',), names=('L3', 'L2', 'L0'))
Ub3, dR3, U3, si3, so3 = peel(r2['Ut'], r2['sp_L'], r2['sp_outL'], 'B3', ['A1', 'L3'], 'R3')
print('  influences after peel:', influences(U3, si3, so3))
print('step 3')
r3 = lift(U3, si3, so3, ['K4', 'L2'], 'B4', ['R3', 'L0'], 'B2', ['R1', 'K0'], free=('F',), names=('KL', 'KR', 'K0b'))
Ub4, dR4, U4, si4, so4 = peel(r3['Ut'], r3['sp_L'], r3['sp_outL'], 'B4', ['R3', 'L0', 'KL'], 'R4')
Ub2, dR2, U5, si5, so5 = peel(U4, si4, so4, 'B2', ['R1', 'K0', 'KR'], 'R2')
sL1, sL2, sL3 = r1['sp_L'], r2['sp_L'], r3['sp_L']
gates = [  # (name, matrix, inputs, outputs)
    ('a4-gate', r1['Phi'], ['A4'], [('K1', sL1.d('K1')), ('K4', sL1.d('K4')), ('K0', sL1.d('K0'))]),
    ('a3-gate', Ub1, ['A3', 'K1'], [('B1', 2), ('R1', dR1)]),
    ('a2-gate', r2['Phi'], ['A2'], [('L3', sL2.d('L3')), ('L2', sL2.d('L2')), ('L0', sL2.d('L0'))]),
    ('a1-gate', Ub3, ['A1', 'L3'], [('B3', 2), ('R3', dR3)]),
    ('beta-gate', r3['Phi'], ['K4', 'L2'], [('KL', sL3.d('KL')), ('KR', sL3.d('KR')), ('K0b', sL3.d('K0b'))]),
    ('b4-gate', Ub4, ['R3', 'L0', 'KL'], [('B4', 2), ('R4', dR4)]),
    ('b2-gate', Ub2, ['R1', 'K0', 'KR'], [('B2', 2), ('R2', dR2)]),
]
Omega = np.eye(16).reshape(16, 2, 2, 2, 2) / 4
st, labs = Omega, ['Ref', 'A1', 'A2', 'A3', 'A4']
for name, g, ins, outs in gates:
    st, labs = apply(st, labs, g, ins, outs)
keep = ['Ref', 'B1', 'B2', 'B3', 'B4']; junk = [l for l in labs if l not in keep]
Tm = st.transpose([labs.index(l) for l in keep + junk]).reshape(16 * 16, -1)
J_circ = Tm @ Tm.conj().T
T0 = (U @ np.eye(16) / 4).T.reshape(16 * 16, 1)      # rows (Ref, B) : entry U[b, ref]/4
J_orig = T0 @ T0.conj().T
print('FULL CIRCUIT vs original channel, Choi difference:', np.linalg.norm(J_circ - J_orig), ' junk:', junk)
# connectivity of the circuit: which inputs reach which outputs
reach = {}
src = {'A1': {'A1'}, 'A2': {'A2'}, 'A3': {'A3'}, 'A4': {'A4'}}
wire = dict((k, set(v)) for k, v in src.items())
for name, g, ins, outs in gates:
    s = set().union(*[wire[i] for i in ins])
    for o, _ in outs: wire[o] = s
print('circuit connectivity:', {b: sorted(wire[b]) for b in ['B1', 'B2', 'B3', 'B4']})
assert np.linalg.norm(J_circ - J_orig) < 1e-9, 'circuit does not reproduce the channel'
assert {b: sorted(wire[b]) for b in ['B1', 'B2', 'B3', 'B4']} == {'B1': ['A3', 'A4'], 'B2': ['A2', 'A3', 'A4'], 'B3': ['A1', 'A2'], 'B4': ['A1', 'A2', 'A4']}, 'connectivity differs from Fig. 38'
