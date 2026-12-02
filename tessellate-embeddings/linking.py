"""Schlegel diagrams of the neighborly 4-polytopes in types.json, as straight-edge embeddings of K8 in R^3,
and exact linking numbers of every pair of vertex-disjoint triangles.

All arithmetic is exact (fractions.Fraction). For each polytope type the script:
  1. builds the Schlegel diagram from a chosen outer facet (central projection from a point just beyond it);
  2. verifies it is an embedding: no two edges meet except at a shared endpoint;
  3. verifies the projected facets tile the outer facet (check_subdivision: faces match up in pairs, adjacent
     cells lie on opposite sides of their common face, volumes add up);
  4. computes lk(T1, T2) for all 280 pairs of disjoint triangles from signed crossings of generic planar
     projections (four directions, each of which must be generic, with over-crossings equal to under-crossings),
     and again without projecting, as the signed number of times T2 pierces the flat disk spanned by T1 and T1 the
     disk of T2; all six numbers must agree;
  5. checks Conway-Gordon: in every K6 subgraph, the sum of lk over its 10 triangle pairs is odd, and that the
     triangles occurring in a linked pair are exactly the triangles that are not 2-faces of the polytope;
  6. repeats with a second outer facet and checks the labelled |lk| values do not change.
Then it compares the types up to every relabelling of the 8 vertices (all 8! permutations) and up to mirror
image (only |lk| is used). Two embeddings related by an ambient isotopy, possibly composed with a reflection
and a graph automorphism, must have the same unlabelled |lk| pattern.
"""
import itertools
import json
import sys
from collections import Counter
from fractions import Fraction as Fr


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def det3(a, b, c):
    return dot(a, cross(b, c))


def normal4(p0, p1, p2, p3):
    u = [sub(p, p0) for p in (p1, p2, p3)]
    n = []
    for k in range(4):
        cols = [i for i in range(4) if i != k]
        n.append((-1) ** k * det3(*[[row[i] for i in cols] for row in u]))
    return n


def outward(pts, f):
    n = normal4(*[pts[i] for i in f])
    b = dot(n, pts[f[0]])
    other = next(j for j in range(len(pts)) if j not in f)
    if dot(n, pts[other]) > b:
        n, b = [-x for x in n], -b
    return n, b


def schlegel(pts, facets, outer):
    """Rational 3D coordinates of the Schlegel diagram with outer facet `outer`."""
    pts = [[Fr(x) for x in p] for p in pts]
    halfspaces = {f: outward(pts, f) for f in facets}
    nF, bF = halfspaces[outer]
    c = [sum(pts[i][k] for i in outer) / 4 for k in range(4)]
    eps = Fr(1)
    while True:
        O = [c[k] + eps * nF[k] for k in range(4)]
        if dot(nF, O) > bF and all(dot(n, O) < b for f, (n, b) in halfspaces.items() if f != outer):
            break
        eps /= 2
    proj = []
    for x in pts:
        t = (bF - dot(nF, O)) / dot(nF, sub(x, O))
        proj.append([O[k] + t * (x[k] - O[k]) for k in range(4)])
    drop = next(k for k in range(4) if nF[k] != 0)  # the hyperplane projects isomorphically onto the other 3 axes
    return [[p[k] for k in range(4) if k != drop] for p in proj]


def segments_meet(p, q, r, s):
    """Do closed 3D segments pq and rs intersect? Exact."""
    d1, d2, w = sub(q, p), sub(s, r), sub(r, p)
    if det3(d1, d2, w) != 0:
        return False  # not coplanar
    n = cross(d1, d2)
    if any(n):
        # coplanar, not parallel: solve p + a d1 = r + b d2
        nn = dot(n, n)
        a = dot(cross(w, d2), n) / nn
        b = dot(cross(w, d1), n) / nn
        return 0 <= a <= 1 and 0 <= b <= 1
    if any(cross(d1, w)):
        return False  # parallel, distinct lines
    L = dot(d1, d1)  # collinear: overlap of parameter intervals
    t0, t1 = sorted([dot(sub(r, p), d1) / L, dot(sub(s, p), d1) / L])
    return t1 >= 0 and t0 <= 1


def check_embedding(X, edges):
    for (a, b), (c, d) in itertools.combinations(edges, 2):
        shared = {a, b} & {c, d}
        if not shared:
            if segments_meet(X[a], X[b], X[c], X[d]):
                return False
        else:
            v = shared.pop()
            o1 = b if a == v else a
            o2 = d if c == v else c
            u1, u2 = sub(X[o1], X[v]), sub(X[o2], X[v])
            if not any(cross(u1, u2)) and dot(u1, u2) > 0:
                return False  # overlapping collinear edges at a shared vertex
    return True


def tet_vol(X, f):
    a, b, c, d = (X[i] for i in f)
    return det3(sub(b, a), sub(c, a), sub(d, a))


def check_subdivision(X, cells, outer):
    """Do the tetrahedra `cells` (vertex-index 4-tuples) tile the tetrahedron `outer`? Checks, exactly:
    (a) every cell is non-degenerate and its vertices lie in the closed outer tetrahedron;
    (b) every triangle of a cell lies in exactly two cells, except the 4 faces of `outer`, which lie in exactly one;
    (c) across every interior triangle the two cells lie on opposite sides;
    (d) the cell volumes add up to the volume of `outer`.
    By (a)-(c) the cells form a pseudomanifold mapped into `outer`, locally injectively across faces, with boundary
    onto its boundary; so almost every point of `outer` is covered the same number of times, and by (d) that number
    is 1. (For Schlegel diagrams this is also a theorem: Ziegler, Lectures on Polytopes, 5.2.)"""
    if any(tet_vol(X, c) == 0 for c in cells):
        return False
    for c in cells:  # (a): barycentric coordinates w.r.t. outer are all >= 0
        for v in c:
            if any(tet_vol(X, tuple(v if i == j else outer[i] for i in range(4))) * tet_vol(X, outer) < 0
                   for j in range(4)):
                return False
    faces = {}
    for c in cells:
        for f in itertools.combinations(sorted(c), 3):
            faces.setdefault(f, []).append(c)
    boundary = {tuple(sorted(f)) for f in itertools.combinations(outer, 3)}
    for f, cs in faces.items():
        if len(cs) != (1 if f in boundary else 2):
            return False
        if len(cs) == 2:  # (c)
            (o1,), (o2,) = [tuple(set(c) - set(f)) for c in cs]
            s1 = tet_vol(X, f + (o1,))
            s2 = tet_vol(X, f + (o2,))
            if s1 * s2 >= 0:
                return False
    if not boundary <= set(faces):
        return False
    return sum(abs(tet_vol(X, c)) for c in cells) == abs(tet_vol(X, outer))


def check_tiling(X, facets, outer):
    return check_subdivision(X, [f for f in facets if f != outer], outer)


def lk(X, c1, c2, shear):
    """Linking number of two disjoint closed polygons (vertex lists) by signed crossings, projecting along
    (alpha, beta, 1). Returns None if the projection is not generic."""
    al, be = shear

    def p2(v):
        return (v[0] - al * v[2], v[1] - be * v[2])

    def orient(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    over = under = 0  # crossings where c1 passes over c2, and under it; each sum is lk
    for i in range(len(c1)):
        A0, A1 = X[c1[i]], X[c1[(i + 1) % len(c1)]]
        a0, a1 = p2(A0), p2(A1)
        for j in range(len(c2)):
            B0, B1 = X[c2[j]], X[c2[(j + 1) % len(c2)]]
            b0, b1 = p2(B0), p2(B1)
            o = [orient(a0, a1, b0), orient(a0, a1, b1), orient(b0, b1, a0), orient(b0, b1, a1)]
            if 0 in o:
                return None
            if (o[0] > 0) != (o[1] > 0) and (o[2] > 0) != (o[3] > 0):
                s = o[2] / (o[2] - o[3])  # parameter along A where the images cross
                t = o[0] / (o[0] - o[1])
                pa = [A0[k] + s * (A1[k] - A0[k]) for k in range(3)]
                pb = [B0[k] + t * (B1[k] - B0[k]) for k in range(3)]
                e = det3(sub(A1, A0), sub(B1, B0), sub(pa, pb))
                assert e != 0
                if pa[2] > pb[2]:
                    over += 1 if e > 0 else -1
                else:
                    under += 1 if e > 0 else -1
    assert over == under, (over, under)
    return over


def lk_disk(X, t, u):
    """Second, projection-free method: t is a triangle, so it bounds the flat triangular disk D. lk(t, u) is the
    signed number of times the closed polygon u pierces D (sign of n . direction, n = right-hand normal of t).
    Returns None if u meets the plane of D in a non-generic way (through D's boundary, or an edge lying in it)."""
    a, b, c = (X[i] for i in t)
    n = cross(sub(b, a), sub(c, a))
    total = 0
    for j in range(len(u)):
        p, q = X[u[j]], X[u[(j + 1) % len(u)]]
        sp, sq = dot(n, sub(p, a)), dot(n, sub(q, a))
        if sp == 0 or sq == 0:
            return None
        if (sp > 0) == (sq > 0):
            continue
        r = [p[k] + sp / (sp - sq) * (q[k] - p[k]) for k in range(3)]  # point where pq meets the plane
        w = [det3(n, sub(b, a), sub(r, a)), det3(n, sub(c, b), sub(r, b)), det3(n, sub(a, c), sub(r, c))]
        if 0 in w:
            return None
        if all(x > 0 for x in w) or all(x < 0 for x in w):
            total += 1 if sq > sp else -1
    return total


SHEARS = [(Fr(3, 7), Fr(5, 11)), (Fr(-2, 13), Fr(7, 17)), (Fr(11, 19), Fr(-3, 23)), (Fr(1, 29), Fr(13, 31))]


def lk_robust(X, c1, c2):
    """lk by crossings in all four projection directions (each must be generic, and over-crossings must equal
    under-crossings), and, for triangles, by disk piercing both ways round. All must agree."""
    raw = [lk(X, c1, c2, s) for s in SHEARS]
    assert None not in raw and len(set(raw)) == 1, f"non-generic or disagreeing projections {raw}"
    v = raw[0]
    if len(c1) == 3 and len(c2) == 3:
        d = [lk_disk(X, c1, c2), lk_disk(X, c2, c1)]
        assert d == [v, v], f"crossing count {v} disagrees with disk piercing {d}"
    return v


def triangle_pairs(n=8):
    tris = list(itertools.combinations(range(n), 3))
    return [(t, u) for t, u in itertools.combinations(tris, 2) if not set(t) & set(u)]


def labelled_lk(X, pairs):
    return {(t, u): lk_robust(X, list(t), list(u)) for t, u in pairs}


def canonical_abs(L, n=8):
    """Lexicographically smallest relabelling of the |lk| pattern over all n! vertex permutations."""
    items = [(t, u, abs(v)) for (t, u), v in L.items() if v != 0]
    best = None
    for perm in itertools.permutations(range(n)):
        key = sorted(tuple(sorted((tuple(sorted(perm[i] for i in t)), tuple(sorted(perm[i] for i in u)))))
                     + (v,) for t, u, v in items)
        if best is None or key < best:
            best = key
    return tuple(best)


def linking_graph_invariants(L):
    """Simple relabelling- and mirror-invariant numbers of the linking graph (triangles; edges = pairs with lk != 0)."""
    adj = {}
    for (a, b), v in L.items():
        if v:
            adj.setdefault(a, set()).add(b)
            adj.setdefault(b, set()).add(a)
    degseq = dict(sorted(Counter(len(n) for n in adj.values()).items()))
    e33 = sum(1 for (a, b), v in L.items() if v and len(adj[a]) == 3 and len(adj[b]) == 3)
    return degseq, e33


def automorphisms(facets, n=8):
    fset = {tuple(sorted(f)) for f in facets}
    return sum(1 for p in itertools.permutations(range(n)) if {tuple(sorted(p[i] for i in f)) for f in facets} == fset)


def is_cyclic(facets, n=8):
    """Gale's evenness condition for some cyclic order of the vertices (identifies the cyclic polytope C(8,4))."""
    fset = [tuple(sorted(f)) for f in facets]

    def gale(order):
        pos = {v: i for i, v in enumerate(order)}
        for f in fset:
            s = sorted(pos[v] for v in f)
            for i, j in itertools.combinations(range(n), 2):
                if i not in s and j not in s and sum(1 for k in s if i < k < j) % 2:
                    return False
        return True
    return any(gale((0,) + p) for p in itertools.permutations(range(1, n)))


def main():
    types = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "types.json"))
    pairs = triangle_pairs()
    ok = True
    summary = []
    for T in types:
        pts, facets = T["points"], [tuple(f) for f in T["facets"]]
        edges = sorted({e for f in facets for e in itertools.combinations(f, 2)})
        Ls = []
        for outer in (facets[0], facets[-1]):
            X = schlegel(pts, facets, outer)
            emb = check_embedding(X, edges)
            til = check_tiling(X, facets, outer)
            L = labelled_lk(X, pairs)
            cg = all(sum(v for (t, u), v in L.items() if set(t) | set(u) <= set(six)) % 2 == 1
                     for six in itertools.combinations(range(8), 6))
            ok &= emb and til and cg
            print(f"type {T['type']}, outer facet {outer}: embedding {emb}, tiles the outer facet {til}, "
                  f"Conway-Gordon parity in all 28 K6 {cg}")
            Ls.append(L)
        same = all(abs(Ls[0][p]) == abs(Ls[1][p]) for p in pairs)
        ok &= same
        print(f"  |lk| independent of the outer facet: {same}")
        L = Ls[0]
        dist = Counter(abs(v) for v in L.values())
        linked_tris = sorted({t for (a, b), v in L.items() if v for t in (a, b)})
        faces2 = {t for f in facets for t in itertools.combinations(sorted(f), 3)}
        nonfaces = [t for t in itertools.combinations(range(8), 3) if t not in faces2]
        same_as_nonfaces = linked_tris == nonfaces
        ok &= same_as_nonfaces
        degseq, e33 = linking_graph_invariants(L)
        print(f"  polytope: cyclic C(8,4) {is_cyclic(facets)}, {automorphisms(facets)} combinatorial automorphisms; "
              f"the {len(linked_tris)} linked triangles are exactly the non-2-face triangles: {same_as_nonfaces}")
        print(f"  linking graph: degree sequence {degseq}; edges joining two degree-3 triangles: {e33}")
        summary.append({"type": T["type"], "abs_lk_distribution": dict(sorted(dist.items())),
                        "linked_pairs": sum(1 for v in L.values() if v),
                        "triangles_in_some_linked_pair": len(linked_tris),
                        "e33": e33, "canonical": canonical_abs(L)})
        print(f"  |lk| distribution over the 280 disjoint triangle pairs: {dict(sorted(dist.items()))}; "
              f"{len(linked_tris)} triangles are in some linked pair")
    print()
    for a, b in itertools.combinations(summary, 2):
        diff = a["canonical"] != b["canonical"]
        print(f"types {a['type']} and {b['type']}: |lk| patterns differ under every relabelling and mirror: {diff} "
              f"(simple invariant: {a['e33']} vs {b['e33']})")
        ok &= diff
    print("\nALL CHECKS PASSED" if ok else "\nSOME CHECK FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
