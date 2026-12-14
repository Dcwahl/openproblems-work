"""Weight-free F_unc of a lattice polygon (Route 1).
Y = smooth toric surface refining the normal fan of Omega; D = D_Omega nef; Pic(Y) with its intersection form and K.
F_unc(L) = max{chi(A) : A in Pic(Y), A.D = L},  chi(A) = 1 + (A^2 - K.A)/2.
By the lattice-path formula, cap_Omega(t) <= max_{0<=L<=t} F_unc(L) (and F_unc does not depend on the refinement).
Exact: integer Gram matrix, level set parametrised by a unimodular change of basis, Fincke-Pohst enumeration of the
ellipsoid {chi >= lower bound} (floating point with a safety margin; candidates evaluated exactly)."""
import math
from fractions import Fraction as Fr
from math import gcd, floor, ceil, sqrt
import numpy as np
from polylib import hull, pick, prim


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def smooth_fan(V):
    n = len(V)
    rays = []
    for i in range(n):
        p, q = V[i], V[(i + 1) % n]
        d = prim((q[0] - p[0], q[1] - p[1]))
        rays.append((-d[1], d[0]))                       # inner normal
    rays.sort(key=lambda r: math.atan2(r[1], r[0]))
    out = []
    for i in range(len(rays)):
        u, v = rays[i], rays[(i + 1) % len(rays)]
        out.append(u)
        stack = [(u, v)]
        ins = []
        # refine cone (u,v): insert lattice points of the half-open parallelogram until unimodular
        def refine(u, v):
            d = det(u, v)
            assert d > 0
            if d == 1:
                return []
            for s_num in range(0, d):
                for t_num in range(1, d):
                    x = (s_num * u[0] + t_num * v[0]); y = (s_num * u[1] + t_num * v[1])
                    if x % d == 0 and y % d == 0:
                        w = prim((x // d, y // d))
                        return refine(u, w) + [w] + refine(w, v)
            raise RuntimeError
        out += refine(u, v)
    return out


def toric_data(V):
    V = hull([tuple(v) for v in V])
    rays = smooth_fan(V)
    r = len(rays)
    a = [-min(rh[0] * x + rh[1] * y for x, y in V) for rh in rays]
    c = [det(rays[i - 1], rays[(i + 1) % r]) for i in range(r)]
    for i in range(r):
        assert det(rays[i], rays[(i + 1) % r]) == 1
        s = (rays[i - 1][0] + rays[(i + 1) % r][0], rays[i - 1][1] + rays[(i + 1) % r][1])
        assert s == (c[i] * rays[i][0], c[i] * rays[i][1])
    # full intersection matrix on D_0..D_{r-1}
    Ifull = np.zeros((r, r), dtype=object)
    for i in range(r):
        Ifull[i, i] = -c[i]
        Ifull[i, (i + 1) % r] += 1
        Ifull[(i + 1) % r, i] += 1
    if r == 3:
        Ifull = np.array([[1, 1, 1], [1, 1, 1], [1, 1, 1]], dtype=object)
    # basis D_2..D_{r-1}; express D_0, D_1 via dual basis of (rho_0, rho_1)
    r0, r1 = rays[0], rays[1]
    dt = det(r0, r1)
    assert dt == 1
    m0 = (r1[1], -r1[0])        # <m0, r0> = det(r0, r1) = 1, <m0, r1> = 0
    m1 = (-r0[1], r0[0])        # <m1, r1> = det(r0, r1) = 1, <m1, r0> = 0
    n = r - 2
    T = np.zeros((r, n), dtype=object)   # D_i = sum_j T[i,j] B_j
    for j in range(n):
        T[j + 2, j] = 1
        T[0, j] = -(m0[0] * rays[j + 2][0] + m0[1] * rays[j + 2][1])
        T[1, j] = -(m1[0] * rays[j + 2][0] + m1[1] * rays[j + 2][1])
    # Gram on the basis B_j = D_{j+2}
    G = np.array([[int(Ifull[i + 2, j + 2]) for j in range(n)] for i in range(n)], dtype=object)
    Kc = -sum(T[i] for i in range(r))
    Dc = sum(a[i] * T[i] for i in range(r))
    # sanity: D.D_i = lattice length of the face with normal rho_i, via full matrix (relations hold in Pic)
    ip = lambda x, y: int(np.dot(x, np.dot(G, y)))
    for i in range(r):
        Di = T[i]
        assert ip(Dc, Di) == sum(a[k] * Ifull[k, i] for k in range(r))
    B, A2, I = pick(V)
    assert ip(Dc, Dc) == A2 and -ip(Kc, Dc) == B and ip(Kc, Kc) == 12 - r, (ip(Dc, Dc), A2, -ip(Kc, Dc), B, ip(Kc, Kc), r)
    return G, Kc, Dc, rays


def unimodular_reduce(g):
    """integer vector g -> (d, U) with U unimodular (integer, det +-1), g^T U = (d, 0, ..., 0), d = gcd >= 0."""
    n = len(g)
    U = [[int(i == j) for j in range(n)] for i in range(n)]
    g = [int(x) for x in g]
    # repeated Euclid on columns
    while True:
        nz = [i for i in range(n) if g[i] != 0]
        if len(nz) <= 1:
            break
        i0 = min(nz, key=lambda i: abs(g[i]))
        for i in nz:
            if i == i0:
                continue
            q = g[i] // g[i0]
            g[i] -= q * g[i0]
            for row in U:
                row[i] -= q * row[i0]
    i0 = next((i for i in range(n) if g[i] != 0), 0)
    # move pivot to column 0
    for row in U:
        row[0], row[i0] = row[i0], row[0]
    g[0], g[i0] = g[i0], g[0]
    if g[0] < 0:
        g[0] = -g[0]
        for row in U:
            row[0] = -row[0]
    return g[0], np.array(U, dtype=object)


def lll(P, delta=0.75):
    """LLL on the lattice Z^m with positive definite Gram P (float). Returns integer unimodular W (columns = reduced basis)."""
    m = P.shape[0]
    W = np.eye(m, dtype=np.int64)
    ip = lambda a, b: float(a @ P @ b)

    def gso(W):
        Bs = []; mu = np.zeros((m, m))
        for i in range(m):
            v = W[:, i].astype(float).copy()
            for j in range(i):
                mu[i, j] = ip(W[:, i].astype(float), Bs[j]) / ip(Bs[j], Bs[j])
                v = v - mu[i, j] * Bs[j]
            Bs.append(v)
        return Bs, mu
    k = 1
    Bs, mu = gso(W)
    it = 0
    while k < m and it < 10000:
        it += 1
        for j in range(k - 1, -1, -1):
            q = int(round(mu[k, j]))
            if q:
                W[:, k] -= q * W[:, j]
                Bs, mu = gso(W)
        if ip(Bs[k], Bs[k]) >= (delta - mu[k, k - 1] ** 2) * ip(Bs[k - 1], Bs[k - 1]):
            k += 1
        else:
            W[:, [k - 1, k]] = W[:, [k, k - 1]]
            Bs, mu = gso(W)
            k = max(k - 1, 1)
    return W


class Func:
    def __init__(self, G, Kc, Dc):
        self.G, self.Kc, self.Dc = G, Kc, Dc
        g = np.dot(G, Dc)
        self.d, self.U = unimodular_reduce(g)
        n = len(Dc)
        self.n = n
        GU = np.dot(self.U.T, np.dot(G, self.U))
        kU = np.dot(self.U.T, np.dot(G, Kc))
        if n > 1:
            P = -np.array(GU[1:, 1:], dtype=float)
            W = lll(P)
            Wfull = np.eye(n, dtype=object)
            Wfull[1:, 1:] = W.astype(object)
            self.U = np.dot(self.U, Wfull)
            GU = np.dot(self.U.T, np.dot(G, self.U))
            kU = np.dot(self.U.T, np.dot(G, Kc))
        self.GU, self.kU = GU, kU
        self.Gyy = GU[1:, 1:]
        self.Gy0 = GU[1:, 0]
        self.G00 = GU[0, 0]
        self.ky, self.k0 = kU[1:], kU[0]
        if n > 1:
            self.Ut = np.linalg.cholesky(-np.array(self.Gyy, dtype=float)).T     # P = Ut^T Ut, Ut upper

    def chi(self, c):
        c = np.array(c, dtype=object)
        return 1 + Fr(int(np.dot(c, np.dot(self.GU, c))) - int(np.dot(self.kU, c)), 2)

    def __call__(self, L):
        if L % self.d:
            return None
        c0 = L // self.d
        n = self.n
        if n == 1:
            return int(self.chi([c0]))
        m = n - 1
        lin = np.array([2 * c0 * int(x) - int(k) for x, k in zip(self.Gy0, self.ky)], dtype=float)
        Gf = np.array(self.Gyy, dtype=float)
        ystar = np.linalg.solve(2 * Gf, -lin)
        Ut = self.Ut
        # Babai nearest plane for a good lower bound
        y = [0] * m
        for i in range(m - 1, -1, -1):
            s = sum(Ut[i, j] * (y[j] - ystar[j]) for j in range(i + 1, m))
            y[i] = int(round(ystar[i] - s / Ut[i, i]))
        best = self.chi([c0] + y)
        chistar = 1 + (c0 * c0 * float(self.G00) - c0 * float(self.k0) + 0.5 * lin.dot(ystar)) / 2.0
        R2 = 2.0 * (chistar - float(best)) + 1e-7 * (1 + abs(chistar))
        yy = [0] * m
        st = {'best': best}

        def rec(k, partial):
            if k == 0:
                val = self.chi([c0] + yy)
                if val > st['best']:
                    st['best'] = val
                return
            i = k - 1
            s = sum(Ut[i, j] * (yy[j] - ystar[j]) for j in range(i + 1, m))
            rem = R2 - partial
            if rem < 0:
                return
            rad = sqrt(rem) / Ut[i, i]
            ctr = ystar[i] - s / Ut[i, i]
            for v in range(int(math.floor(ctr - rad - 1e-9)), int(math.ceil(ctr + rad + 1e-9)) + 1):
                term = (Ut[i, i] * (v - ystar[i]) + s) ** 2
                if partial + term <= R2 + 1e-9:
                    yy[i] = v
                    rec(k - 1, partial + term)
            yy[i] = 0

        rec(m, 0.0)
        best = st['best']
        assert best.denominator == 1
        return int(best)
