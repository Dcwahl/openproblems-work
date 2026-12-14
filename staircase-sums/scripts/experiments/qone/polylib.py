"""Lattice polygon utilities: hull, Pick data, AGL(2,Z) normal form, smooth vertices, quadrant placements,
monotonicity, moved-out polygon Q(-1), lattice width."""
from math import gcd, floor, ceil
from fractions import Fraction as Fr


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull(pts):
    """strictly convex CCW vertex list (Andrew); degenerate inputs give <= 2 points."""
    P = sorted(set(map(tuple, pts)))
    if len(P) <= 2:
        return P
    lo, up = [], []
    for p in P:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def pick(V):
    """(B, 2A, I) of a 2-dim lattice polygon with CCW vertices V."""
    n = len(V)
    B = sum(gcd(abs(V[(i + 1) % n][0] - V[i][0]), abs(V[(i + 1) % n][1] - V[i][1])) for i in range(n))
    A2 = sum(V[i][0] * V[(i + 1) % n][1] - V[(i + 1) % n][0] * V[i][1] for i in range(n))
    I2 = A2 - B + 2
    assert A2 > 0 and I2 % 2 == 0
    return B, A2, I2 // 2


def inside(V, z, strict):
    n = len(V)
    for i in range(n):
        c = cross(V[i], V[(i + 1) % n], z)
        if c < 0 or (strict and c == 0):
            return False
    return True


def lattice_points(V):
    xs = [v[0] for v in V]; ys = [v[1] for v in V]
    return [(x, y) for x in range(min(xs), max(xs) + 1) for y in range(min(ys), max(ys) + 1) if inside(V, (x, y), False)]


def interior_points(V):
    xs = [v[0] for v in V]; ys = [v[1] for v in V]
    return [(x, y) for x in range(min(xs), max(xs) + 1) for y in range(min(ys), max(ys) + 1) if inside(V, (x, y), True)]


def prim(d):
    g = gcd(abs(d[0]), abs(d[1]))
    return (d[0] // g, d[1] // g)


def egcd(a, b):
    if b == 0:
        return (a, 1, 0) if a >= 0 else (-a, -1, 0)
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def normal_form(V):
    """canonical representative of the AGL(2,Z) class of the lattice polygon V (CCW vertices)."""
    n = len(V)
    best = None
    for i in range(n):
        for orient in (1, -1):
            v = V[i]
            w = V[(i + orient) % n]
            u = V[(i - orient) % n]
            dx, dy = prim((w[0] - v[0], w[1] - v[1]))
            g, s, t = egcd(dx, dy)
            assert g == 1
            M = [[s, t], [-dy, dx]]                     # det 1, M d = (1,0)
            T = lambda z: (M[0][0] * (z[0] - v[0]) + M[0][1] * (z[1] - v[1]), M[1][0] * (z[0] - v[0]) + M[1][1] * (z[1] - v[1]))
            W = [T(z) for z in V]
            if orient == -1:
                W = [(x, -y) for x, y in W]
            uu = W[(i - orient) % n]
            assert uu[1] > 0 and all(y >= 0 for _, y in W)
            k = -(uu[0] // uu[1])
            W = [(x + k * y, y) for x, y in W]
            key = tuple(sorted(W))
            if best is None or key < best:
                best = key
    return best


def nf_polygon(key):
    return hull(list(key))


def smooth_vertices(V):
    n = len(V)
    out = []
    for i in range(n):
        d1 = prim((V[(i + 1) % n][0] - V[i][0], V[(i + 1) % n][1] - V[i][1]))
        d2 = prim((V[(i - 1) % n][0] - V[i][0], V[(i - 1) % n][1] - V[i][1]))
        if abs(d1[0] * d2[1] - d1[1] * d2[0]) == 1:
            out.append(i)
    return out


def placements(V):
    """all placements of V in the quadrant with a smooth vertex at 0 and its edges along the axes.
    Returns list of (vertex list CCW, monotone?, upper boundary from (0,y0) to (x0,0))."""
    n = len(V)
    out = []
    for i in smooth_vertices(V):
        v = V[i]
        d1 = prim((V[(i + 1) % n][0] - v[0], V[(i + 1) % n][1] - v[1]))
        d2 = prim((V[(i - 1) % n][0] - v[0], V[(i - 1) % n][1] - v[1]))
        for a, b in ((d1, d2), (d2, d1)):            # a -> (1,0), b -> (0,1)
            det = a[0] * b[1] - a[1] * b[0]
            # inverse of [a b] (columns): (1/det) [[b1, -b0], [-a1, a0]]
            T = lambda z: ((b[1] * (z[0] - v[0]) - b[0] * (z[1] - v[1])) * det, (-a[1] * (z[0] - v[0]) + a[0] * (z[1] - v[1])) * det)
            W = hull([T(z) for z in V])
            assert min(x for x, _ in W) == 0 and min(y for _, y in W) == 0 and (0, 0) in W
            x0 = max(x for x, y in W if y == 0)
            y0 = max(y for x, y in W if x == 0)
            mono = all(x <= x0 and y <= y0 for x, y in W)
            # upper boundary: CCW from (x0,0) to (0,y0), reversed
            j = W.index((x0, 0))
            up = []
            while True:
                up.append(W[j])
                if W[j] == (0, y0):
                    break
                j = (j + 1) % len(W)
            out.append((W, mono, up[::-1]))
    return out


def edges_halfplanes(V):
    """list of (a, c): primitive inner normal a and c with V subset {a.x >= c}, one per edge."""
    n = len(V)
    H = []
    for i in range(n):
        p, q = V[i], V[(i + 1) % n]
        d = prim((q[0] - p[0], q[1] - p[1]))
        a = (-d[1], d[0])                                # left normal = inner for CCW
        H.append((a, a[0] * p[0] + a[1] * p[1]))
    return H


def moved_out_points(V):
    """lattice points of V(-1) = {a.x >= c - 1 for all edges}; V 2-dim."""
    H = edges_halfplanes(V)
    # vertices of V(-1): intersections of pairs of lines satisfying all constraints
    cand = []
    for i in range(len(H)):
        for j in range(i + 1, len(H)):
            (a1, c1), (a2, c2) = H[i], H[j]
            det = a1[0] * a2[1] - a1[1] * a2[0]
            if det == 0:
                continue
            x = Fr((c1 - 1) * a2[1] - (c2 - 1) * a1[1], det)
            y = Fr(a1[0] * (c2 - 1) - a2[0] * (c1 - 1), det)
            if all(a[0] * x + a[1] * y >= c - 1 for a, c in H):
                cand.append((x, y))
    xs = [z[0] for z in cand]; ys = [z[1] for z in cand]
    pts = []
    for x in range(floor(min(xs)), ceil(max(xs)) + 1):
        for y in range(floor(min(ys)), ceil(max(ys)) + 1):
            if all(a[0] * x + a[1] * y >= c - 1 for a, c in H):
                pts.append((x, y))
    return pts


def width_dir(V, n):
    vals = [n[0] * x + n[1] * y for x, y in V]
    return max(vals) - min(vals)


def lattice_width(V, R=12):
    best = None
    for a in range(0, R + 1):
        for b in range(-R, R + 1):
            if (a, b) == (0, 0) or gcd(a, abs(b)) != 1 or (a == 0 and b < 0):
                continue
            w = width_dir(V, (a, b))
            if best is None or w < best[0]:
                best = (w, (a, b))
    return best


def collinear(pts):
    if len(pts) <= 2:
        return True
    p, q = pts[0], pts[1]
    return all(cross(p, q, r) == 0 for r in pts[2:])
