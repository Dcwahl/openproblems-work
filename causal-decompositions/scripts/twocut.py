"""Every qubit instance with at most two non-scalar xi's is in R_ex, with site dimension d = 2 (crown.md, Theorem 7).

For qubits, "at most two-cut" means that some pair of x, y, z commutes or anticommutes. The ring is symmetric under
the site map s -> s + 4 (mod 6), which permutes the three staircase conditions cyclically; so the special pair can be
taken to be (y, z), on the conditions  tau2 V = phi3 V y  (sites 4, 5, 6)  and  tau3 V = phi1 V z  (sites 2, 3, 4).

Case A, y and z anticommute. Then (up to phases and a change of basis) y = iX, z = iZ and x = u = a + i(bX + cY + dZ)
in SU(2), and the pass-through relations hold iff ac = bd. Ring data: the 4-qubit code on sites 1, 2, 4, 6 with
stabilizers X1X2X4X6, Z1Z2Z4Z6, Z1Z2, Z3, Z5, logical Xbar = X4X6 and Zbar = Z2Z4, and
    tau2 = iX (x) 1 {4,5},  phi3 = 1 (x) X {5,6}        phi3^+ tau2 = i X4 X6
    tau3 = iZ (x) 1 {2,3},  phi1 = 1 (x) Z {3,4}        phi1^+ tau3 = i Z2 Z4
    phi2 = (CNOT_{1->2} (u (x) 1) CNOT_{1->2})^+ {1,2},  tau1 = diag(1, 1, c22, c11) {6,1},  c = X u^+ X u,
and c is diagonal exactly when ac = bd. (phi2^+ decodes sites 1, 2, applies u to site 1 and re-encodes; when site 6 is 1,
site 1 carries -Zbar, so phi2^+ acts as Xbar u Xbar, and tau1 first applies the correction.)
Case B, y and z commute. If y or z is a scalar, put the logical qubit on site 2 (shared by the x and z conditions) or on
site 6 (shared by x and y). Otherwise y, z are diagonal and non-scalar in a common basis, and the relations force x to be
diagonal or anti-diagonal there; a repetition code on sites 2 and 6 does it.

The script checks, in order:
  1. symbolically (sympy; Groebner reduction, i as a symbol J with J^2 = -1): the relations <=> ac = bd in case A,
     case A's ring data satisfy the three staircase conditions for all (a, b, c, d) with ac = bd and a^2+b^2+c^2+d^2 = 1,
     the dichotomy of case B, and case B's ring data;
  2. exactly (over Q(i, sqrt 5)): ring data for the four finite 2T instances fg_octa_2, fg_octa_6, fg_icosa_2,
     fg_icosa_7, from the exact triples that the stored float arrays round (checked to 1e-12);
  3. in floats, with check_ring.py: the same recipe applied to every qubit instance in data/instances that has a
     commuting or anticommuting pair (twelve-term cost at most 1e-28; gates unitary and V an isometry to 1e-12), and
     that the others are three-cut;
  4. the same for random instances of every case, rotated and conjugated at random.

usage: twocut.py
"""
import os, sys, glob, itertools
import numpy as np
import sympy as sp

import check_ring as CR

HERE = os.path.dirname(os.path.abspath(__file__))
J = sp.Symbol('J')                                   # the imaginary unit in the symbolic checks; J^2 = -1
E2 = sp.eye(2)
CN = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
kron = sp.kronecker_product
GMAP = {'tau1': 'tau2', 'tau2': 'tau3', 'tau3': 'tau1', 'phi2': 'phi3', 'phi3': 'phi1', 'phi1': 'phi2'}


def paulis(i):
    return (sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -i], [i, 0]]), sp.Matrix([[1, 0], [0, -1]]))


# ---------------------------------------------------------------- sites, gates, codes (work for sympy and numpy)

def bits(i):                     # index into (C^2)^6, site 1 most significant
    return tuple((i >> (6 - s)) & 1 for s in range(1, 7))


def index(b):
    return sum(v << (6 - s) for s, v in zip(range(1, 7), b))


def app2(U, Vm, a, b):
    """Apply the 4x4 gate U on sites (a, b) (first tensor factor = site a) to a 64 x K sympy matrix."""
    out = sp.zeros(Vm.rows, Vm.cols)
    for i in range(64):
        bi = list(bits(i)); col_in = 2 * bi[a - 1] + bi[b - 1]
        for p, q in itertools.product((0, 1), repeat=2):
            amp = U[2 * p + q, col_in]
            if amp == 0:
                continue
            bo = bi.copy(); bo[a - 1], bo[b - 1] = p, q
            j = index(bo)
            for k in range(Vm.cols):
                out[j, k] += amp * Vm[i, k]
    return out


def rotate_sites(Vm):
    """Site s -> s + 4 (mod 6): maps the bonds tau1 -> tau2 -> tau3 -> tau1 and phi2 -> phi3 -> phi1 -> phi2."""
    out = sp.zeros(Vm.rows, Vm.cols)
    for i in range(64):
        b = bits(i); nb = [0] * 6
        for s in range(1, 7):
            nb[(s + 3) % 6] = b[s - 1]
        out[index(nb), :] = Vm[i, :]
    return out


def ket(on):                      # basis vector with the given sites set to 1
    v = sp.zeros(64, 1); v[index(tuple(1 if s in on else 0 for s in range(1, 7)))] = 1
    return v


CODE4 = ket(()) + ket((1, 2, 4, 6)), ket((4, 6)) + ket((1, 2))       # |0bar>, |1bar> (norm sqrt 2 each)
CODE4 = CODE4[0].row_join(CODE4[1])
REP26 = ket(()).row_join(ket((2, 6)))                                  # |k>_2 |k>_6
SITE2 = ket(()).row_join(ket((2,)))
SITE6 = ket(()).row_join(ket((6,)))


def onsite(m, first):             # 4x4: the 2x2 m on the first (or second) site of a bond
    return kron(m, E2) if first else kron(E2, m)


def gates_A(u, uH, ax, ay, az, i, c):
    X, Y, Z = paulis(i)
    return {'V': CODE4,
            'tau2': ay * onsite(i * X, True), 'phi3': onsite(X, False),
            'tau3': az * onsite(i * Z, True), 'phi1': onsite(Z, False),
            'phi2': CN * kron(uH, E2) * CN,                     # = (CN (u (x) 1) CN)^+
            'tau1': ax * sp.diag(1, 1, c[1, 1], c[0, 0])}


def gates_B(x, y, z, kind, X):
    """Canonical data in case B (phi = U^-1, i.e. U^+ for unitary U). kind: 'y scalar', 'z scalar', 'diagonal' or 'antidiagonal' (x in the common basis)."""
    one = sp.eye(4)
    if kind == 'y scalar':        # logical qubit on site 2: x by phi2^+ on {1,2}, z by tau3 on {2,3}
        return {'V': SITE2, 'tau1': one, 'phi2': onsite(x, False).inv(), 'tau2': y[0, 0] * one, 'phi3': one,
                'tau3': onsite(z, True), 'phi1': one}
    if kind == 'z scalar':        # logical qubit on site 6: x by tau1 on {6,1}, y by phi3^+ on {5,6}
        return {'V': SITE6, 'tau1': onsite(x, True), 'phi2': one, 'tau2': one, 'phi3': onsite(y, False).inv(),
                'tau3': z[0, 0] * one, 'phi1': one}
    g = {'V': REP26, 'tau2': one, 'phi3': onsite(sp.diag(y[0, 0], y[1, 1]), False).inv(),
         'tau3': onsite(sp.diag(z[0, 0], z[1, 1]), True), 'phi1': one}
    if kind == 'diagonal':
        g.update(tau1=onsite(sp.diag(x[0, 0], x[1, 1]), True), phi2=one)
    else:                         # x anti-diagonal: tau1 applies x to site 6, phi2^+ flips site 2
        g.update(tau1=onsite(x, True), phi2=onsite(X, False))
    return g


def residuals(g, x, y, z):
    V = g['V']; out = []
    for tau, phi, m in (('tau1', 'phi2', x), ('tau2', 'phi3', y), ('tau3', 'phi1', z)):
        out.append(app2(g[tau], V, *CR.bonds[tau]) - app2(g[phi], V * m, *CR.bonds[phi]))
    return out


# ---------------------------------------------------------------- 1. symbolic proofs

def reducer(gens, syms):
    G = sp.groebner(gens, *syms, order='grevlex')
    return lambda e: G.reduce(sp.expand(e))[1] == 0


def symbolic():
    a, b, c, d = sp.symbols('a b c d')
    X, Y, Z = paulis(J)
    hX = lambda M: M.T.subs(J, -J)                           # conjugate transpose with J -> -J (a..d real)
    u = a * E2 + J * (b * X + c * Y + d * Z); uH = hX(u)
    nrm = a**2 + b**2 + c**2 + d**2
    # case A, the relations: r1 = r3 identically, and r1 - r2 = -4(ac - bd) u when |u| = 1
    zero = reducer([nrm - 1, J**2 + 1], (a, b, c, d, J))
    y, z = J * X, J * Z; yH, zH = -y, -z
    r1, r2, r3 = y * u * yH * z * y, u * z * uH * y * u, z * y * zH * u * z
    assert all(zero(e) for e in r1 - r3)
    assert all(zero(e) for e in r1 - r2 + 4 * (a * c - b * d) * u)
    print('1a. y = iX, z = iZ, x = u in SU(2): r1 = r3 and r1 - r2 = -4(ac - bd) u, so the relations hold iff ac = bd')
    # case A, the ring data, for all u with ac = bd (and arbitrary phases ax, ay, az)
    ax, ay, az = sp.symbols('ax ay az')
    zeroA = reducer([nrm - 1, a * c - b * d, J**2 + 1], (a, b, c, d, J, ax, ay, az))
    cmat = (X * uH * X * u).applyfunc(sp.expand)
    assert zeroA(cmat[0, 1]) and zeroA(cmat[1, 0]), 'X u^+ X u is diagonal when ac = bd'
    assert zeroA(cmat[0, 0] * cmat[0, 0].subs(J, -J) - 1) and zeroA(cmat[1, 1] * cmat[1, 1].subs(J, -J) - 1)
    # the formula in crown.md: X u^+ X u = (a^2 + b^2 - c^2 - d^2) + 2i(ac - bd) Y + 2i(ad + bc) Z (identically)
    form = (a**2 + b**2 - c**2 - d**2) * E2 + 2 * J * (a * c - b * d) * Y + 2 * J * (a * d + b * c) * Z
    assert all(zero(e) for e in X * uH * X * u - form)
    g = gates_A(u, uH, ax, ay, az, J, cmat)
    for nm in CR.order:              # unitary (for unit ax, ay, az)
        U = g[nm].subs({ax: 1, ay: 1, az: 1})
        assert all(zeroA(e) for e in hX(U) * U - sp.eye(4)), nm
    V = g['V']
    assert V.T * V == 2 * E2
    for r in residuals(g, ax * u, ay * J * X, az * J * Z):
        assert all(zeroA(e) for e in r)
    print('1b. case A: the 4-qubit-code ring data satisfy the staircase conditions whenever ac = bd')
    # case B: y, z diagonal with y = diag(p, 1/p), z = diag(q, 1/q) (times phases)
    p, q = sp.symbols('p q')
    zero = reducer([nrm - 1, J**2 + 1], (a, b, c, d, J, p, q))
    y, z = sp.diag(p, 1 / p), sp.diag(q, 1 / q)
    r1, r2, r3 = y * u * y.inv() * z * y, u * z * uH * y * u, z * y * z.inv() * u * z
    assert all(zero(sp.numer(sp.together(e))) for e in r1 - r3)
    s = b**2 + c**2
    e00 = sp.together((r1 - r2)[0, 0] * p * q)
    assert zero(sp.numer(e00) - sp.denom(e00) * (a + J * d) * s * (1 - p**2) * (1 - q**2))
    print('1c. y, z diagonal: (r1 - r2)_00 = (a + id)(b^2 + c^2)(1 - p^2)(1 - q^2)/(pq), so if y, z are not scalars,'
          ' x is diagonal (b = c = 0) or anti-diagonal (a = d = 0)')
    # case B, the ring data (polynomial identities in the entries; unitarity is clear)
    m = sp.symbols('m0:4'); x = sp.Matrix(2, 2, m); y0, y1, z0, z1 = sp.symbols('y0 y1 z0 z1')
    yd, zd = sp.diag(y0, y1), sp.diag(z0, z1)
    for kind, xx, yy, zz in (('y scalar', x, y0 * E2, zd * 0 + sp.Matrix(2, 2, sp.symbols('n0:4'))),
                             ('z scalar', x, sp.Matrix(2, 2, sp.symbols('n0:4')), z0 * E2),
                             ('diagonal', sp.diag(m[0], m[3]), yd, zd),
                             ('antidiagonal', sp.Matrix([[0, m[1]], [m[2], 0]]), yd, zd)):
        g = gates_B(xx, yy, zz, kind, X)
        assert all(sp.numer(sp.together(sp.expand(e))) == 0 for r in residuals(g, xx, yy, zz) for e in r), kind
    print('1d. case B: ring data for a scalar y, a scalar z, and the diagonal and anti-diagonal cases')


# ---------------------------------------------------------------- 2. the four 2T instances, exactly

S5 = sp.sqrt(5)


def recognise(v, tol=1e-12):
    """The element of Q(i, sqrt 5) with denominator 8 closest to the complex float v."""
    def real(t):
        best = min(((abs(t - (round(8 * t - q * np.sqrt(5)) + q * np.sqrt(5)) / 8), round(8 * t - q * np.sqrt(5)), q)
                    for q in range(-8, 9)))
        assert best[0] < tol, t
        return sp.Rational(best[1], 8) + sp.Rational(best[2], 8) * S5
    return real(v.real) + sp.I * real(v.imag)


def nz(e):
    return sp.expand(sp.radsimp(sp.expand(e))) != 0


def exact_2T(name):
    xyz = [sp.Matrix(2, 2, [recognise(v) for v in m.ravel()]) for m in
           np.load(os.path.join(HERE, '..', 'data', 'instances', name + '.npy'))]
    x, y, z = xyz
    X, Y, Z = paulis(sp.I)
    for m in xyz:
        assert not any(nz(e) for e in m.H * m - E2) and not nz(m.det() - 1)
    assert not any(nz(e) for e in y * x * y.H * z * y - x * z * x.H * y * x)
    assert not any(nz(e) for e in x * z * x.H * y * x - z * y * z.H * x * z)
    G = {tuple(sp.expand(e) for e in E2): E2}; front = [E2]
    while front:
        new = []
        for M in front:
            for gg in xyz:
                N = (gg * M).applyfunc(lambda e: sp.expand(sp.radsimp(e)))
                if tuple(N) not in G:
                    G[tuple(N)] = N; new.append(N)
        front = new
    tr = [sp.expand(M.trace()) for M in G.values()]
    assert len(G) == 24 and tr.count(2) == 1 and tr.count(-2) == 1 and tr.count(0) == 6, 'image is not 2T'
    anti = [k for k in range(3) if not any(nz(e) for e in xyz[(k + 1) % 3] * xyz[(k + 2) % 3]
                                           + xyz[(k + 2) % 3] * xyz[(k + 1) % 3])]
    k = anti[0]
    t0, t1, t2 = xyz[k:] + xyz[:k]
    w = sp.symbols('w0:4'); W = sp.Matrix(2, 2, w)          # W t1 = iX W, W t2 = iZ W
    eqs = list(W * t1 - sp.I * X * W) + list(W * t2 - sp.I * Z * W)
    ns = sp.Matrix([[sp.expand(e).coeff(v) for v in w] for e in eqs]).nullspace(simplify=True)
    assert len(ns) == 1
    W = sp.Matrix(2, 2, [sp.expand(sp.radsimp(e)) for e in ns[0]])
    lw = sp.expand((W.H * W)[0, 0])
    assert not any(nz(e) for e in W.H * W - lw * E2) and lw > 0
    u = (W * t0 * W.H / lw).applyfunc(lambda e: sp.expand(sp.radsimp(e)))
    c = (X * u.H * X * u).applyfunc(sp.expand)
    assert c[0, 1] == 0 and c[1, 0] == 0
    g = gates_A(u, u.H, 1, 1, 1, sp.I, c)
    g['V'] = CODE4 * W
    for _ in range(k):
        g = {('V' if nm == 'V' else GMAP[nm]): M for nm, M in g.items()}
        g['V'] = rotate_sites(g['V'])
    for nm in CR.order:
        assert not any(nz(e) for e in g[nm].H * g[nm] - sp.eye(4)), nm
    V = g['V']; lam = sp.expand(sp.radsimp((V.H * V)[0, 0]))
    assert not any(nz(e) for e in V.H * V - lam * E2) and lam > 0
    assert not any(nz(e) for r in residuals(g, x, y, z) for e in r)
    print(f'   {name}: image 2T (order 24); {"xyz"[(k + 1) % 3]}, {"xyz"[(k + 2) % 3]} anticommute;'
          f' u = {(2 * u).tolist()}/2; exact ring data, V^+V = {lam} * 1 before normalising')


# ---------------------------------------------------------------- 3. every two-cut qubit instance, in floats

def npm(M):
    return np.array(sp.N(M, 20).tolist(), dtype=complex) if isinstance(M, sp.MatrixBase) else M


def frame(a, b):
    """W in SU(2) with W a W^+ = iX and W b W^+ = iZ, for anticommuting traceless a, b in SU(2)."""
    P = [npm(m) for m in paulis(sp.I)]
    na = np.array([np.trace(a @ s).imag / 2 for s in P]); nb = np.array([np.trace(b @ s).imag / 2 for s in P])
    Rm = np.array([na, np.cross(nb, na), nb])               # rows map to e_x, e_y, e_z; det +1
    A = np.vstack([np.kron(np.eye(2), s.T) - np.kron(sum(Rm[j, i] * P[j] for j in range(3)), np.eye(2))
                   for i, s in enumerate(P)])
    W = np.linalg.svd(A)[2][-1].conj().reshape(2, 2)
    return W / np.sqrt(np.linalg.det(W))


def build_float(xyz, tol=1e-9):
    """Ring data (numpy) for a qubit instance with a commuting or anticommuting pair, or None if three-cut."""
    X, Y, Z = (npm(m) for m in paulis(sp.I))
    for k in range(3):
        t = [xyz[(k + j) % 3] for j in range(3)]
        anti = np.linalg.norm(t[1] @ t[2] + t[2] @ t[1]) < tol
        comm = np.linalg.norm(t[1] @ t[2] - t[2] @ t[1]) < tol
        if anti or comm:
            break
    else:
        return None
    su = lambda m: m / np.sqrt(np.linalg.det(m))
    if anti:
        W = frame(su(t[1]), su(t[2]))
        tw = [W @ m @ W.conj().T for m in t]
        u = su(tw[0]); ax = tw[0][0, 0] / u[0, 0] if abs(u[0, 0]) > 0.1 else tw[0][0, 1] / u[0, 1]
        ay, az = tw[1][0, 1] / 1j, tw[2][0, 0] / 1j
        c = X @ u.conj().T @ X @ u
        assert abs(c[0, 1]) < 1e-8, 'X u^+ X u not diagonal'
        g = {nm: npm(M) for nm, M in gates_A(sp.Matrix(u), sp.Matrix(u.conj().T), ax, ay, az, sp.I,
                                              sp.Matrix(np.diag(np.diag(c)))).items()}
        g['V'] = npm(CODE4) @ W / np.sqrt(2)
        kind = 'A'
    else:
        sc = lambda m: np.linalg.norm(m - m[0, 0] * np.eye(2)) < tol
        if sc(t[1]) or sc(t[2]):
            kind = 'y scalar' if sc(t[1]) else 'z scalar'; W = np.eye(2)
        else:
            gap = lambda m: abs(np.diff(np.linalg.eigvals(m))[0])
            W = np.linalg.eig(t[1] if gap(t[1]) >= gap(t[2]) else t[2])[1].conj().T
            W = np.linalg.qr(W.conj().T)[0].conj().T
            kind = 'diagonal' if abs((W @ t[0] @ W.conj().T)[0, 1]) < tol else 'antidiagonal'
        tw = [W @ m @ W.conj().T for m in t]
        g = gates_B(*(sp.Matrix(m) for m in tw), kind, sp.Matrix(X))
        g = {nm: npm(M) for nm, M in g.items()}
        g['V'] = g['V'] @ W / np.sqrt(np.linalg.norm(g['V'][:, 0]) ** 2)
    for _ in range(k):
        g = {('V' if nm == 'V' else GMAP[nm]): M for nm, M in g.items()}
        g['V'] = npm(rotate_sites(sp.Matrix(g['V'])))
    for nm in CR.order:
        assert np.linalg.norm(g[nm].conj().T @ g[nm] - np.eye(4)) < 1e-12, nm + ' not unitary'
    assert np.linalg.norm(g['V'].conj().T @ g['V'] - np.eye(2)) < 1e-12, 'V not an isometry'
    return g, kind, k


def synthetic(rng, n=3):
    """Random instances of every case (and every rotation), with random phases and a random change of basis."""
    X, Y, Z = (npm(m) for m in paulis(sp.I))
    def haar():
        q, r = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
        return q * (np.diag(r) / abs(np.diag(r)))
    ph = lambda: np.exp(2j * np.pi * rng.random())
    diag = lambda: np.diag([ph(), ph()])
    out = []
    for _ in range(n):
        b, d = rng.normal(size=2); a = rng.normal(); c = b * d / a           # ac = bd
        u = a * np.eye(2) + 1j * (b * X + c * Y + d * Z); u /= np.sqrt(np.linalg.det(u))
        out.append(('A', [ph() * u, ph() * 1j * X, ph() * 1j * Z]))
        out.append(('B y scalar', [haar(), ph() * np.eye(2), haar()]))
        out.append(('B z scalar', [haar(), haar(), ph() * np.eye(2)]))
        out.append(('B diagonal', [diag(), diag(), diag()]))
        out.append(('B antidiagonal', [X @ diag(), diag(), diag()]))
    res = []
    for kind, t in out:
        W = haar(); k = int(rng.integers(3))
        t = [W @ m @ W.conj().T for m in t]
        t = t[3 - k:] + t[:3 - k]                                            # the special pair moves cyclically
        x, y, z = t; dg = lambda m: m.conj().T
        r1, r2, r3 = y @ x @ dg(y) @ z @ y, x @ z @ dg(x) @ y @ x, z @ y @ dg(z) @ x @ z
        assert np.linalg.norm(r1 - r2) < 1e-12 and np.linalg.norm(r2 - r3) < 1e-12, kind
        res.append((kind, np.array(t)))
    return res


if __name__ == '__main__':
    symbolic()
    print('2. the finite 2T instances, in exact arithmetic over Q(i, sqrt 5)')
    for nm in ('fg_octa_2', 'fg_octa_6', 'fg_icosa_2', 'fg_icosa_7'):
        exact_2T(nm)
    print('3. every qubit instance in data/instances, in floats (check_ring.py)')
    n2 = 0
    for f in sorted(glob.glob(os.path.join(HERE, '..', 'data', 'instances', '*.npy'))):
        xyz = np.load(f)
        if xyz.shape[1] != 2:
            continue
        nm = os.path.basename(f)[:-4]
        r = build_float(list(xyz))
        if r is None:
            cuts = [np.linalg.norm(m @ n - n @ m) > 1e-6 and np.linalg.norm(m @ n + n @ m) > 1e-6
                    for m, n in ((xyz[0], xyz[1]), (xyz[1], xyz[2]), (xyz[2], xyz[0]))]
            assert all(cuts)
            print(f'   {nm}: three-cut (no pair commutes or anticommutes)')
            continue
        g, kind, k = r; n2 += 1
        CR.report(g, xyz, 2, f'{nm} [case {kind}, rotated {k}]', 1e-28)
    print('4. random instances of each case, rotated and conjugated at random')
    for kind, xyz in synthetic(np.random.default_rng(2026)):
        g, kind2, k = build_float(list(xyz))
        c = CR.cost(g, xyz, 2)
        assert c < 1e-26 and max(CR.staircase(g, xyz, 2)) < 1e-12, (kind, kind2, c)
        print(f'   {kind:15s} -> case {kind2:13s} rotated {k}: cost {c:.1e}')
    print(f'all checks passed ({n2} stored instances with a commuting or anticommuting pair)')
