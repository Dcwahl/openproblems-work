"""Faster version of polyenum.py's non-hyperelliptic part, to reach the ELEMENTARY bound i <= 17 (Lemma WB').
Growth step: if Q' = conv(Q + z) has exactly one lattice point more than Q, then z is at lattice distance 1 beyond
every edge line of Q that it lies beyond (Pick on conv(edge, z)), so z is in the layer Q(-1) minus Q.  Hence candidates
are the layer points only.  Children P of Q (interior points exactly Q cap Z^2, B(P) = 2|Q cap Z^2| + 2) as in polyenum.py.
Sanity: level sizes and full counts for i <= FULL are compared with polyenum.py / Castryck's table."""
import os, sys, time, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
from certify import watchdog
watchdog(2000)
from polylib import *

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 17
FULL = int(sys.argv[2]) if len(sys.argv) > 2 else 9
t0 = time.time()
levels = {3: [normal_form([(0, 0), (1, 0), (0, 1)])]}
for N in range(3, NMAX):
    nxt = {}
    for key in levels[N]:
        Q = nf_polygon(key)
        Qset = set(lattice_points(Q))
        for z in moved_out_points(Q):
            if z in Qset:
                continue
            Hh = hull(Q + [z])
            B, A2, I = pick(Hh)
            if B + I == N + 1:
                nxt.setdefault(normal_form(Hh), None)
    levels[N + 1] = list(nxt)
    print('  2-dim lattice polygons with %d lattice points: %d  [%.1fs]' % (N + 1, len(nxt), time.time() - t0), flush=True)




def children(Q, Bwant=None):
    Qpts = set(lattice_points(Q))
    lay = [z for z in moved_out_points(Q) if z not in Qpts]
    found = {}

    def rec(idx, V, excl):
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
    return found


res = {}
for N in range(3, NMAX + 1):
    allc = {}
    bc = {}
    for key in levels[N]:
        Q = nf_polygon(key)
        if N <= FULL:
            allc.update(children(Q))
        bc.update(children(Q, 2 * N + 2))
    res[N] = [list(map(list, V)) for V in bc.values()]
    print('i=%2d: %s non-hyperelliptic with B = 2i+2: %d  [%.1fs]'
          % (N, ('all non-hyperelliptic %d;' % len(allc)) if N <= FULL else '', len(bc), time.time() - t0), flush=True)
json.dump(res, open('nonhyper_B2i2_to%d.json' % NMAX, 'w'))
old = json.load(open('polys_B2i2.json'))['nonhyper']
same = all(sorted(normal_form(hull([tuple(v) for v in V])) for V in res[N]) ==
           sorted(normal_form(hull([tuple(v) for v in V])) for V in old[str(N)]) for N in range(3, 10))
print('agrees with polyenum.py for i <= 9:', same, '[%.1fs]' % (time.time() - t0))
