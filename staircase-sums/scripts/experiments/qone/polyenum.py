"""Enumerate lattice polygons up to AGL(2,Z) by interior lattice points i.
 (H) hyperelliptic (interior points collinear, i >= 2): by Lemma S they lie in the strip -1 <= y <= 1 with interior
     points (1,0)..(i,0); brute force over the strip.
 (N) non-hyperelliptic (interior hull Q = P^(1) 2-dim): by Lemma M, Q subset P subset Q(-1); enumerate all 2-dim lattice
     polygons Q with N <= NMAX lattice points (grown from the unit triangle by adding one point at a time), then all P
     with Q subset P subset Q(-1), lattice points of P = (Q cap Z^2) + boundary, interior points of P = Q cap Z^2.
Outputs counts per i (sanity vs the literature) and the polygons with B = 2i + 2."""
import os, sys, time, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
from certify import watchdog
watchdog(2000)
from polylib import *

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8          # non-hyperelliptic: i <= NMAX
FULL = int(sys.argv[2]) if len(sys.argv) > 2 else 5           # full counts (all B) for i <= FULL
t0 = time.time()

# ---------- (H) hyperelliptic ----------
def hyper(i):
    out = {}
    R = 2 * i + 4
    for u2 in range(0, R + 1):
        for v1 in range(-2, R + 1):
            for v2 in range(v1, R + 3):
                for f0 in (0, 1):
                    for f1 in (0, 1):
                        pts = [(0, 1), (u2, 1), (v1, -1), (v2, -1)] + ([(0, 0)] if f0 else []) + ([(i + 1, 0)] if f1 else [])
                        V = hull(pts)
                        if len(V) < 3:
                            continue
                        if sorted(interior_points(V)) != [(x, 0) for x in range(1, i + 1)]:
                            continue
                        out.setdefault(normal_form(V), V)
    return out

HY = {}
for i in range(2, NMAX + 5):
    HY[i] = hyper(i)
print('(H) hyperelliptic classes per i:', {i: len(v) for i, v in HY.items()}, '[%.1fs]' % (time.time() - t0), flush=True)

# ---------- (N) grow 2-dim polygons Q by number of lattice points ----------
levels = {3: {normal_form([(0, 0), (1, 0), (0, 1)]): None}}
for N in range(3, NMAX):
    nxt = {}
    for key in levels[N]:
        Q = nf_polygon(key)
        Qset = set(lattice_points(Q))
        assert len(Qset) == N
        for zx in range(-4 * N, 4 * N + 1):
            for zy in range(-2 * N, 2 * N + 1):
                z = (zx, zy)
                if z in Qset or inside(Q, z, False):
                    continue
                Hh = hull(Q + [z])
                B, A2, I = pick(Hh)
                if B + I == N + 1:
                    nxt.setdefault(normal_form(Hh), None)
    levels[N + 1] = nxt
print('2-dim lattice polygons by #lattice points:', {N: len(v) for N, v in levels.items()}, '[%.1fs]' % (time.time() - t0), flush=True)


def children(Q, Bwant=None):
    """all P with interior lattice points exactly Q cap Z^2 (Q 2-dim), Q subset P subset Q(-1).
    If Bwant: only those with B(P) = Bwant."""
    Qpts = set(lattice_points(Q))
    lay = [z for z in moved_out_points(Q) if z not in Qpts]
    found = {}

    def rec(idx, V, excl):
        # V current hull (CCW); excl: layer points decided outside
        inP = [z for z in lay if inside(V, z, False)]
        if any(inside(V, z, True) for z in inP):
            return
        if any(inside(V, z, False) for z in excl):
            return
        if Bwant is not None:
            if len(inP) > Bwant:
                return
            rest = [z for z in lay[idx:] if not inside(V, z, False)]
            if len(inP) + len(rest) < Bwant:
                return
        while idx < len(lay) and inside(V, lay[idx], False):
            idx += 1
        if idx == len(lay):
            if all(inside(V, q, True) for q in Qpts):
                B, A2, I = pick(V)
                assert I == len(Qpts) and B == len(inP)
                if Bwant is None or B == Bwant:
                    found.setdefault(normal_form(V), V)
            return
        z = lay[idx]
        rec(idx + 1, hull(V + [z]), excl)
        rec(idx + 1, V, excl + [z])

    rec(0, list(Q), [])
    return found, len(lay)


NH_all = {i: {} for i in range(3, FULL + 1)}
NH_B = {i: {} for i in range(3, NMAX + 1)}
maxlay = 0
for N in range(3, NMAX + 1):
    for key in levels[N]:
        Q = nf_polygon(key)
        if N <= FULL:
            f, nl = children(Q)
            NH_all[N].update(f)
        f, nl = children(Q, 2 * N + 2)
        maxlay = max(maxlay, nl)
        NH_B[N].update(f)
    print('  i=%d: non-hyperelliptic%s; with B=2i+2: %d   [%.1fs]'
          % (N, (' total %d' % len(NH_all[N])) if N <= FULL else '', len(NH_B[N]), time.time() - t0), flush=True)

print('\nTotal counts (hyperelliptic + non-hyperelliptic), compare Castryck 2012: i=2:45, 3:120, 4:211, 5:403, 6:714, 7:1023')
for i in range(2, FULL + 1):
    nh = len(NH_all.get(i, {}))
    print('  i=%d: %d + %d = %d' % (i, len(HY[i]), nh, len(HY[i]) + nh))

# B = 2i+2
res = {'hyper': {}, 'nonhyper': {}}
for i in range(2, NMAX + 5):
    sel = {k: V for k, V in HY[i].items() if pick(V)[0] == 2 * i + 2}
    res['hyper'][i] = [list(map(list, V)) for V in sel.values()]
for i in range(3, NMAX + 1):
    res['nonhyper'][i] = [list(map(list, V)) for V in NH_B[i].values()]
print('\nB = 2i+2:  hyperelliptic per i:', {i: len(v) for i, v in res['hyper'].items()})
print('           non-hyperelliptic per i:', {i: len(v) for i, v in res['nonhyper'].items()})
json.dump(res, open('polys_B2i2.json', 'w'))
print('max layer size', maxlay, '[%.1fs]' % (time.time() - t0))
