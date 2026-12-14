"""Independent enumeration of lattice polygons (referee), NOT using Lemma M (P in Q(-1)) or growth.
Every lattice polygon P with I >= 1 has lattice width w >= 2; put the width direction vertical:
P in {0 <= y <= w}, P cap {y=0} = [0,b0] x 0, P cap {y=w} = [aw, aw+cw] x w with 0 <= aw < w (shear).
For area A: every z in P satisfies |aw*z_y - w*z_x| <= 2A (triangle (0,0),(aw,w),z inside P), b0*w <= 2A, cw*w <= 2A.
Makai / Fejes Toth: A >= (3/8) w^2 for every planar convex body, so w <= sqrt(8A/3).
P = bottom edge + right chain (strictly decreasing dx/dy) + top edge + left chain (strictly increasing dx/dy);
area = int r - int l, so chains are paired by area.  Enumerate ALL w in [2, WMAX] (not only the lattice width):
over-coverage is harmless (dedupe by own AGL(2,Z) normal form).
Output: all classes with 2A <= A2MAX, counted by I; and the classes with B = 2I+2."""
import sys, time, json
from fractions import Fraction as Fr
from math import gcd, isqrt
from collections import defaultdict
from common import watchdog
watchdog(2000)

A2MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 32
WMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 7
t0 = time.time()


def chains(dx, w, incr):
    """convex chains (0,0) -> (dx,w), vertices at integer heights; incr: slopes dx/dy strictly increasing (left side).
    yields (2*integral of x dy, first slope, last slope, vertices)"""
    out = []

    def rec(x, y, s, verts, a2):
        # option: go straight to the end
        if y < w:
            sl = Fr(dx - x, w - y)
            if s is None or (sl > s if incr else sl < s):
                out.append((a2 + (w - y) * (x + dx), verts[1][0] if len(verts) > 1 else None, verts, sl))
        for y2 in range(y + 1, w):
            lo = -((A2MAX - dx * y2) // w)            # ceil((dx*y2 - A2MAX)/w)
            hi = (dx * y2 + A2MAX) // w
            for x2 in range(lo, hi + 1):
                sl = Fr(x2 - x, y2 - y)
                if s is not None and not (sl > s if incr else sl < s):
                    continue
                rec(x2, y2, sl, verts + [(x2, y2)], a2 + (y2 - y) * (x + x2))

    rec(0, 0, None, [(0, 0)], 0)
    res = []
    for a2, _, verts, last in out:
        allv = verts + [(dx, w)]
        first = Fr(allv[1][0] - allv[0][0], allv[1][1] - allv[0][1])
        res.append((a2, first, last, allv))
    return res


def prim(d):
    g = gcd(abs(d[0]), abs(d[1]))
    return (d[0] // g, d[1] // g)


def egcd(a, b):
    if b == 0:
        return (abs(a), (1 if a >= 0 else -1), 0)
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def nform(V):
    """own canonical form: for every vertex and both orientations, the unique affine unimodular map sending the
    vertex to 0, the outgoing edge direction to (1,0), polygon into y >= 0, and the incoming vertex u to 0 <= u_x < u_y."""
    n = len(V)
    best = None
    for i in range(n):
        for o in (1, -1):
            v = V[i]; nx = V[(i + o) % n]; pv = V[(i - o) % n]
            d = prim((nx[0] - v[0], nx[1] - v[1]))
            g, s, t = egcd(d[0], d[1])
            # rows (s,t) and (-d1,d0): det = s*d0 + t*d1 = 1, maps d -> (1,0)
            M = ((s, t), (-d[1], d[0]))
            f = lambda z: (M[0][0] * (z[0] - v[0]) + M[0][1] * (z[1] - v[1]), M[1][0] * (z[0] - v[0]) + M[1][1] * (z[1] - v[1]))
            W = [f(z) for z in V]
            if o == -1:
                W = [(x, -y) for x, y in W]
            u = f(pv) if o == 1 else (f(pv)[0], -f(pv)[1])
            assert u[1] > 0 and min(y for _, y in W) == 0
            k = -(u[0] // u[1])
            W = tuple(sorted((x + k * y, y) for x, y in W))
            if best is None or W < best:
                best = W
    return best


def lattice_info(V):
    n = len(V)
    B = sum(gcd(abs(V[(i + 1) % n][0] - V[i][0]), abs(V[(i + 1) % n][1] - V[i][1])) for i in range(n))
    A2 = sum(V[i][0] * V[(i + 1) % n][1] - V[(i + 1) % n][0] * V[i][1] for i in range(n))
    I2 = A2 - B + 2
    assert I2 % 2 == 0
    return B, A2, I2 // 2


def interior_pts(V):
    n = len(V)
    xs = [x for x, _ in V]; ys = [y for _, y in V]
    out = []
    for x in range(min(xs), max(xs) + 1):
        for y in range(min(ys), max(ys) + 1):
            if all((V[(i + 1) % n][0] - V[i][0]) * (y - V[i][1]) - (V[(i + 1) % n][1] - V[i][1]) * (x - V[i][0]) > 0 for i in range(n)):
                out.append((x, y))
    return out


classes = {}
nraw = 0
for w in range(2, WMAX + 1):
    if 3 * w * w > 4 * A2MAX:          # A >= 3w^2/8  <=>  2A >= 3w^2/4
        print('w=%d excluded by Makai (3w^2/4 > %d)' % (w, A2MAX)); continue
    cache_inc, cache_dec = {}, {}
    for aw in range(0, w):
        if aw not in cache_inc:
            cache_inc[aw] = chains(aw, w, True)
        Lch = cache_inc[aw]
        for b0 in range(0, A2MAX // w + 1):
            for cw in range(0, A2MAX // w + 1):
                dx = aw + cw - b0
                if dx not in cache_dec:
                    cache_dec[dx] = chains(dx, w, False)
                byA = defaultdict(list)
                for ch in cache_dec[dx]:
                    byA[ch[0] + 2 * b0 * w].append(ch)
                for aL, fL, lL, vL in Lch:
                    for A2 in range(1, A2MAX + 1):
                        for aR, fR, lR, vR in byA.get(A2 + aL, ()):
                            if b0 == 0 and not fR > fL:
                                continue
                            if cw == 0 and not lR < lL:
                                continue
                            # assemble CCW: (0,0)->(b0,0) -> right chain -> (aw+cw,w) -> (aw,w) -> left chain down
                            V = [(0, 0)]
                            V += [(x + b0, y) for x, y in vR] if b0 > 0 else [(x, y) for x, y in vR][1:]
                            if cw > 0:
                                V += [(aw, w)]
                            V += [z for z in vL[::-1][1:-1]]
                            nraw += 1
                            B, a2, I = lattice_info(V)
                            assert a2 == A2, (V, a2, A2)
                            if I < 1:
                                continue
                            key = nform(V)
                            if key not in classes:
                                classes[key] = (V, B, A2, I)
    print('w=%d done: raw %d, classes %d [%.1fs]' % (w, nraw, len(classes), time.time() - t0), flush=True)

byI = defaultdict(int)
for V, B, A2, I in classes.values():
    byI[I] += 1
print('classes with I>=1 and 2A <= %d, by I:' % A2MAX, dict(sorted(byI.items())))
print("Castryck (2012) totals: I=1:16, 2:45, 3:120, 4:211, 5:403, 6:714, 7:1023 (complete here iff 2A <= 4I+4 <= A2MAX by Scott)")
res = defaultdict(lambda: {'collinear': 0, 'noncollinear': []})
for V, B, A2, I in classes.values():
    if I >= 2 and B == 2 * I + 2:
        ip = interior_pts(V)
        assert len(ip) == I
        col = all((ip[1][0] - ip[0][0]) * (z[1] - ip[0][1]) - (ip[1][1] - ip[0][1]) * (z[0] - ip[0][0]) == 0 for z in ip[2:])
        if col:
            # Lemma S check: width in the direction normal to the interior line is exactly 2
            d = prim((ip[1][0] - ip[0][0], ip[1][1] - ip[0][1]))
            nrm = (-d[1], d[0])
            vals = [nrm[0] * x + nrm[1] * y for x, y in V]
            assert max(vals) - min(vals) == 2, ('Lemma S fails', V)
            res[I]['collinear'] += 1
        else:
            res[I]['noncollinear'].append(V)
print('B = 2I+2, I>=2:')
for I in sorted(res):
    print('  I=%d: collinear-interior (width 2) classes %d; non-collinear classes %d' % (I, res[I]['collinear'], len(res[I]['noncollinear'])))
json.dump({str(I): res[I]['noncollinear'] for I in res}, open('strip_nonhyper_%d.json' % A2MAX, 'w'))
print('[%.1fs]' % (time.time() - t0))
