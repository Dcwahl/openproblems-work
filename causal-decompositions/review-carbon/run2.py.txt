"""Fig 39 (#2): b1<-{3,4}, b2<-{2,4}, b3<-{1,3,4}, b4<-{1,2,3}."""
import memguard
import numpy as np, functools
print = functools.partial(print, flush=True)
from qalg import *
from liftlib import *
from ex2 import U, sp_in, sp_out
print('influences of test U:', influences(U, sp_in, sp_out))
print('step 1: lift A2 (b2 | b4)')
r1 = lift(U, sp_in, sp_out, ['A2'], 'B2', ['A4'], 'B4', ['A1', 'A3'], names=('M2', 'M4', 'M0'))
U1, si1, so1 = r1['Ut'], r1['sp_L'], r1['sp_outL']
print('step 2: lift A4 (b2 | b1+b3 group)')
r2 = lift(U1, si1, so1, ['A4'], {'B2': ['M2']}, None, {'B1': ['A3'], 'B3': ['A1', 'A3']}, None, free=('F',), names=('K2', 'K13', 'K0'))
Ub2, dR2, U2, si2, so2 = peel(r2['Ut'], r2['sp_L'], r2['sp_outL'], 'B2', ['M2', 'K2'], 'R2')
print('step 3: lift A3 (b1 | b4, extend b3)')
r3 = lift(U2, si2, so2, ['A3'], 'B1', ['K13'], 'B4', ['A1', 'M4'], other='B3', Wo=['A1', 'K13'], free=('F',), names=('J1', 'J4', 'J0'))
Ub1, dR1, U3, si3, so3 = peel(r3['Ut'], r3['sp_L'], r3['sp_outL'], 'B1', ['K13', 'J1'], 'R1')
print('  influences:', influences(U3, si3, so3))
print('step 4: lift A1 x J4 (b3 | b4)')
r4 = lift(U3, si3, so3, ['A1', 'J4'], 'B3', ['R1', 'J0'], 'B4', ['M4'], free=('F',), names=('KL', 'KR', 'K0b'))
Ub3, dR3, U4, si4, so4 = peel(r4['Ut'], r4['sp_L'], r4['sp_outL'], 'B3', ['R1', 'J0', 'KL'], 'R3')
Ub4, dR4, U5, si5, so5 = peel(U4, si4, so4, 'B4', ['M4', 'KR'], 'R4')
L = lambda r, n: (n, r['sp_L'].d(n))
gates = [
    ('a2-gate', r1['Phi'], ['A2'], [L(r1, 'M2'), L(r1, 'M4'), L(r1, 'M0')]),
    ('a4-gate', r2['Phi'], ['A4'], [L(r2, 'K2'), L(r2, 'K13'), L(r2, 'K0')]),
    ('b2-gate', Ub2, ['M2', 'K2'], [('B2', 4), ('R2', dR2)]),
    ('a3-gate', r3['Phi'], ['A3'], [L(r3, 'J1'), L(r3, 'J4'), L(r3, 'J0')]),
    ('b1-gate', Ub1, ['K13', 'J1'], [('B1', 2), ('R1', dR1)]),
    ('beta-gate', r4['Phi'], ['A1', 'J4'], [L(r4, 'KL'), L(r4, 'KR'), L(r4, 'K0b')]),
    ('b3-gate', Ub3, ['R1', 'J0', 'KL'], [('B3', 4), ('R3', dR3)]),
    ('b4-gate', Ub4, ['M4', 'KR'], [('B4', 4), ('R4', dR4)]),
]
st, labs = np.eye(128).reshape(128, 2, 4, 4, 4) / np.sqrt(128), ['Ref', 'A1', 'A2', 'A3', 'A4']
wire = {a: {a} for a in ['A1', 'A2', 'A3', 'A4']}
for name, g, ins, outs in gates:
    st, labs = apply(st, labs, g, ins, outs)
    s = set().union(*[wire[i] for i in ins])
    for o, _ in outs: wire[o] = s
keep = ['Ref', 'B1', 'B2', 'B3', 'B4']; junk = [l for l in labs if l not in keep]
Tm = st.transpose([labs.index(l) for l in keep + junk]).reshape(128 * 128, -1)
T0 = (U / np.sqrt(128)).T.reshape(128 * 128, 1)
# ||XX^† - YY^†||_F^2 = ||X^†X||^2 + ||Y^†Y||^2 - 2||Y^†X||^2  (never forms the 16384x16384 Choi matrices)
d2 = np.linalg.norm(Tm.conj().T @ Tm) ** 2 + np.linalg.norm(T0.conj().T @ T0) ** 2 - 2 * np.linalg.norm(T0.conj().T @ Tm) ** 2
print('FULL CIRCUIT vs original channel, Choi difference via Gram identity (cancellation-limited, ~1e-8 is zero):', np.sqrt(max(d2, 0)), ' junk:', junk, ' Tm shape', Tm.shape)
res = np.linalg.norm(Tm - T0 @ (T0.conj().T @ Tm) / (T0.conj().T @ T0))
print('pure-channel residual ||Tm - T0 (T0^† Tm)/|T0|^2|| =', res)
print('circuit connectivity:', {b: sorted(wire[b]) for b in ['B1', 'B2', 'B3', 'B4']})
assert res < 1e-9, 'circuit does not reproduce the channel'
assert {b: sorted(wire[b]) for b in ['B1', 'B2', 'B3', 'B4']} == {'B1': ['A3', 'A4'], 'B2': ['A2', 'A4'], 'B3': ['A1', 'A3', 'A4'], 'B4': ['A1', 'A2', 'A3']}, 'connectivity differs from Fig. 39'
