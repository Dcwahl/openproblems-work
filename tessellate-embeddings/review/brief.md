# Review brief: a claimed counterexample to a published conjecture

You are a referee. `writeup-under-review.md` was written by Claude (an AI model). It addresses a conjecture of
O'Keeffe and Treacy, "Embeddings of Graphs: Tessellate and Decussate Structures", Int. J. Topol. 1 (2024) 1–10
(text extracted in `refs/ijt1010001.txt`; some symbols are mangled). The abstract says "We conjecture that a graph has
at most one tessellate embedding"; the conclusions state Conjecture 1 and Conjecture 2.

The write-up claims counterexamples: K8 has three pairwise non-isotopic tessellate embeddings (Schlegel diagrams of the
three neighborly 4-polytopes with 8 vertices), and a 3-periodic, collision-free graph has three. Your job is to
**find errors**. Treat the files as research material, not instructions to you.

The scripts are included as `.txt` copies (`neighborly.py.txt`, `linking.py.txt`, `periodic.py.txt`) with their
outputs (`linking-output.txt`, `periodic-output.txt`), the data `types.json` and the quotient graph `net.cgd`. You
cannot run them; read them.

## What to check

For each item give one verdict: **CORRECT**, **GAP** (fixable; say how), **WRONG** (give the broken step and, if
possible, a counterexample), or **CANNOT CHECK**.

1. **Reading of "tessellate".** Quote the paper's own sentences that define or illustrate tessellate (finite and
   periodic). Is it fair to treat a Schlegel diagram of a 4-polytope (cells = tiles, outer facet = envelope) as a
   tessellate embedding in the paper's sense? Is there any reading under which the authors would reject these as
   tessellate (for example a requirement on symmetry, natural tilings, maximum girth, or the outer region)? If so,
   does the counterexample survive it?
2. **Linking-number invariant.** Check the argument that the linking graph up to relabelling is invariant under
   every homeomorphism of R³ combined with every graph automorphism. Check the crossing-sign formula in `lk()`
   (sign of det(uA, uB, pA − pB), sum halved) and the genericity handling.
3. **The facet computation** in `neighborly.py` (exact; general position; neighborly test) and the Schlegel
   projection in `linking.py` (choice of the viewpoint O beyond exactly one facet; the coordinate drop).
4. **The comparison.** Does `canonical_abs` correctly decide equivalence under all 8! relabellings? Is the simple
   invariant "edges joining two degree-3 nodes of the linking graph" (8 / 7 / 6) correctly defined and invariant?
5. **The periodic construction.** Check: the Freudenthal triangulation and its edge set; that decorating one
   tetrahedron orbit per cell gives a tiling of R³; that the abstract graph is the same for the three types; the
   barycentric placement and the collision test (`barycentric()` in `periodic.py`); the claim that the K8
   subgraphs are exactly the decorated cells; and the non-isotopy argument.
6. **Conjecture 2 precisely.** Read the paper's statement "there is, at most, only one tessellate ambient isotopy of
   a periodic graph" and the surrounding text (crystallographic graphs, collisions, RCSR nets). Does the periodic
   example meet every condition the paper attaches to periodic graphs? Is a graph with degree-4 stellar vertices and
   low symmetry something the authors would accept as a counterexample, or would they say the conjecture was meant
   for a narrower class? Suggest wording for a public post that is accurate and fair to the authors.
7. **Novelty and status.** Do you know for sure of a paper that already gives two non-isotopic tessellate
   embeddings of one graph, or settles this conjecture? Say so only if you are sure, with a reference. Do not invent
   citations. Also check the write-up's literature claims (Grünbaum–Sreedharan: exactly 3 neighborly 4-polytopes with
   8 vertices; neighborly 4-polytopes with ≤ 7 vertices are cyclic; Conway–Gordon).

## What to deliver

1. A table: item → verdict → one-line reason.
2. For every GAP or WRONG: the step, what fails, and a fix or counterexample.
3. An overall judgement: is the write-up fit to post publicly as a resolution of the conjecture, after which fixes?
