"""crown.md §7, Remark 4: qubit-site data meeting all six arc constraints (§5) with axes that are NOT pairwise orthogonal
or parallel: n_x = e_x, n_y = e_y, n_z = (1/2, 0, sqrt3/2).  Construction by Gemini 4 Neon (2026-12-09).
V0|0> = |Phi+>_{13} |phi+>_{2456},  V0|1> = |Psi+>_{13} |phi->_{2456},  V = V0 U^dag with U = exp(-i pi/4 X), where
phi+- = (a + w^{+-1} b + w^{-+1} c)/sqrt6 span the 4-qubit singlets, a = |0110>+|1001>, b = |0011>+|1100>,
c = |0101>+|1010> (qubits ordered 2,4,5,6) and w = exp(2 pi i/3)."""
import itertools, numpy as np
w = np.exp(2j * np.pi / 3)
def place(A, sA, B, sB):
    out = np.zeros([2] * 6, complex)
    for ia in itertools.product((0, 1), repeat=len(sA)):
        for ib in itertools.product((0, 1), repeat=len(sB)):
            idx = [0] * 6
            for s, t in zip(sA, ia): idx[s - 1] = t
            for s, t in zip(sB, ib): idx[s - 1] = t
            out[tuple(idx)] = A[ia] * B[ib]
    return out
def four(strs):
    t = np.zeros([2] * 4, complex)
    for s in strs: t[tuple(int(ch) for ch in s)] += 1
    return t
Phi = np.diag([1, 1]).astype(complex) / np.sqrt(2); Psi = np.array([[0, 1], [1, 0]], complex) / np.sqrt(2)
a, b, c = four(['0110', '1001']), four(['0011', '1100']), four(['0101', '1010'])
php, phm = (a + w * b + w ** 2 * c) / np.sqrt(6), (a + w ** 2 * b + w * c) / np.sqrt(6)
X = np.array([[0, 1], [1, 0]], complex); U = (np.eye(2) - 1j * X) / np.sqrt(2)
V = np.stack([place(Phi, (1, 3), php, (2, 4, 5, 6)).ravel(), place(Psi, (1, 3), phm, (2, 4, 5, 6)).ravel()], 1) @ U.conj().T
assert np.linalg.norm(V.conj().T @ V - np.eye(2)) < 1e-12
P = [X, np.array([[0, -1j], [1j, 0]]), np.diag([1., -1])]
ax = {'x': np.array([1, 0, 0.]), 'y': np.array([0, 1, 0.]), 'z': np.array([.5, 0, np.sqrt(3) / 2])}
arcs = {(3, 4, 5): 'x', (6, 1, 2): 'x', (1, 2, 3): 'y', (4, 5, 6): 'y', (5, 6, 1): 'z', (2, 3, 4): 'z'}
T = V.reshape([2] * 6 + [2])
def Lam(A, O):          # Tr_{complement of A}(V O V^dag)
    keep = [s - 1 for s in A]; rest = [s - 1 for s in range(1, 7) if s not in A]; perm = keep + rest + [6]
    Ta = np.einsum('...k,lk->...l', T, O).transpose(perm).reshape(8, -1); Tb = T.transpose(perm).reshape(8, -1)
    return Ta @ Tb.conj().T
for A, g in arcs.items():
    n = ax[g]; e1 = np.cross(n, [0, 1, 0] if abs(n[1]) < .9 else [1, 0, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1)
    leak = max(np.abs(Lam(A, sum(t * s for t, s in zip(e, P)))).max() for e in (e1, e2))
    seen = np.abs(np.linalg.eigvalsh(Lam(A, sum(t * s for t, s in zip(n, P))))).sum()
    assert leak < 1e-12 and abs(seen - 2) < 1e-12, (A, leak, seen)
    print(f"arc {A}: sees only the n_{g} component (leak {leak:.1e}), with full contrast ||Lambda(n.sigma)||_1 = {seen:.6f}")
print("angles between axes (deg):", {k: round(float(np.degrees(np.arccos(ax[k[0]] @ ax[k[1]]))), 6) for k in ('xy', 'yz', 'xz')})
print("all checks passed")
