"""SU(2)-covariant circuit reps: sites carry spins j_s, gates are random SU(2)-invariant 2-site unitaries (random phase on each
coupled-spin sector). X,Y,Z commute with global SU(2), so each multiplicity space M_J (highest-weight vectors of total spin J)
carries a rep of H that is EXACTLY realizable. For 2-dim M_J we report the xi's: three non-scalar xi's = a realizable three-cut
qubit instance. usage: su2circ.py seed"""
import sys, itertools, numpy as np
rng = np.random.default_rng(int(sys.argv[1]))
dg = lambda u: u.conj().T
def spin_ops(j):
    m = np.arange(j, -j - 1, -1); dd = len(m)
    Jz = np.diag(m).astype(complex); Jp = np.zeros((dd, dd), complex)
    for k in range(1, dd): Jp[k - 1, k] = np.sqrt(j * (j + 1) - m[k] * (m[k] + 1))
    return [(Jp + dg(Jp)) / 2, (Jp - dg(Jp)) / 2j, Jz]
def kron_list(ms):
    out = np.ones((1, 1), complex)
    for m in ms: out = np.kron(out, m)
    return out
def run(spins):
    dims = [int(2 * j + 1) for j in spins]; D = int(np.prod(dims))
    ops = [spin_ops(j) for j in spins]
    def site_op(s, A):
        return kron_list([A if t == s else np.eye(dims[t]) for t in range(6)])
    Stot = [sum(site_op(s, ops[s][a]) for s in range(6)) for a in range(3)]
    S2 = sum(A @ A for A in Stot)
    def gate(s, t):
        """random SU(2)-invariant unitary on sites s,t (0-indexed), embedded"""
        a, b = ops[s], ops[t]; da, db = dims[s], dims[t]
        loc2 = sum(np.kron(a[k], np.eye(db)) + np.kron(np.eye(da), b[k]) for k in range(3))
        L2 = sum(M @ M for M in [np.kron(a[k], np.eye(db)) + np.kron(np.eye(da), b[k]) for k in range(3)])
        w, v = np.linalg.eigh(L2); kk = np.round((-1 + np.sqrt(1 + 4 * np.maximum(w, 0))) / 2 * 2) / 2
        ph = {k: np.exp(2j * np.pi * rng.random()) for k in set(kk)}
        U2 = v @ np.diag([ph[k] for k in kk]) @ dg(v)
        # embed U2 on (s,t)
        T = np.eye(D, dtype=complex).reshape(dims + [D])
        T = np.moveaxis(T, [s, t], [0, 1]); sh = T.shape
        T = (U2 @ T.reshape(da * db, -1)).reshape(sh)
        return np.moveaxis(T, [0, 1], [s, t]).reshape(D, D)
    # sites 1..6 -> 0..5 ; tau1 (6,1) phi2 (1,2) tau3 (2,3) phi1 (3,4) tau2 (4,5) phi3 (5,6)
    G = {'tau1': gate(5, 0), 'phi2': gate(0, 1), 'tau3': gate(1, 2), 'phi1': gate(2, 3), 'tau2': gate(3, 4), 'phi3': gate(4, 5)}
    X = dg(G['phi2']) @ G['tau1']; Y = dg(G['phi3']) @ G['tau2']; Z = dg(G['phi1']) @ G['tau3']
    # highest-weight spaces
    res = []
    w, v = np.linalg.eigh(S2 + 1e-3 * Stot[2])        # split by S^2 and S_z
    Jtot = sum(spins)
    for J in np.arange(Jtot, -0.1, -1 if Jtot == int(Jtot) else -1)[:]:
        pass
    Js = sorted(set(np.round((-1 + np.sqrt(1 + 4 * np.maximum(np.linalg.eigvalsh(S2), 0))) / 2 * 2) / 2))
    for J in Js:
        target = J * (J + 1) + 1e-3 * J
        idx = np.where(abs(w - target) < 1e-6)[0]
        if len(idx) == 0: continue
        B = v[:, idx]                                   # basis of M_J (S^2=J(J+1), S_z=J)
        x, y, z = (dg(B) @ M @ B for M in (X, Y, Z))
        assert max(np.linalg.norm(dg(B) @ M @ B @ dg(B) @ dg(M) @ B - np.eye(len(idx))) for M in (X, Y, Z)) < 1e-8
        res.append((J, len(idx), x, y, z))
    return res
def nonscalar(m):
    k = m.shape[0]; return np.linalg.norm(m - np.trace(m) / k * np.eye(k))
found = 0
for spins in itertools.product([0, 0.5, 1], repeat=6):
    if np.prod([2 * j + 1 for j in spins]) > 729: continue
    if sum(1 for j in spins if j > 0) < 3: continue
    for (J, m, x, y, z) in run(spins):
        if m != 2: continue
        xi = [z @ dg(y) @ dg(z) @ y, x @ dg(z) @ dg(x) @ z, y @ dg(x) @ dg(y) @ x]
        ns = [nonscalar(q) for q in xi]
        rel = np.linalg.norm(y @ x @ dg(y) @ z @ y - x @ z @ dg(x) @ y @ x)
        if min(ns) > 1e-6:
            found += 1
            print('THREE-CUT 2-dim M_J:', spins, 'J=', J, 'nonscalar(xi)=', np.round(ns, 3), 'rel', '%.1e' % rel, flush=True)
            np.save(f'su2_threecut_{found}.npy', np.array([x, y, z]))
            if found >= 5: sys.exit()
print('done; three-cut 2-dim multiplicity spaces found:', found)
