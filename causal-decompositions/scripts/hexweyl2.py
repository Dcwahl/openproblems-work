"""Hexagon Weyl code over Z_n without dense 6-site matrices (product operators applied site by site).
Checks that every arc knows exactly a maximal abelian algebra, then restricts the code to 2-dim subspaces C
split by the three arc bases (found with qalg) and reports the exact three-cut axis configurations.
usage: hexweyl2.py n [seed]"""
import memguard
import sys, itertools, numpy as np
import qalg
n = int(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
rng = np.random.default_rng(seed)
w = np.exp(2j*np.pi/n); X = np.roll(np.eye(n), 1, axis=0).astype(complex); Z = np.diag([w**j for j in range(n)]); I = np.eye(n)
Xi = np.linalg.inv(X)
site = {1: (Z, X, Z), 2: (Xi, X, Z), 3: (Z, X, X), 4: (Z, X, Z), 5: (Xi, X, Z), 6: (Z, X, X)}
arc = {c: [((c-2) % 6)+1, c, (c % 6)+1] for c in range(1, 7)}
def rep(c, k): return {s: site[s][k] for s in arc[c]}
def mul(A, B): return {s: A.get(s, I) @ B.get(s, I) for s in range(1, 7)}
def inv(A): return {s: np.linalg.inv(m) for s, m in A.items()}
def apply(A, psi):            # psi: (..., n,n,n,n,n,n) with the last 6 axes = sites 1..6
    for s, m in A.items():
        ax = psi.ndim - 7 + s
        psi = np.moveaxis(np.tensordot(m, psi, axes=([1], [ax])), 0, ax)
    return psi
Zb1, Zb4 = rep(1, 0), rep(4, 0); Xb2, Xb5 = rep(2, 1), rep(5, 1); Yb3, Yb6 = rep(3, 2), rep(6, 2)
stabs = [mul(Zb1, inv(Zb4)), mul(Xb2, inv(Xb5)), mul(Yb3, inv(Yb6)), mul(mul(inv(Yb3), Xb2), Zb1)]
# joint +1 eigenspace via group-average projectors
def P(psi):
    for S in stabs:
        acc = psi.copy(); cur = psi
        for k in range(1, n): cur = apply(S, cur); acc = acc + cur
        psi = acc / n
    return psi
R = (rng.normal(size=(n*n + 4,) + (n,)*6) + 1j*rng.normal(size=(n*n + 4,) + (n,)*6))
Qr = P(R).reshape(n*n + 4, -1).T
u, s, _ = np.linalg.svd(Qr, full_matrices=False); r = int((s > 1e-8*s[0]).sum())
print('code (stabiliser +1 space) dim', r, '(expect n^2 =', n*n, ')'); Q = u[:, :r]
def logical(A): return Q.conj().T @ apply(A, Q.T.reshape((r,) + (n,)*6)).reshape(r, -1).T
LZ, LX, LY = logical(Zb1), logical(Xb2), logical(Yb3)
for nm, L in [('Z', LZ), ('X', LX), ('Y', LY)]: assert np.linalg.norm(L @ L.conj().T - np.eye(r)) < 1e-8, nm
print('check Zb4=Zb1, Xb5=Xb2, Yb6=Yb3 on code:', [round(np.linalg.norm(logical(a) - b), 10) for a, b in [(Zb4, LZ), (Xb5, LX), (Yb6, LY)]])
# gauge: commutant of {LZ, LX}; random Hermitian element; eigenspaces of multiplicity n = gauge sectors
Ms = [np.kron(M, np.eye(r)) - np.kron(np.eye(r), M.T) for M in (LZ, LX)]
gw, gv = np.linalg.eigh(sum(m.conj().T @ m for m in Ms)); comm = [gv[:, i].reshape(r, r) for i in range(r*r) if gw[i] < 1e-8]
print('commutant dim', len(comm))
Hc = sum(rng.normal()*(c + c.conj().T) + rng.normal()*1j*(c - c.conj().T) for c in comm); cw, cv = np.linalg.eigh(Hc)
grp = [cv[:, np.abs(cw - e) < 1e-6] for e in np.unique(np.round(cw, 7))]
Vsub = [g for g in grp if g.shape[1] == n][0]; V = Q @ Vsub          # n^6 x n, a logical qudit
Lz, Lx, Ly = (Vsub.conj().T @ L @ Vsub for L in (LZ, LX, LY))
print('logical relations: Lz Lx = w^k Lx Lz, k =', [k for k in range(n) if np.linalg.norm(Lz@Lx - w**k*Lx@Lz) < 1e-8],
      '; Ly ~ Lx^a Lz^b with (a,b) =', [(a, b) for a in range(n) for b in range(n)
      if abs(abs(np.trace(np.linalg.matrix_power(Lx, a) @ np.linalg.matrix_power(Lz, b) @ Ly.conj().T)) - n) < 1e-6])
def knowledge(Vc, c):
    D = Vc.shape[1]; sites = arc[c]; rest = [s for s in range(1, 7) if s not in sites]
    T = Vc.T.reshape([D] + [n]*6); M = T.transpose([0] + sites + rest).reshape(D, n**3, n**3)
    K = np.einsum('lar,mbr->ablm', M.conj(), M).reshape(n**6, D*D)       # rows (a,b): matrices <l|V^dag E_ab V|m>
    uu, ss, vh = np.linalg.svd(K, full_matrices=False); rk = int((ss > 1e-9*ss[0]).sum())
    return rk, [vh[i].reshape(D, D) for i in range(rk)]                    # span of knowledge matrices (D x D)
print('arc knowledge dims on the logical qudit (n = exactly a MASA):', {c: knowledge(V, c)[0] for c in range(1, 7)})
# eigenbases of the three logical operators: each arc's knowledge should be diagonal in one of them
def eigbasis(L):
    ev, U = np.linalg.eig(L); U, _ = np.linalg.qr(U); return U
Bz, Bx, By = eigbasis(Lz), eigbasis(Lx), eigbasis(Ly)
for c in range(1, 7):
    rk, mats = knowledge(V, c)
    offd = {nm: max(np.abs(B.conj().T @ m @ B - np.diag(np.diag(B.conj().T @ m @ B))).max() for m in mats) for nm, B in [('Z', Bz), ('X', Bx), ('Y', By)]}
    print(f'  arc {c}: knowledge diagonal in basis', min(offd, key=offd.get), f'(off-diag {min(offd.values()):.1e})')
# 2-dim subspaces split by all three bases
Pa = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1])]
subsets = [Rr for k in range(1, n//2 + 1) for Rr in itertools.combinations(range(n), k)]
proj = lambda B, Rr: B[:, list(Rr)] @ B[:, list(Rr)].conj().T
found = {}
for R1 in subsets:
    for R2 in subsets:
        for R3 in subsets:
            Ps = [proj(Bz, R1), proj(Bx, R2), proj(By, R3)]
            A = qalg.gen_algebra(Ps)
            if len(A) == n*n: continue
            for bl in qalg.wedderburn(A, n):
                if bl['k'] != 2: continue
                E = bl['units']; wv, vv = np.linalg.eigh((E[0][0] + E[0][0].conj().T)/2); v0 = vv[:, -1]
                C = np.stack([v0, E[1][0] @ v0], 1); C, _ = np.linalg.qr(C)
                if not all(abs(np.trace(C.conj().T @ p @ C) - 1) < 1e-6 and np.linalg.norm(p @ C - C @ (C.conj().T @ p @ C)) < 1e-6 for p in Ps):
                    continue
                VC = V @ C; axes = []; ok = True
                for c in range(1, 7):
                    rk, mats = knowledge(VC, c)
                    Hs = []
                    for m in mats:
                        for h in ((m + m.conj().T)/2, (m - m.conj().T)/2j): Hs.append([np.real(np.trace(p @ h)) for p in Pa])
                    uu, ss, vh = np.linalg.svd(np.array(Hs)); nb = int((ss > 1e-7*ss[0]).sum())
                    if rk != 2 or nb != 1: ok = False; break
                    axes.append(vh[0])
                if not ok: continue
                A3 = np.array(axes[:3]); G = A3 @ A3.T
                key = (round(abs(G[0, 1]), 4), round(abs(G[0, 2]), 4), round(abs(G[1, 2]), 4), int(np.sign(np.round(G[0, 1]*G[0, 2]*G[1, 2], 8))))
                opp = [round(abs(axes[c] @ axes[c+3]), 6) for c in range(3)]
                if key not in found:
                    found[key] = (R1, R2, R3); print('  exact 3-cut solution: |cos12|,|cos13|,|cos23|,sign =', key, ' opposite arcs agree', opp, ' subsets', (R1, R2, R3), flush=True)
                    np.save(f'hexweyl2_n{n}_VC_{len(found)}.npy', VC); np.save(f'hexweyl2_n{n}_ax_{len(found)}.npy', A3)
print('n =', n, ': distinct exact configurations', sorted(found))
assert found, 'no exact three-cut configuration found'
