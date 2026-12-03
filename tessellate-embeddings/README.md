# A graph can have more than one tessellate embedding

**Problem** (openproblems.space, problem 439337763905). M. O'Keeffe and M. M. J. Treacy, "Embeddings of Graphs:
Tessellate and Decussate Structures", *International Journal of Topology* 1 (2024) 1–10,
[doi:10.3390/ijt1010001](https://doi.org/10.3390/ijt1010001). The abstract says: *"We conjecture that a graph has at
most one tessellate embedding."* The conclusions state it twice:

> Conjecture 1: if a graph admits tilings, each tiling carries an ambient isotopic embedding of that graph.
>
> Conjecture 2: there is, at most, only one tessellate ambient isotopy of a periodic graph.
>
> We know of no counterexamples of graphs with two or more tessellate ambient isotopies (embeddings).

**Answer: false, in both settings.**

1. **Finite graphs (the abstract's statement and Conjecture 1).** The complete graph K8 has at least three tessellate
   embeddings, and no two of them are ambient isotopic. They are the Schlegel diagrams of the three neighborly
   4-polytopes with 8 vertices.
2. **Periodic graphs (Conjecture 2).** There is a 3-periodic graph with three tessellate embeddings, no two of them
   ambient isotopic. It has 7 vertices per primitive cell, every vertex has degree at least 4, and its barycentric
   placement has no collisions, so it is a "crystallographic" graph in the paper's sense. Its only symmetries are
   translations (space group P1). So each of the three tilings has the full symmetry of the graph, which makes it a
   *proper* tiling in the paper's sense.

In both cases the embeddings are distinct in the strongest sense. No homeomorphism of R³ (orientation-preserving or
not, so mirror images are included) carries one onto another, even after relabelling the graph by any automorphism.

Everything is computed in exact rational arithmetic and checked by CI (see [Reproduce](#reproduce)).

## What "tessellate embedding" means here

The paper does not give a formal definition. It says: "Structures whose graph admits a tiling are called tessellate".
Tiles are "generalized polyhedral cages", which may have 2-coordinated vertices. Its finite examples fix the meaning
for finite graphs:

- K5: "four tetrahedra inside an envelope of a fifth tetrahedron. This is the Schlegel diagram of the
  4-dimensional simplex".
- K33: "two extended 3-theta cages inside an envelope that is also an extended 3-theta cage".

So an embedding of a finite graph is tessellate when the embedded graph is exactly the union of the edges of a
decomposition of a ball into tiles, with the outside of the ball (the "envelope") counted as one more tile. For a
periodic graph, the tiles fill all of R³. "The same topology" means ambient isotopic, as in the paper. We use only
this reading, and the tiles in our examples are ordinary tetrahedra, the simplest kind of tile.

## 1. K8 has three tessellate embeddings

**The embeddings.** A 4-polytope is *neighborly* if every two vertices are joined by an edge, so its graph is a
complete graph. With 8 vertices there are exactly three combinatorial types (Grünbaum and Sreedharan, 1967; see
Grünbaum, *Convex Polytopes*, §7.2). One is the cyclic polytope C(8,4); the other two are not cyclic. `neighborly.py`
finds integer realizations of all three by a seeded random search. Each is simplicial with 20 facets.

| type | vertices in Z⁴ (as found by `neighborly.py`) | cyclic? | combinatorial automorphisms |
|---|---|---|---|
| 1 | (-244,597,-1459,3566) (-182,331,-601,1094) (-120,144,-172,207) (-61,38,-23,14) (-33,11,-4,1) (61,37,22,14) (67,45,30,20) (216,465,1003,2164) | yes, C(8,4) | 16 |
| 2 | (-209,385,-776,1538) (-161,242,-397,596) (-133,210,-307,437) (-69,59,-48,25) (-36,15,-10,-3) (85,65,63,51) (209,438,946,1977) (245,576,1388,3336) | no | 2 |
| 3 | (-305,875,-2558,7555) (-183,354,-655,1181) (-40,57,-49,44) (-17,1,-19,-17) (43,-2,-1,31) (72,73,90,76) (239,419,845,1768) (260,564,1316,3118) | no | 4 |

The Schlegel diagram of a 4-polytope P is the central projection of ∂P, from a point just outside one facet F, into
the hyperplane of F. The result is a straight-edge embedding of the graph of P in R³ in which the other facets tile F.
For the polytopes above, that is K8 drawn with straight edges and 19 tetrahedra filling an outer tetrahedron. With the
outer tetrahedron as the envelope this is a tessellate embedding, built exactly like the paper's K5. That Schlegel
diagrams are polytopal complexes is a theorem (Ziegler, *Lectures on Polytopes*, §5.2). `linking.py` also checks it
directly for these three:
- no two edges meet except at a shared endpoint;
- the 19 tetrahedra are non-degenerate;
- every interior triangle is shared by exactly two of them, lying on opposite sides of it;
- the faces of the outer tetrahedron are each used once;
- the volumes add up to the outer tetrahedron's.

**The invariant.** Take two vertex-disjoint triangles T and U in an embedded K8 and let lk(T, U) be their linking
number. Its absolute value |lk(T, U)| does not depend on how T and U are oriented. It is also unchanged by every
homeomorphism h of R³, orientation-reversing ones included, because h induces an isomorphism
H₁(R³ ∖ U) → H₁(R³ ∖ h(U)) ≅ Z that sends a meridian of U to ± a meridian of h(U). A graph automorphism only permutes
the triangles. So the following object is unchanged by any homeomorphism of R³ together with any automorphism of K8,
once we allow relabelling the 8 vertices. We call it the **linking graph**: its nodes are the 56 triangles, and two
nodes are joined when the triangles are disjoint with lk ≠ 0.

**Computation** (`linking.py`, exact). For each type, lk is computed for all 280 pairs of disjoint triangles in two
independent ways, which must agree for every pair:
- from signed crossings in a planar projection, for four projection directions. Each projection must be generic, and
  the crossings where T passes over U must give the same number as those where it passes under;
- without projecting: a triangle bounds a flat triangular disk, so lk(T, U) is the signed number of times U pierces
  the disk of T. This is done both ways round, disk of T and disk of U.

Results:

| type | pairs with \|lk\| = 1 | pairs with \|lk\| ≥ 2 | degree sequence of the linking graph (non-isolated nodes; the other 40 triangles have degree 0) | edges joining two degree-3 nodes |
|---|---|---|---|---|
| 1 (cyclic) | 28 | 0 | 3⁸ 4⁸ | **8** |
| 2 | 28 | 0 | 3⁹ 4⁶ 5¹ | **7** |
| 3 | 28 | 0 | 3⁸ 4⁸ | **6** |

The last column differs for every two types, so **the three tessellate embeddings of K8 are pairwise not ambient
isotopic, not even up to mirror image and relabelling.** The script confirms this a second way: it compares the
linking graphs directly by brute force over all 8! relabellings.

The script also checks the following, as sanity checks:
- **Conway–Gordon.** Every K6 subgraph has an odd sum of linking numbers over its 10 triangle pairs. In fact each of
  the 28 K6 subgraphs has exactly one linked pair, with |lk| = 1, the minimum Conway–Gordon allows.
- **Linked triangles.** The 16 triangles that occur in a linked pair are exactly the triangles that are not 2-faces of
  the polytope. (A 2-face bounds a disk that misses the rest of the graph, so it cannot be linked.)
- **Choice of outer facet.** Redoing everything with a second outer facet gives the same labelled |lk| values.

Two side remarks on the paper:
- K6 and K7 also have tessellate embeddings: the Schlegel diagrams of C(6,4) and C(7,4). The paper shows two
  embeddings of K6, neither of them tessellate, and says this leaves the canonical embedding of K6 "moot".
- By Conway–Gordon, every embedding of K6 contains a linked pair of triangles, tessellate ones included. So
  "contains a link" does not imply "decussate". The paper's mok example (linked 6-rings in a tessellate structure)
  already shows this.

## 2. A periodic graph with three tessellate embeddings

**The base.** Start from the Freudenthal (Kuhn) triangulation of R³. Its vertices are Z³, each unit cube is cut into 6
tetrahedra around its main diagonal, and two lattice points are adjacent when their difference is ± a nonzero 0/1
vector, so every vertex has degree 14. Let T0 be the tetrahedron with corners (0,0,0), (1,0,0), (1,1,0), (1,1,1).

**The decoration.** In T0 and in each of its translates (one per unit cell):
1. Put an affine copy of the Schlegel diagram of a neighborly polytope of type k, with its outer facet mapped onto
   T0. This adds 4 inner vertices n4, n5, n6, n7 which, with the corners c0..c3 of T0, span a K8.
2. Stellar-subdivide two of the 19 small tetrahedra: put a vertex s0 inside the cell (c1, c3, n5, n6) and a vertex s1
   inside (c2, c3, n4, n5), each joined to that cell's 4 corners.

`periodic.py` chooses the labellings of the three types so that these two cells are cells in all three diagrams.
Then the abstract graph G (the list of labelled edges) is literally the same for k = 1, 2, 3. The three embeddings
E1, E2, E3 differ only in where the decoration's inner vertices sit inside T0.

In each Eₖ the tiles are tetrahedra: the 5 undecorated tetrahedra of every cube, and 25 small ones in each translate
of T0. The new vertices lie strictly inside T0 (checked), so the faces of T0 are not subdivided and the small
tetrahedra meet the neighbouring undecorated ones face to face. So each Eₖ is a tessellate embedding of G.

**G is crystallographic.** Its quotient graph (`net.cgd`, in Systre's PERIODIC_GRAPH format) has 7 vertices with
degrees 34, 9, 8, 8, 7, 4, 4. The exact barycentric placement (lattice vertex at the origin) is:

| vertex | barycentric position |
|---|---|
| L (lattice) | (0, 0, 0) |
| n4 | (7/9, 683/1260, 5/18) |
| n5 | (277/351, 757/1404, 203/702) |
| n6 | (7/9, 647/1260, 5/18) |
| n7 | (268/351, 721/1404, 185/702) |
| s0 | (313/351, 25217/49140, 275/702) |
| s1 | (313/351, 37853/49140, 275/702) |

No two of these positions differ by a lattice vector, so the placement has no collisions. The stellar vertices are
needed for this: without them n4..n7 are twins (same neighbours), and twins always collide.

**G has no symmetry except translations (space group P1).** Every automorphism of G maps the K8 of T0 to the K8 of a
translate (see below), and lattice vertices to lattice vertices, since they are the only vertices of degree 34. Since
the placement has no collisions, every automorphism acts on it as an affine map (Delgado-Friedrichs and O'Keeffe,
*Acta Cryst.* A59 (2003) 351). That map is fixed by how it permutes the corners of T0, after a translation.
`periodic.py` tries all 24 corner permutations, and only the identity maps the placement and the edges onto
themselves.

So every periodic embedding of G has the full symmetry of G, and each of the three tilings is a proper tiling. This
condition shaped the choice of cells. A first version subdivided (c1, c2, n5, n6) instead of (c1, c3, n5, n6). The
referee found that this graph has a mirror symmetry (space group Cm) that two of the three embeddings cannot carry,
which would break the example under a proper-tiling reading. `periodic.py` now rejects every choice of cells with a
collision or with a symmetry other than a translation. It tries candidates in a fixed order and takes the first that
passes, number 41670.

**Why E1, E2, E3 are pairwise non-isotopic.**
1. *The K8 subgraphs of G are exactly the decorated cells.* An inner vertex n is adjacent only to the 7 other
   vertices of its cell and to degree-4 stellar vertices. So a K8 through n is that cell. A stellar vertex has degree
   4, so it lies in no K8. A K8 made only of lattice vertices is impossible, since the largest clique in the
   Freudenthal graph has 4 vertices (a clique is a chain under the coordinatewise order).
2. *The invariant.* Suppose a homeomorphism h of R³ and an automorphism φ of G satisfy h ∘ Eᵢ = Eⱼ ∘ φ. Then φ maps
   the K8 of a decorated cell to the K8 of some decorated cell, and h carries the one to the other, so |lk| of
   corresponding triangle pairs agree. In Eₖ every decorated K8 is an affine image of the type-k Schlegel diagram, so
   its linking graph is the type-k one. By part 1, the linking graphs of types i and j are not isomorphic when i ≠ j.
   `periodic.py` recomputes them from the embedded coordinates to confirm this.

So G has three tessellate embeddings, pairwise not ambient isotopic, each carrying a proper tiling. This holds for any
ambient isotopy of R³, not only isotopies through periodic embeddings, and also up to mirror image.

## What this does not settle

- **Nicer graphs.** Both examples are built from K8, which is far denser than chemical nets, and so are intrinsically
  linked. The periodic graph has a vertex of degree 34 and no symmetry except translations. Neither says anything
  about the nets the paper studies (ana, rhr, bmn, mok, fau, ...), nor about vertex- or edge-transitive nets, nor
  about nets of low coordination. A version of the conjecture restricted to such nets is untouched. The same authors' follow-up, *Symmetric
  vertex- and edge-transitive 3-periodic nets* (Acta Cryst. A, 2026, doi:10.1107/S2053273326005991), studies
  exactly these nets; it is closed access and we have read only its abstract, which does not mention uniqueness. We computed the
  symmetry of G ourselves, as above, and have not run it through Systre.
- **Mirror images.** If mirror-image embeddings count as different topologies (strict, orientation-preserving
  ambient isotopy), then any chiral tessellate embedding and its mirror image already give two. We avoid relying on
  this: our invariant ignores orientation.
- **Smaller examples.** K8 is the smallest complete graph with two neighborly 4-polytopes: C(6,4) and C(7,4) are the
  only neighborly ones with 6 and 7 vertices. Smaller counterexamples that use non-simplicial tiles or 2-coordinated
  vertices may exist; we did not look.
- **The maximum-girth remark.** The paper observes that the tessellate embedding was always the maximum-girth one. We
  did not compute girths.

## Reproduce

```
cd tessellate-embeddings
python neighborly.py 400 > types.json   # seeded search; regenerates the committed file exactly
python linking.py types.json            # K8: embeddings, tilings, exact linking numbers, comparisons (~5 s)
pip install sympy==1.14.0
python periodic.py types.json           # periodic graph: placement, symmetry, tilings, comparisons (~1 min)
```

Each script exits nonzero if a check fails. CI runs all three on every push and checks that the committed
`types.json`, `net.cgd` and `embeddings.json` are regenerated exactly
(`.github/workflows/tessellate-embeddings.yml`).

## Files

- `neighborly.py`: finds integer realizations of the neighborly 4-polytopes with 8 vertices.
- `types.json`: the three types found (vertices and facets).
- `linking.py`: Schlegel diagrams, embedding and tiling checks, exact linking numbers, invariants.
- `periodic.py`: the periodic graph and its three embeddings.
- `net.cgd`: the quotient graph of G for Systre.
- `embeddings.json`: exact coordinates of the decorated cell in each of the three embeddings, and the barycentric
  placement.
- `review/`: an independent referee report (Gemini), with the brief it was given and the files it read. It found
  the method sound and required two fixes, both now made:
  - make the script checks match the write-up (all projections generic, over-crossings equal to under-crossings);
  - remove the mirror symmetry of the first periodic graph.
  Its smaller suggestions are also in: the homology argument for |lk|, a real tiling check, the degree-sequence
  label, the strict-interior remark, and fuller scope notes.
