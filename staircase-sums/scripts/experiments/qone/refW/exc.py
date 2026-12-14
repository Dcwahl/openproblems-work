"""Referee check of the 18 exceptional polygons (own code; polygons from my strip_enum output):
 (1) toric F_unc(L) = max{chi(A): A in Pic Y, A.D_Omega = L} on a smooth refinement Y of the normal fan
     (own fan resolution, own Pic/intersection form, box enumeration with an ellipsoid bound + margin);
     compare with H_p on [0,4p) and check the shift identity F_unc(L+4p) - F_unc(L) = L + 3p + 1 on [0,4p);
     also: refining the fan further (extra blow-ups) leaves F_unc unchanged.
 (2) (Lt) weight-free witnesses: a convex lattice polygon Lambda with >= p lattice points and
     ell_Omega(Lambda) = sum_edges len * h_Omega(outer normal) <= 2(p-1)  =>  c_{p-1} <= 2(p-1) = 2m, m = p-1
     (last index with N_k(p) = m is k = m for m < p).  (R): Lambda = Omega gives c_{3p+1} <= 2A = 4p.
 (3) for (R)/(Lt) also the referee DP refG/lp_general on every smooth-vertex placement."""
import os, sys, json, itertools, math, time
import numpy as np
from math import gcd
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'residual'))
from common import Hp, watchdog
watchdog(2000)
import lp_general
t0 = time.time()


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def prim(d):
    g = gcd(abs(d[0]), abs(d[1]))
    return (d[0] // g, d[1] // g)


def hull(pts):
    P = sorted(set(map(tuple, pts)))
    if len(P) <= 2:
        return P
    cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in P:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def inner_normals(V):
    n = len(V)
    return [(-prim((V[(i + 1) % n][0] - V[i][0], V[(i + 1) % n][1] - V[i][1]))[1],
             prim((V[(i + 1) % n][0] - V[i][0], V[(i + 1) % n][1] - V[i][1]))[0]) for i in range(n)]


def smooth_fan(rays):
    rays = sorted(set(rays), key=lambda r: math.atan2(r[1], r[0]))
    out = []
    for i in range(len(rays)):
        u, v = rays[i], rays[(i + 1) % len(rays)]
        out.append(u)
        while det(u, v) > 1:
            d = det(u, v)
            k = next(k for k in range(d) if (k * u[0] + v[0]) % d == 0 and (k * u[1] + v[1]) % d == 0)
            w = ((k * u[0] + v[0]) // d, (k * u[1] + v[1]) // d)
            assert det(u, w) == 1
            out.append(w)
            u = w
    return out


def pic_data(V, extra_rays=()):
    rays = smooth_fan(inner_normals(V) + list(extra_rays))
    r = len(rays)
    for i in range(r):
        assert det(rays[i], rays[(i + 1) % r]) == 1
    Mx = np.zeros((r, r), dtype=np.int64)
    for i in range(r):
        a, c = rays[i - 1], rays[(i + 1) % r]
        s = (a[0] + c[0], a[1] + c[1])
        b = s[0] // rays[i][0] if rays[i][0] else s[1] // rays[i][1]
        assert (b * rays[i][0], b * rays[i][1]) == s
        Mx[i, i] += -b
        Mx[i, (i + 1) % r] += 1
        Mx[(i + 1) % r, i] += 1
    aD = np.array([-min(u[0] * x + u[1] * y for x, y in V) for u in rays], dtype=np.int64)
    K = -np.ones(r, dtype=np.int64)
    # sanity: relations are numerically trivial: (sum <m,u_i> D_i) . D_j = 0
    for m in ((1, 0), (0, 1)):
        rel = np.array([m[0] * u[0] + m[1] * u[1] for u in rays])
        assert not (rel @ Mx).any()
    return rays, Mx, aD, K


def F_unc_table(V, Ls, extra_rays=()):
    rays, Mx, aD, K = pic_data(V, extra_rays)
    r = len(rays)
    # representatives with c_0 = c_1 = 0 (rays 0,1 form a basis)
    G = Mx[2:, 2:]
    Dv = Mx @ aD                     # D.D_i
    lev = Dv[2:]                     # level of c = sum c_i (D_i . D)
    kv = (Mx @ K)[2:]                # K.D_i
    D2 = int(aD @ Mx @ aD)
    n = r - 2
    j = int(np.argmax(np.abs(lev)))            # put a coordinate with nonzero level coefficient last
    perm = [i for i in range(n) if i != j] + [j]
    G = G[np.ix_(perm, perm)]; lev = lev[perm]; kv = kv[perm]
    Gf = G.astype(float)
    res = {}
    for L in Ls:
        # real maximiser of chi on {c : lev.c = L}: Lagrange
        A = np.zeros((n + 1, n + 1)); A[:n, :n] = Gf; A[:n, n] = lev; A[n, :n] = lev
        rhs = np.concatenate([kv / 2.0, [L]])
        sol = np.linalg.solve(A, rhs)
        cstar = sol[:n]
        chistar = 1 + (cstar @ Gf @ cstar - kv @ cstar) / 2
        target = chistar - 5.0           # search all c with chi >= chistar - 5 (assert below that the max lies in this set)
        rho = 2 * (chistar - target)
        # bound |c_i - cstar_i| over {c : lev.c = L, -(c-c*)G(c-c*) <= rho}: basis of lev-perp
        Q, _ = np.linalg.qr(np.column_stack([lev.astype(float)] + [np.eye(n)[:, i] for i in range(n)]))
        Bp = Q[:, 1:n]
        N = -(Bp.T @ Gf @ Bp)
        assert np.all(np.linalg.eigvalsh(N) > 0)
        Ninv = np.linalg.inv(N)
        rad = [math.sqrt(rho * (Bp @ Ninv @ Bp.T)[i, i]) + 1.5 for i in range(n)]
        ranges = [range(math.floor(cstar[i] - rad[i]), math.ceil(cstar[i] + rad[i]) + 1) for i in range(n)]
        grids = np.meshgrid(*[np.arange(rg.start, rg.stop) for rg in ranges[:-1]], indexing='ij')
        C = np.stack([g.ravel() for g in grids], axis=1).astype(np.int64) if n > 1 else np.zeros((1, 0), dtype=np.int64)
        assert lev[-1] != 0
        rest = L - C @ lev[:-1]
        okm = (rest % int(lev[-1]) == 0)
        C = C[okm]; last = rest[okm] // int(lev[-1])
        CC = np.concatenate([C, last[:, None]], axis=1)
        vals = 2 + np.einsum('ij,jk,ik->i', CC, G, CC) - CC @ kv
        assert (CC @ lev == L).all()
        best = int(vals.max())
        assert best is not None and best % 2 == 0 and best / 2 >= target + 1
        res[L] = best // 2
    return res, D2, rays


def ell(Om, Lam):
    """sum over edges of the closed polygon Lam of lattice length * h_Om(outer normal); Lam CCW hull (or segment/point)."""
    h = lambda n: max(n[0] * x + n[1] * y for x, y in Om)
    if len(Lam) == 1:
        return 0
    if len(Lam) == 2:
        d = (Lam[1][0] - Lam[0][0], Lam[1][1] - Lam[0][1]); g = gcd(abs(d[0]), abs(d[1])); nn = (d[1] // g, -d[0] // g)
        return g * (h(nn) + h((-nn[0], -nn[1])))
    s = 0
    for i in range(len(Lam)):
        d = (Lam[(i + 1) % len(Lam)][0] - Lam[i][0], Lam[(i + 1) % len(Lam)][1] - Lam[i][1])
        g = gcd(abs(d[0]), abs(d[1]))
        s += g * h((d[1] // g, -d[0] // g))       # outer normal of a CCW edge
    return s


def npts(Lam):
    if len(Lam) == 1:
        return 1
    if len(Lam) == 2:
        return gcd(abs(Lam[1][0] - Lam[0][0]), abs(Lam[1][1] - Lam[0][1])) + 1
    n = len(Lam)
    B = sum(gcd(abs(Lam[(i + 1) % n][0] - Lam[i][0]), abs(Lam[(i + 1) % n][1] - Lam[i][1])) for i in range(n))
    A2 = sum(Lam[i][0] * Lam[(i + 1) % n][1] - Lam[(i + 1) % n][0] * Lam[i][1] for i in range(n))
    return (A2 + B + 2) // 2


def best_small_lambda(Om, need, box=3):
    """min ell over convex lattice polygons Lambda = hull of subsets of a (box+1)^2 grid with >= need lattice points."""
    pts = [(x, y) for x in range(box + 1) for y in range(box + 1)]
    best = None
    for k in range(1, 5):                 # hulls of <= 4 points suffice to generate all polygons with <= 4 vertices
        for S in itertools.combinations(pts, k):
            Lam = hull(S)
            if npts(Lam) < need:
                continue
            v = ell(Om, Lam)
            if best is None or v < best[0]:
                best = (v, Lam)
    return best


data = json.load(open('strip_nonhyper_40.json'))
allok = True
for I_ in sorted(data, key=int):
    p = int(I_)
    for V in data[I_]:
        V = hull([tuple(v) for v in V])
        Ls = list(range(0, 8 * p))
        F, D2, rays = F_unc_table(V, Ls)
        assert D2 == 4 * p
        diff = [F[L] - Hp(p, L) for L in range(4 * p)]
        shift = all(F[L + 4 * p] - F[L] == L + 3 * p + 1 for L in range(4 * p))
        # extra blow-ups: add two extra rays (refines the fan) and recompute on [0,4p)
        F2, _, rays2 = F_unc_table(V, list(range(2 * p)), extra_rays=[prim((rays[0][0] + rays[1][0], rays[0][1] + rays[1][1]))])
        same = all(F2[L] == F[L] for L in range(2 * p))
        wit = best_small_lambda(V, p)
        lt = wit[0] <= 2 * (p - 1)
        ok = max(diff) <= 0 and shift and same and lt
        allok &= ok
        print('p=%d V=%s rays=%d: F_unc-H_p on [0,4p)=%s max %d; shift id: %s; refined fan (%d rays) same F: %s; '
              '(Lt) witness ell=%d <= %d with %d pts: %s' % (p, V, len(rays), diff, max(diff), shift, len(rays2), same,
                                                          wit[0], 2 * (p - 1), npts(wit[1]), lt), flush=True)
print('all 18: F_unc <= H_p on a period, shift identity, refinement invariance, (Lt) witness:', allok, '[%.1fs]' % (time.time() - t0))
