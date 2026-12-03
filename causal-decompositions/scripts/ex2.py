"""Random test unitary for Fig 39 (#2) from a circuit with connectivity inside G (factor-type supports).
Inputs A1 (qubit), A2, A3, A4 (two qubits each); outputs B1 (qubit), B2, B3, B4 (two qubits each)."""
import numpy as np
from qalg import *
from liftlib import apply, influences
seq = [
    (haar(4), ['A2'], [('m2', 2), ('m4', 2)]),          # local unitaries hide the split
    (haar(4), ['A3'], [('j1', 2), ('j4', 2)]),
    (haar(4), ['A4'], [('k2', 2), ('k13', 2)]),
    (haar(4), ['m2', 'k2'], [('B2', 4)]),                # b2-gate      (a2,a4)
    (haar(4), ['k13', 'j1'], [('B1', 2), ('r1', 2)]),    # b1-gate      (a3,a4) ; r1 -> b3
    (haar(4), ['A1', 'j4'], [('kl', 2), ('kr', 2)]),     # beta-gate    (a1,a3) -> b3, b4
    (haar(4), ['r1', 'kl'], [('B3', 4)]),                # b3-gate
    (haar(4), ['m4', 'kr'], [('B4', 4)]),                # b4-gate
]
sp_in = Space([('A1', 2), ('A2', 4), ('A3', 4), ('A4', 4)])
sp_out = Space([('B1', 2), ('B2', 4), ('B3', 4), ('B4', 4)])
st = np.eye(128).reshape(2, 4, 4, 4, 128); labs = ['A1', 'A2', 'A3', 'A4', 'ref']
for g, ins, outs in seq: st, labs = apply(st, labs, g, ins, outs)
U = st.transpose([labs.index(l) for l in sp_out.labels + ['ref']]).reshape(128, 128)
if __name__ == '__main__':
    print('unitary err', np.linalg.norm(U.conj().T @ U - np.eye(128)))
    print(influences(U, sp_in, sp_out))
