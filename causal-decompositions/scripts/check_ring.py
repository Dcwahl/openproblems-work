"""Numpy-only checker for the ring ("staircase") formulation of crown case #8.

An instance is an array [x, y, z] of K x K unitaries. It is a valid pass-through instance when
    y x y^+ z y  =  x z x^+ y x  =  z y z^+ x z.
A solution (saved by ring8.py / ring8k.py with nN = 1) is a real parameter vector encoding an isometry
V : C^K -> (C^d)^6 and six two-site unitaries tau1{6,1}, tau2{4,5}, tau3{2,3}, phi1{3,4}, phi2{1,2}, phi3{5,6}.
The script recomputes, independently of the torch optimiser,
  * the optimiser's cost (the twelve conditions phi_j T_a V = T_{a+e} V D_j(a), normalised as in ring8.py), and
  * the three reduced "staircase" conditions  tau1 V = phi2 V x,  tau2 V = phi3 V y,  tau3 V = phi1 V z.

usage:
  check_ring.py INSTANCE.npy                              relations and commutator invariants
  check_ring.py INSTANCE.npy SOLUTION.npy d [MAXCOST]     also evaluate a solution; exit 1 if cost > MAXCOST
  check_ring.py --tensor INST1 SOL1 INST2 SOL2 d [MAX]    tensor product of two solutions (site dimension d*d)
"""
import sys, itertools, numpy as np

dg = lambda u: u.conj().T
bonds = {'tau1': [6, 1], 'tau2': [4, 5], 'tau3': [2, 3], 'phi1': [3, 4], 'phi2': [1, 2], 'phi3': [5, 6]}
order = ['tau1', 'tau2', 'tau3', 'phi1', 'phi2', 'phi3']
flipbit = {1: 2, 2: 0, 3: 1}            # phi_j flips bit a_{j-1}: j=1 -> a3, j=2 -> a1, j=3 -> a2 (0-based)


def Rd(x, y, z):
    K = x.shape[0]
    return {(0, 0, 0): np.eye(K), (1, 0, 0): x, (0, 1, 0): y, (0, 0, 1): z, (0, 1, 1): z @ y, (1, 0, 1): x @ z,
            (1, 1, 0): y @ x, (1, 1, 1): y @ x @ dg(y) @ z @ y}


def relations(x, y, z):
    A = y @ x @ dg(y) @ z @ y; B = x @ z @ dg(x) @ y @ x; C = z @ y @ dg(z) @ x @ z
    return max(np.linalg.norm(A - B), np.linalg.norm(A - C))


def xis(x, y, z):
    return [z @ dg(y) @ dg(z) @ y, x @ dg(z) @ dg(x) @ z, y @ dg(x) @ dg(y) @ x]


def so3_angle(u):
    """rotation angle (degrees, in [0, 180]) of a 2x2 unitary acting by conjugation; 0 iff u is a scalar"""
    v = u / np.sqrt(np.linalg.det(u))
    return float(np.degrees(2 * np.arccos(np.clip(abs(np.trace(v)) / 2, 0, 1))))


def dist_scalar(u):
    K = u.shape[0]
    return float(np.sqrt(max(np.linalg.norm(u) ** 2 - abs(np.trace(u)) ** 2 / K, 0)))


def polar(X):
    u, s, vh = np.linalg.svd(X, full_matrices=False); return u @ vh


def unpack(p, K, d):
    DV = d ** 6; shapes = [('V', (DV, K))] + [(nm, (d * d, d * d)) for nm in order]
    out, o = {}, 0
    for nm, (a, b) in shapes:
        sz = a * b; X = p[o:o + sz].reshape(a, b) + 1j * p[o + sz:o + 2 * sz].reshape(a, b); o += 2 * sz
        out[nm] = polar(X)
    assert o == len(p), 'parameter vector does not match (K, d); nN must be 1'
    return out


def app(U, T, axes):
    T = np.moveaxis(T, axes, list(range(len(axes)))); sh = T.shape
    return np.moveaxis((U @ T.reshape(U.shape[1], -1)).reshape(sh), list(range(len(axes))), axes)


def act_logical(m, T):          # (V m): contract the logical index (axis 0) with m
    return np.einsum('fe,f...->e...', m, T)


def cost(g, xyz, d):
    x, y, z = xyz; K = x.shape[0]; R = Rd(x, y, z)
    Vt = g['V'].T.reshape([K] + [d] * 6)
    TV = {}
    for a in itertools.product((0, 1), repeat=3):
        T = Vt
        for i, nm in enumerate(['tau1', 'tau2', 'tau3']):
            if a[i]: T = app(g[nm], T, bonds[nm])
        TV[a] = T
    c, n = 0, 0
    for j in (1, 2, 3):
        for a in itertools.product((0, 1), repeat=3):
            if a[flipbit[j]]: continue
            ap = list(a); ap[flipbit[j]] = 1; ap = tuple(ap)
            lhs = app(g[f'phi{j}'], TV[a], bonds[f'phi{j}'])
            rhs = act_logical(dg(R[ap]) @ R[a], TV[ap])
            c += (abs(lhs - rhs) ** 2).sum(); n += 1
    return c / (2 * n)


def staircase(g, xyz, d):
    x, y, z = xyz; K = x.shape[0]
    Vt = g['V'].T.reshape([K] + [d] * 6)
    out = []
    for tau, phi, m in (('tau1', 'phi2', x), ('tau2', 'phi3', y), ('tau3', 'phi1', z)):
        lhs = app(g[tau], Vt, bonds[tau]); rhs = app(g[phi], act_logical(m, Vt), bonds[phi])
        out.append(float(np.linalg.norm(lhs - rhs)))
    return out


def describe(xyz, name):
    x, y, z = xyz; K = x.shape[0]
    print(f'{name}: K={K}  relation residual {relations(x, y, z):.1e}')
    if K == 2:
        print('  SO(3) angles of xi1, xi2, xi3 (0 = trivial):', [round(so3_angle(u), 4) for u in xis(x, y, z)])
    else:
        print('  distance of xi1, xi2, xi3 from scalars:', [round(dist_scalar(u), 4) for u in xis(x, y, z)])


def report(g, xyz, d, name, maxcost):
    K = xyz[0].shape[0]
    c = cost(g, xyz, d)
    print(f'  {name}: d={d}  isometry err {np.linalg.norm(dg(g["V"]) @ g["V"] - np.eye(K)):.1e}  cost {c:.10g}'
          f'  staircase residuals {[f"{r:.1e}" for r in staircase(g, xyz, d)]}')
    if maxcost is not None and not c <= maxcost:
        print(f'FAIL: cost {c:.3e} > {maxcost:.1e}'); sys.exit(1)
    return c


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '--tensor':
        i1, s1, i2, s2, d = a[1], a[2], a[3], a[4], int(a[5]); mx = float(a[6]) if len(a) > 6 else None
        A, B = np.load(i1), np.load(i2); K1, K2 = A.shape[1], B.shape[1]
        g1, g2 = unpack(np.load(s1), K1, d), unpack(np.load(s2), K2, d)
        report(g1, A, d, 'factor 1', mx); report(g2, B, d, 'factor 2', mx)
        D2 = d * d
        V1 = g1['V'].reshape([d] * 6 + [K1]); V2 = g2['V'].reshape([d] * 6 + [K2])
        V = np.einsum('abcdefk,ghijlmn->agbhcidjelfmkn', V1, V2).reshape(D2 ** 6, K1 * K2)
        g = {'V': V}
        for nm in order:   # site i of the product = (site i of copy 1, site i of copy 2)
            U = np.einsum('pqrs,tuvw->ptqurvsw', g1[nm].reshape(d, d, d, d), g2[nm].reshape(d, d, d, d))
            g[nm] = U.reshape(D2 * D2, D2 * D2)
        xyz = np.array([np.kron(A[i], B[i]) for i in range(3)])
        describe(xyz, 'tensor-product instance')
        report(g, xyz, D2, 'tensor-product circuit', mx)
    else:
        xyz = np.load(a[0]); describe(xyz, a[0])
        if len(a) > 1:
            d = int(a[2]); mx = float(a[3]) if len(a) > 3 else None
            report(unpack(np.load(a[1]), xyz.shape[1], d), xyz, d, a[1], mx)
