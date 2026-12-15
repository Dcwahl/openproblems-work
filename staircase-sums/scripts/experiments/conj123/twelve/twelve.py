"""The converse of Conjecture 1.23: which reflexive polygons carry an infinite staircase (CGHMP Remark 5.21).

1. Enumerate the reflexive lattice polygons (exactly one interior lattice point) up to AGL(2,Z), with vertices in
   [-2,2]^2 (every reflexive polygon has a representative there); the classical count 16 is asserted.
   Report each one's boundary count B and vertex cone determinants.  A moment polygon of a convex toric domain
   has a smooth vertex at the origin (CGHMP: Omega contains the origin in its interior relative to the quadrant;
   [CG1] Def. 1.1: bounded by the axes and a curve from (a,0) to (0,b), a, b > 0).  Scaling does not change vertex
   cones.  So only the reflexive polygons with a smooth vertex can occur.
2. For each such polygon and each smooth vertex, place it at the origin and compute the [CG1] weight expansion
   (conj123/ech.py, convex_weights), with per = 3b - sum b_i and vol = b^2 - sum b_i^2.
3. For the one polygon with a smooth vertex outside CGHMP's twelve (B = 4, per = vol = 4, r = 2, a0 = 1),
   certify Theorem P (p = 1): (L) cap_X <= H_1 for all t >= 0 (Theorem G onset, as certify_q1_G.py),
   and (R) c_4(X) <= 4.  Then c_X(z) = (z + 1)/4 on [1, 2].
   Also brute-force Lemma A (pivot) and Lemma B at p = 1, and (L) independently from the lattice-polygon formula
   cap_X(t) = max{#(P cap Z^2) : P convex lattice polygon, 0 in P in the quadrant, ell_Omega(P) <= t} (exact DP,
   residual/lp_general.py) for t <= 40.
"""
import os, sys, itertools, time
from fractions import Fraction as Fr
from math import gcd
_H = os.path.dirname(os.path.abspath(__file__))
SS = os.path.abspath(os.path.join(_H, '..', '..', '..'))
sys.path.insert(0, SS)
sys.path.insert(0, os.path.join(SS, 'experiments', 'residual'))
sys.path.insert(0, os.path.join(SS, 'experiments', 'conj123'))
from certify import watchdog
watchdog(2000)
from ech import convex_weights
from lp_general import lp_cap
from capformula import (cap_identity, invariants, S, C_const, apriori_gap, onset, F_unc_grouped,
                        F_orthant_levels, H)


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull(pts):
    pts = sorted(set(pts))
    if len(pts) < 3:
        return pts
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]          # counter-clockwise, no collinear vertices


def lattice_counts(V):
    n = len(V)
    xs = [v[0] for v in V]; ys = [v[1] for v in V]
    I = B = 0
    for x in range(min(xs), max(xs) + 1):
        for y in range(min(ys), max(ys) + 1):
            s = [cross(V[i], V[(i + 1) % n], (x, y)) for i in range(n)]
            if all(c > 0 for c in s):
                I += 1
            elif all(c >= 0 for c in s):
                B += 1
    return I, B


def prim(v):
    g = gcd(abs(v[0]), abs(v[1]))
    return (v[0] // g, v[1] // g)


def vertex_dets(V):
    n = len(V)
    out = []
    for i in range(n):
        e1 = prim((V[(i + 1) % n][0] - V[i][0], V[(i + 1) % n][1] - V[i][1]))
        e2 = prim((V[i - 1][0] - V[i][0], V[i - 1][1] - V[i][1]))
        out.append(abs(e1[0] * e2[1] - e1[1] * e2[0]))
    return out


def place(V, i):
    """Affine unimodular map sending vertex i to 0, its next edge to the x-axis and previous edge to the y-axis
    (requires a smooth vertex).  Returns the image polygon (counter-clockwise)."""
    n = len(V)
    p = V[i]
    e1 = prim((V[(i + 1) % n][0] - p[0], V[(i + 1) % n][1] - p[1]))
    e2 = prim((V[i - 1][0] - p[0], V[i - 1][1] - p[1]))
    d = e1[0] * e2[1] - e1[1] * e2[0]
    assert d == 1, d                    # ccw orientation: det(e1, e2) = +1
    # M^{-1} with M = [e1 e2] (columns): (x, y) -> (e2y*x - e2x*y, -e1y*x + e1x*y)
    def f(q):
        x, y = q[0] - p[0], q[1] - p[1]
        return (e2[1] * x - e2[0] * y, -e1[1] * x + e1[0] * y)
    W = [f(q) for q in V]
    return W[i:] + W[:i]


def canon(V):
    """Canonical form under AGL(2,Z): over all (vertex, direction), map the vertex to 0 and the next edge to the
    positive x-axis (Hermite-normalise the rest), take the lexicographically least sorted vertex list."""
    n = len(V)
    best = None
    for i in range(n):
        for sgn in (1, -1):
            p = V[i]
            q = V[(i + sgn) % n]
            e = prim((q[0] - p[0], q[1] - p[1]))
            # complete e to a basis (e, f) with det = 1
            # extended Euclid
            def eg(a, b):
                if b == 0:
                    return (a, 1, 0)
                g, x, y = eg(b, a % b)
                return (g, y, x - (a // b) * y)
            g, x, y = eg(e[0], e[1])
            # e0*x + e1*y = g = +-1
            f = (-y * g, x * g)          # det(e, f) = e0*f1 - e1*f0 = g*(e0 x + e1 y) = 1
            assert e[0] * f[1] - e[1] * f[0] == 1
            def co(r):
                X, Y = r[0] - p[0], r[1] - p[1]
                return (X * f[1] - Y * f[0], e[0] * Y - e[1] * X)
            W = [co(r) for r in V]
            for refl in (1, -1):
                W2 = [(s, refl * t) for s, t in W]
                # shear (s, t) -> (s + k t, t) to normalise: make the vertex with smallest positive t have s in [0, t)
                ts = [t for s, t in W2 if t > 0]
                if not ts:
                    continue
                t0 = min(ts)
                s0 = min(s for s, t in W2 if t == t0)
                k = -(s0 // t0)
                W3 = tuple(sorted((s + k * t, t) for s, t in W2))
                if best is None or W3 < best:
                    best = W3
    return best


def reflexive_polygons(R=2):
    pts = [(x, y) for x in range(-R, R + 1) for y in range(-R, R + 1)]
    seen = {}
    for k in (3, 4, 5, 6):
        for comb in itertools.combinations(pts, k):
            V = hull(comb)
            if len(V) != k:
                continue
            I, B = lattice_counts(V)
            if I != 1:
                continue
            key = canon(V)
            if key not in seen:
                seen[key] = V
    return seen


def theoremG_t1(b, bs):
    """Theorem G (PROOF_rational.md 3d): cap_X(t) = S(t) + phi(t mod vol) for t >= t1.  Returns (t1, phi)."""
    per, vol = invariants(b, bs)
    C = C_const(b, bs)
    g0 = apriori_gap(b, bs)
    Lm = 12 * vol
    Amax = int(2 * (Lm + 4 * b) * (sum(w * w for w in bs) / vol + 1)) + 50 * b
    Fl = F_orthant_levels(b, bs, Lm + vol, Amax)
    phi = []
    for r in range(vol):
        L = Lm + r
        lb = Fr(Fl[L]) - S(L, b, bs)
        assert lb <= C and C - lb <= g0
        f = F_unc_grouped(r, b, bs, C - lb)
        phi.append(Fr(f) - S(r, b, bs))
        assert phi[-1] >= lb
    m, Mx = min(phi), max(phi)
    L0p = max(onset(b, bs, m), 1)
    capL, _, _ = cap_identity(b, bs, L0p + 2 * vol)
    prev = int(capL[L0p - 1])
    t1 = L0p
    while not (S(t1, b, bs) + m >= S(t1 - 1, b, bs) + Mx and S(t1, b, bs) + m >= prev):
        t1 += 1
    return t1, phi


def same_cap_all_t(w1, w2):
    """Integral vectors with the same gcd g and equal per and vol (so the primitive parts have equal S).  By Theorem G both caps are S + a
    vol-periodic function from their onsets on, so agreement on [0, max(t1, t1') + vol) gives agreement for all t."""
    def prim_w(b, bs):
        g = b
        for x in bs:
            g = gcd(g, x)
        return g, b // g, tuple(x // g for x in bs)
    g1, b1, bs1 = prim_w(*w1)
    g2, b2, bs2 = prim_w(*w2)
    if g1 != g2:                       # cap of g*X is cap_X(t/g): different scale, compare only equal scales
        return False, 0
    assert invariants(b1, list(bs1)) == invariants(b2, list(bs2))
    vol = invariants(b1, bs1)[1]
    t1a, _ = theoremG_t1(b1, list(bs1)) if bs1 else (0, None)
    t1b, _ = theoremG_t1(b2, list(bs2)) if bs2 else (0, None)
    T = max(t1a, t1b) + vol + 1
    ca, _, _ = cap_identity(b1, list(bs1), T)
    cb, _, _ = cap_identity(b2, list(bs2), T)
    return all(int(ca[t]) == int(cb[t]) for t in range(T)), T


def certify_p(key, b, bs, p, Ttest=None):
    t0 = time.time()
    per, vol = invariants(b, bs)
    assert per == 2 * p + 2 and vol == 4 * p
    C = C_const(b, bs)
    g0 = apriori_gap(b, bs)
    Lm = 12 * vol
    Amax = int(2 * (Lm + 4 * b) * (sum(w * w for w in bs) / vol + 1)) + 50 * b
    Fl = F_orthant_levels(b, bs, Lm + vol, Amax)
    phi = []
    for r in range(vol):
        L = Lm + r
        lb = Fr(Fl[L]) - S(L, b, bs)
        assert lb <= C and C - lb <= g0
        f = F_unc_grouped(r, b, bs, C - lb)
        phi.append(Fr(f) - S(r, b, bs))
        assert phi[-1] >= lb
    m, Mx = min(phi), max(phi)
    L0 = onset(b, bs, m)
    L0p = max(L0, 1)
    capL, _, _ = cap_identity(b, bs, L0p + 2 * vol)
    prev = int(capL[L0p - 1])
    t1 = L0p
    while not (S(t1, b, bs) + m >= S(t1 - 1, b, bs) + Mx and S(t1, b, bs) + m >= prev):
        t1 += 1
    TL = max(t1 + vol, 64)
    cap, _, _ = cap_identity(b, bs, TL)
    assert all(H(p, t + vol) - H(p, t) == S(t + vol, b, bs) - S(t, b, bs) for t in range(3 * vol))  # Lemma B
    assert all(Fr(int(cap[t])) - S(t, b, bs) == phi[t % vol] for t in range(t1, TL))
    viol = [t for t in range(TL) if cap[t] > H(p, t)]
    ck = lambda k: next(t for t in range(len(cap)) if cap[t] >= k + 1)
    R = ck(3 * p + 1) <= 4 * p
    print('%s: p=%d per=%d vol=%d L0=%d t1=%d; (L) cap_X <= H_%d on [0,%d): %s; (R) c_%d = %d <= %d: %s [%.1fs]'
          % (key, p, per, vol, L0, t1, p, TL, 'holds' if not viol else 'FAIL %s' % viol[:6], 3 * p + 1,
             ck(3 * p + 1), 4 * p, R, time.time() - t0))
    print('   cap_X(0..23) =', [int(c) for c in cap[:24]])
    print('   H_%d(0..23)   =' % p, [H(p, t) for t in range(24)])
    return (not viol) and R, cap


def ehr_z(p, z, t):
    tot = 0; n = 0
    while True:
        rhs = t * (z + p) - 4 * p * z * n
        if rhs < 0:
            return tot
        tot += rhs // (4 * p) + 1
        n += 1


if __name__ == '__main__':
    polys = reflexive_polygons()
    print('reflexive polygons up to AGL(2,Z): %d' % len(polys))
    assert len(polys) == 16
    rows = []
    for key, V in polys.items():
        I, B = lattice_counts(V)
        dets = vertex_dets(V)
        rows.append((B, V, dets))
    rows.sort(key=lambda r: (r[0], len(r[1])))
    smooth = []
    for B, V, dets in rows:
        sm = [i for i, d in enumerate(dets) if d == 1]
        print('B=%d  %-44s vertex dets %-16s %s' % (B, V, dets, ('%d smooth vertices' % len(sm)) if sm else 'NO SMOOTH VERTEX'))
        if sm:
            smooth.append((B, V, sm))
    assert sorted(B for B, V, d in rows) == [3, 4, 4, 4, 5, 5, 6, 6, 6, 6, 7, 7, 8, 8, 8, 9]
    print('\nwith a smooth vertex: %d; their B: %s' % (len(smooth), sorted(B for B, V, s in smooth)))
    print('\n[CG1] weight expansions at each smooth vertex (both orientations give the swapped domain):')
    extra = []
    twelve_ok = []
    for B, V, sm in smooth:
        ws = set()
        for i in sm:
            W = place(V, i)
            # W ccw starting at origin: origin, then along x-axis ... back along y-axis. Upper boundary from (0,y0) to (x0,0):
            up = [W[0]] + W[1:][::-1]   # origin, then vertices in cw order
            # curve from (0, y0) down to (x0, 0): reverse ccw list without origin
            curve = W[1:][::-1]
            b, bs = convex_weights(curve)
            per = 3 * b - sum(bs); vol = b * b - sum(w * w for w in bs)
            ws.add((b, tuple(bs), per, vol, tuple(W)))
        for b, bs, per, vol, W in sorted(ws):
            print('  B=%d at vertex -> Omega=%s weights (%d;%s) per=%d vol=%d' % (B, list(W), b, ','.join(map(str, bs)), per, vol))
            assert per == B and vol == 2 * (B - 1) - B + 2   # Pick with I = 1: vol = 2A = 2(I + B/2 - 1) = B
        lst = [(3,), (3, 1), (3, 1, 1), (3, 1, 1, 1), (3, 1, 1, 1, 1), (4, 2, 2)]
        if B <= 4:
            extra.append(sorted(ws)[0])
            continue
        # every placement has the same cap (AGL(2,Z)-invariance, Lemma AG): check it to t = 60
        caps = [tuple(int(c) for c in cap_identity(b, list(bs), 60)[0]) if bs else None for b, bs, per, vol, W in ws]
        caps = [c if c is not None else tuple(int(x) for x in cap_identity(b, [], 60)[0]) for c, (b, bs, per, vol, W) in zip(caps, sorted(ws))]
        assert len(set(caps)) == 1, ('placements differ', V)
        b0, bs0 = sorted(ws)[0][0], sorted(ws)[0][1]
        cands = [v for v in lst if 3 * v[0] - sum(v[1:]) == B and v[0] ** 2 - sum(x * x for x in v[1:]) == B]
        good = []
        for v in cands:
            eq, T = same_cap_all_t((b0, bs0), (v[0], v[1:]))
            if eq:
                good.append((v, T))
        assert len(good) == 1, (V, good)
        v, T = good[0]
        print('     -> cap of the Theorem 1.19 vector %s equals the true cap_X for ALL t (Theorem G; checked to t = %d)%s'
              % (v, T, '' if any((b,) + bs == v for b, bs, per, vol, W in ws) else '   [no placement has these [CG1] weights]'))
        twelve_ok.append((V, v))
    assert len(extra) == 1 and len(twelve_ok) == 12
    print('\nall 12 polygons with B >= 5 have a placement whose [CG1] weights are in Theorem 1.19\'s list')
    b, bs, per, vol, W = extra[0]
    assert per == 4 and vol == 4
    print('\nThe one reflexive polygon outside CGHMP\'s twelve that is a moment polygon: Omega =', list(W))
    print('r = per^2/vol - 2 = %s, so a0 = 1 (the double root of a^2 - 2a + 1)' % Fr(per * per, vol - 0) .__sub__(2))
    # Lemma A and Lemma B at p = 1 (brute force, exact)
    p = 1
    zs = [Fr(1) + Fr(1, k) for k in (1, 2, 3, 7, 50, 1000)] + [Fr(3, 2) + Fr(1, 1000), Fr(5, 4)]
    for z in zs:
        assert all(ehr_z(p, z, t) >= H(p, t) for t in range(0, 400)), z
    print('Lemma A (pivot) at p = 1: ehr_z(t) >= H_1(t) for t < 400 and %d values of z in (1, 2]: ok' % len(zs))
    for t in range(0, 400):
        # Lemma A' (sharp): equality for z close to 1
        z = 1 + Fr(1, 10 ** 6)
        assert ehr_z(p, z, t) == H(p, t)
    print("Lemma A' at p = 1: ehr_z = H_1 for z = 1 + 1e-6, t < 400: ok")
    ok, cap = certify_p('Omega_4 (%d;%s)' % (b, ','.join(map(str, bs))), b, list(bs), 1)
    # CGHMP footnote 9: cap_X(T) = T^2/8 + T/2 + Gamma_(T mod 4), Gamma = 1, 3/8, 1/2, 3/8
    G = [Fr(1), Fr(3, 8), Fr(1, 2), Fr(3, 8)]
    fn9 = all(Fr(int(cap[T])) == Fr(T * T, 8) + Fr(T, 2) + G[T % 4] for T in range(len(cap)))
    print('   agrees with CGHMP footnote 9 (cap_X(T) = T^2/8 + T/2 + Gamma_(T mod 4)) for T < %d: %s' % (len(cap), fn9))
    assert fn9
    assert ok
    # independent: lattice-polygon formula (CGHMP Thm 2.15 = [CG1] Cor. A.5), exact DP, no weights, no (2.7)
    Tt = 40
    capP, info = lp_cap(list(W), Tt)
    eq = all(int(capP[t]) == int(cap[t]) for t in range(Tt + 1))
    print('independent: lattice-polygon DP (residual/lp_general.py) cap_X(0..%d) equals the (2.7) values: %s' % (Tt, eq))
    assert eq
    print('\nRESULT: c_X(z) = (z + 1)/4 on [1, 2] for X = X_Omega_4 (Theorem P (i)-(ii) with p = 1).')
