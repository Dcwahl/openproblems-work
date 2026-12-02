"""A 3-periodic graph with three pairwise non-isotopic tessellate embeddings (for the paper's Conjecture 2).

Construction.
  Base: the Freudenthal (Kuhn) triangulation of R^3 with vertex set Z^3. Each unit cube is cut into 6 tetrahedra
  along its main diagonal; two lattice points are adjacent iff their difference is +-(a nonzero 0/1 vector), so
  every vertex has degree 14.
  Decoration: in the one tetrahedron T0 = [0, e1, e1+e2, e1+e2+e3] of every unit cell, put an affine copy of the
  Schlegel diagram of a neighborly 4-polytope with 8 vertices (outer facet = T0). This adds 4 inner vertices that,
  with the 4 corners, span K8. Then stellar-subdivide two of the small tetrahedra (a new vertex joined to the 4
  corners of that small tetrahedron). The two subdivided cells are chosen so that (a) they are cells in all three
  diagrams, under suitable labellings, so the abstract graph is the same for all three, and (b) the 4 inner vertices
  get different neighbourhoods; condition (b) is needed to avoid barycentric collisions. Among such choices the
  script takes the first whose barycentric placement has no collisions and whose graph has no symmetry other than
  translations.

Checked here, exactly (rational arithmetic):
  1. the abstract periodic graph is identical for the three polytope types (same labelled edge list);
  2. its barycentric placement has no collisions (all vertices have distinct positions), every vertex has degree >= 3,
     and its only automorphisms are translations (space group P1), so every periodic embedding of it has its full
     symmetry and every periodic tiling carrying it is a proper tiling;
  3. in each of the three embeddings, the decorated cell is a straight-edge embedding, its new vertices lie strictly
     inside T0 (so the faces of T0 are not subdivided and the tiling fits the rest of the triangulation), and the
     small tetrahedra tile T0;
  4. the |lk| pattern of disjoint triangle pairs in the decorated K8 differs between every two types, under every
     relabelling and mirror image (computed again from the embedded coordinates).
The README explains why 4 implies that no ambient isotopy of R^3 (or homeomorphism) carries one embedding onto
another, even composed with a graph automorphism.
Writes net.cgd (Systre PERIODIC_GRAPH input) and embeddings.json.
"""
import itertools
import json
import sys
from fractions import Fraction as Fr

from sympy import QQ
from sympy.polys.matrices import DomainMatrix

from linking import (canonical_abs, check_embedding, check_subdivision, labelled_lk, schlegel, sub,
                     triangle_pairs)

CORNERS = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]  # T0; labels 0..3
FREUDENTHAL = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1), (1, 0, 1), (1, 1, 1)]


def relabel_options(facets, outer):
    """All bijections polytope-vertex -> label with the outer facet onto 0..3 and the rest onto 4..7."""
    inner = [v for v in range(8) if v not in outer]
    for p in itertools.permutations(outer):
        for q in itertools.permutations(inner):
            m = {p[i]: i for i in range(4)}
            m.update({q[i]: 4 + i for i in range(4)})
            yield m


def labelled_cells(facets, outer, m):
    return {tuple(sorted(m[v] for v in f)) for f in facets if f != outer}


def separates(cells):
    """Do these cells give the 4 inner vertices (labels 4..7) pairwise different sets of stellar neighbours?"""
    sig = [frozenset(k for k, c in enumerate(cells) if v in c) for v in range(4, 8)]
    return len(set(sig)) == 4


def candidates(types):
    """Yield labellings of the three types and two cells common to all three that separate the inner vertices.
    Type 1's inner labels are fixed (relabelling them is absorbed by types 2 and 3); its corner labels vary, since
    which corner of T0 gets which label matters for the symmetry of the result."""
    outers = [tuple(T["facets"][0]) for T in types]
    facets = [[tuple(f) for f in T["facets"]] for T in types]
    inner0 = [v for v in range(8) if v not in outers[0]]
    for p in itertools.permutations(outers[0]):
        m0 = {p[i]: i for i in range(4)}
        m0.update({inner0[i]: 4 + i for i in range(4)})
        yield from _candidates_given(m0, facets, outers)


def _candidates_given(m0, facets, outers):
    cells0 = labelled_cells(facets[0], outers[0], m0)
    for m1 in relabel_options(facets[1], outers[1]):
        c01 = cells0 & labelled_cells(facets[1], outers[1], m1)
        if len(c01) < 2:
            continue
        for m2 in relabel_options(facets[2], outers[2]):
            common = sorted(c01 & labelled_cells(facets[2], outers[2], m2))
            for pair in itertools.combinations(common, 2):
                if separates(pair):
                    yield [m0, m1, m2], list(pair), outers


def quotient_edges(stellar):
    """Edges (u, v, shift) of the quotient graph: the edge joins u in cell 0 to v in cell `shift`."""
    E = [("L", "L", d) for d in FREUDENTHAL]
    name = {i: "L" for i in range(4)}
    name.update({i: f"n{i}" for i in range(4, 8)})
    shift = {i: CORNERS[i] for i in range(4)}
    shift.update({i: (0, 0, 0) for i in range(4, 8)})
    for i in range(4, 8):
        for c in range(4):
            E.append((name[i], "L", CORNERS[c]))
        for j in range(i + 1, 8):
            E.append((name[i], name[j], (0, 0, 0)))
    for k, cell in enumerate(stellar):
        for v in cell:
            E.append((f"s{k}", name[v], shift[v]))
    return E


def barycentric(E):
    verts = sorted({u for u, _, _ in E} | {v for _, v, _ in E}, key=lambda s: (s != "L", s))
    nbrs = {v: [] for v in verts}
    for u, v, d in E:
        nbrs[u].append((v, d))
        nbrs[v].append((u, tuple(-x for x in d)))
    free = [v for v in verts if v != "L"]
    idx = {v: i for i, v in enumerate(free)}
    n = len(free)
    pos = {"L": (Fr(0),) * 3}
    rows = [[QQ(0)] * n for _ in range(n)]
    rhs = [[Fr(0)] * 3 for _ in range(n)]
    for v in free:
        i = idx[v]
        rows[i][i] += QQ(len(nbrs[v]))
        for w, d in nbrs[v]:
            if w != "L":
                rows[i][idx[w]] -= QQ(1)
            for k in range(3):
                rhs[i][k] += d[k]
    A = DomainMatrix(rows, (n, n), QQ)
    Ainv = A.inv()
    inv = [[Fr(int(e.numerator), int(e.denominator)) for e in row] for row in Ainv.to_list()]
    for v in free:
        i = idx[v]
        pos[v] = tuple(sum(inv[i][j] * rhs[j][k] for j in range(n)) for k in range(3))
    deg = {v: len(nbrs[v]) for v in verts}
    return pos, deg


def point_symmetries(E, pos):
    """Corner permutations pi of T0 that extend to automorphisms of the periodic graph.

    Every automorphism maps the K8 of T0 to the K8 of a translate (these are the only K8s) and lattice vertices to
    lattice vertices (the only degree-34 vertices); after a translation it permutes the corners of T0. Since the
    barycentric placement has no collisions, every automorphism acts on it as an affine map (Delgado-Friedrichs and
    O'Keeffe, Acta Cryst. A59 (2003) 351), which is fixed by the corner permutation. So it suffices to try the 24
    affine maps permuting the corners: keep those that map the placement onto itself and edges onto edges.
    If only the identity survives, the automorphism group is the translation group Z^3 (space group P1)."""
    C = [[Fr(x) for x in c] for c in CORNERS]
    B = [sub(C[i], C[0]) for i in (1, 2, 3)]  # columns of the basis matrix
    Bm = DomainMatrix([[QQ(B[j][k]) for j in range(3)] for k in range(3)], (3, 3), QQ).inv().to_list()
    Binv = [[Fr(int(e.numerator), int(e.denominator)) for e in r] for r in Bm]
    edges = set()
    for u, v, d in E:
        edges.add((u, v, tuple(d)))
        edges.add((v, u, tuple(-x for x in d)))
    found = []
    for pi in itertools.permutations(range(4)):
        D = [sub(C[pi[i]], C[pi[0]]) for i in (1, 2, 3)]
        M = [[sum(D[j][r] * Binv[j][c] for j in range(3)) for c in range(3)] for r in range(3)]  # M B = D
        if any(x.denominator != 1 for row in M for x in row):
            continue

        def A(x):
            y = sub(x, C[0])
            return [C[pi[0]][r] + sum(M[r][c] * y[c] for c in range(3)) for r in range(3)]
        f, off = {}, {}
        for v in pos:
            y = A(list(pos[v]))
            hits = [w for w in pos if all((y[k] - pos[w][k]).denominator == 1 for k in range(3))]
            if len(hits) != 1:
                break
            f[v] = hits[0]
            off[v] = [y[k] - pos[hits[0]][k] for k in range(3)]
        else:
            if len(set(f.values())) == len(pos) and all(
                    (f[u], f[v], tuple(int(off[v][k] + sum(M[k][c] * d[c] for c in range(3)) - off[u][k])
                                       for k in range(3))) in edges for u, v, d in E):
                found.append(pi)
    return found


def bary_T0(p):
    """Barycentric coordinates of p with respect to the corners of T0 = [0, e1, e1+e2, e1+e2+e3]."""
    x, y, z = p
    return [1 - x, x - y, y - z, z]


def affine_to_T0(Y, outer_labels):
    """Affine map R^3 -> R^3 sending Y[outer vertex with label c] to CORNERS[c]. Returns a function."""
    src = [Y[outer_labels[c]] for c in range(4)]
    dst = [[Fr(x) for x in CORNERS[c]] for c in range(4)]
    S = [sub(src[c], src[0]) for c in (1, 2, 3)]  # rows
    D = [sub(dst[c], dst[0]) for c in (1, 2, 3)]
    M = DomainMatrix([[QQ(x) for x in r] for r in S], (3, 3), QQ).inv().to_list()
    Minv = [[Fr(int(e.numerator), int(e.denominator)) for e in r] for r in M]

    def f(y):
        w = sub(y, src[0])
        coef = [sum(w[k] * Minv[k][j] for k in range(3)) for j in range(3)]  # w = sum coef_j S_j
        return [dst[0][k] + sum(coef[j] * D[j][k] for j in range(3)) for k in range(3)]
    return f


def main():
    types = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "types.json"))
    tried, collide, symmetric = 0, 0, 0
    for maps, stellar, outers in candidates(types):
        tried += 1
        E = quotient_edges(stellar)
        pos, deg = barycentric(E)
        verts = sorted(pos)
        collision_free = all(any((pos[v][k] - pos[w][k]).denominator != 1 for k in range(3))
                             for v, w in itertools.combinations(verts, 2))
        if not collision_free:
            collide += 1
            continue
        syms = point_symmetries(E, pos)
        if syms != [(0, 1, 2, 3)]:
            symmetric += 1
            continue
        break
    else:
        print("no collision-free, symmetry-free choice of two common cells; FAILED")
        sys.exit(1)
    print(f"candidate {tried} is the first that works ({collide} rejected for barycentric collisions, "
          f"{symmetric} for having a symmetry other than translations)")
    print(f"stellar-subdivided cells (labels; 0..3 = corners of T0, 4..7 = inner): {stellar}")
    print(f"corner permutations of T0 that extend to graph automorphisms: {syms} "
          f"(only the identity: the automorphism group is the translation group, space group P1)")
    ok = collision_free and min(deg.values()) >= 3 and syms == [(0, 1, 2, 3)]
    print(f"quotient graph: {len(verts)} vertices per cell, degrees {dict(sorted(deg.items()))}")
    print("barycentric placement:")
    for v in verts:
        print(f"  {v}: ({', '.join(str(x) for x in pos[v])})")
    print(f"no barycentric collisions: {collision_free}")

    pairs = triangle_pairs()
    canon = []
    embeddings = {}
    for T, m, outer in zip(types, maps, outers):
        facets = [tuple(f) for f in T["facets"]]
        Y = schlegel(T["points"], facets, outer)
        inv = {lab: v for v, lab in m.items()}
        f = affine_to_T0(Y, {c: inv[c] for c in range(4)})
        X = [None] * 8
        for v in range(8):
            X[m[v]] = f(Y[v])
        assert all(X[c] == [Fr(x) for x in CORNERS[c]] for c in range(4))
        cells = sorted(labelled_cells(facets, outer, m))
        assert all(c in cells for c in stellar)
        # stellar points at cell centroids; small tetrahedra after subdivision
        S = [[sum(X[v][k] for v in c) / 4 for k in range(3)] for c in stellar]
        pts = X + S
        small = [c for c in cells if c not in stellar]
        for k, c in enumerate(stellar):
            for face in itertools.combinations(c, 3):
                small.append(face + (8 + k,))
        edges = sorted({tuple(sorted(e)) for c in small for e in itertools.combinations(c, 2)})
        emb = check_embedding(pts, edges)
        til = check_subdivision(pts, small, (0, 1, 2, 3))
        interior = all(0 < x < 1 for p in pts[4:] for x in bary_T0(p))  # so the faces of T0 are not subdivided
        L = labelled_lk(X, pairs)
        canon.append(canonical_abs(L))
        ok &= emb and til and interior
        print(f"type {T['type']}: decorated cell is an embedding {emb}; {len(small)} small tetrahedra tile T0 {til}; "
              f"new vertices strictly inside T0 {interior}; "
              f"{sum(1 for v in L.values() if v)} linked triangle pairs in the K8")
        embeddings[f"type{T['type']}"] = {
            "inner_vertices": {f"n{v}": [str(x) for x in X[v]] for v in range(4, 8)},
            "stellar_vertices": {f"s{k}": [str(x) for x in S[k]] for k in range(len(stellar))},
            "small_tetrahedra_labels": [list(c) for c in small],
        }
    for a, b in itertools.combinations(range(3), 2):
        d = canon[a] != canon[b]
        print(f"types {types[a]['type']} and {types[b]['type']}: |lk| patterns inequivalent: {d}")
        ok &= d

    with open("net.cgd", "w") as fh:
        fh.write("PERIODIC_GRAPH\nID tessellate-counterexample\nEDGES\n")
        num = {v: i + 1 for i, v in enumerate(verts)}
        for u, v, d in E:
            fh.write(f"  {num[u]} {num[v]}  {d[0]} {d[1]} {d[2]}\n")
        fh.write("END\n")
        fh.write("# vertex numbering: " + ", ".join(f"{num[v]}={v}" for v in verts) + "\n")
    with open("embeddings.json", "w") as fh:
        json.dump({"T0_corners": CORNERS, "stellar_cells": stellar, "quotient_edges": E,
                   "barycentric": {v: [str(x) for x in pos[v]] for v in verts}, "embeddings": embeddings}, fh, indent=1)
    print("\nALL CHECKS PASSED" if ok else "\nSOME CHECK FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
