# Referee Report: Review of `writeup-under-review.md`

Target work: `writeup-under-review.md` and accompanying code/data (`neighborly.py.txt`, `linking.py.txt`, `periodic.py.txt`, `linking-output.txt`, `periodic-output.txt`, `types.json`, `net.cgd`), addressing M. O'Keeffe and M. M. J. Treacy, *"Embeddings of Graphs: Tessellate and Decussate Structures"*, *Int. J. Topol.* **1** (2024) 1–10 (`refs/ijt1010001.txt`).

---

## 1. Summary Verdict Table

| Item | Topic | Verdict | One-line reason |
|---|---|---|---|
| 1 | Reading of "tessellate" | **CORRECT** | Faithful to the paper's stated definitions and explicit $K_5$/$K_{3,3}$ Schlegel-diagram/envelope examples (caveat: a stricter *proper-tiling* reading for periodic graphs hits the gap in Item 6). |
| 2 | Linking-number invariant | **GAP** | Crossing-sign formula and invariance are sound, but `lk()` omits the claimed over/under-crossing check, `lk_robust()` allows degenerate projections to pass silently, and the prose skips triangle orientation / general-homeomorphism justification. |
| 3 | Facet computation & Schlegel projection | **CORRECT** | Exact integer hyperplane/general-position/neighborly tests in `neighborly.py` and exact rational viewpoint/projection/coordinate-drop in `linking.py` are valid (note: `check_tiling()` checks necessary conditions only, relying on Ziegler §5.2 for non-overlap). |
| 4 | The comparison | **CORRECT** | `canonical_abs` correctly tests all $8!$ relabellings and mirrors, and `e33` (8 / 7 / 6, verified by hand for Types 1 and 3) is well-defined and invariant (minor slip: degree-sequence column omits the 40 isolated degree-0 triangles). |
| 5 | The periodic construction | **CORRECT** | Freudenthal triangulation, $\mathbb{R}^3$ tiling, identical abstract graph, exact `barycentric()` equations and collision test, $K_8$ subgraph characterization, and non-isotopy proof all hold (minor prose gap: state why $\partial T_0$ stays unsubdivided). |
| 6 | Conjecture 2 precisely | **GAP** | Meets every literal condition (simple, 3-periodic, min degree 4, collision-free crystallographic), **but** $G$ has an overlooked mirror symmetry (space group $Cm$, not $P1$) and neither $E_1$ nor $E_3$ can even be isotoped to a full-symmetry embedding or proper tiling; fixable by breaking the mirror symmetry to force $P1$. |
| 7 | Novelty and status | **CORRECT** | All classical literature claims (Grünbaum–Sreedharan 1967, Grünbaum §7.2, cyclic uniqueness for $\le 7$ vertices, Conway–Gordon 1983, Ziegler §5.2) are accurate, and no published resolution of the conjecture is known. |

---

## 2. Detailed Analysis of Every GAP / WRONG

### Item 2 (GAP): Unimplemented and weakened assertions in `linking.py`, plus minor invariance prose gaps

#### 2A. False claim that `linking.py` checks over-crossings = under-crossings
- **Step:** `writeup-under-review.md` line 71 (*"it also checks that over-crossings and under-crossings give the same number"*) and `linking.py.txt` docstring line 9 (*"checking that the over-crossings and under-crossings give the same number"*).
- **What fails:** `lk()` (`linking.py.txt` lines 123–153) accumulates a single integer `total` over all crossings indiscriminately, asserts `total % 2 == 0`, and returns `total // 2`. It never separates over-crossings (`pa[2] > pb[2]`) from under-crossings (`pa[2] < pb[2]`) and never verifies that the two half-sums agree.
- **Fix:** Track the two sums separately inside `lk()`:
  ```python
  over = under = 0
  ...
  sign = 1 if e > 0 else -1
  if pa[2] > pb[2]:
      over += sign
  else:
      under += sign
  ...
  assert over == under
  return over
  ```
  (Alternatively, remove the false claim from both the write-up and docstring, though implementing the 4-line check is strictly stronger.)

#### 2B. `lk_robust()` does not enforce that all four projections are generic
- **Step:** `writeup-under-review.md` line 70 (*"The script uses four projection directions and checks that they agree"*) and `lk_robust()` (`linking.py.txt` lines 159–162).
- **What fails:**
  ```python
  vals = {lk(X, c1, c2, s) for s in SHEARS} - {None}
  assert len(vals) == 1, f"projection-dependent linking number {vals}"
  ```
  Because `None` is stripped before taking `len(vals)`, if three of the four directions returned `None` (non-generic) and only one succeeded, `len(vals) == 1` would still pass. The code does not verify that four (or even two) directions actually agreed.
- **Fix:** Replace with:
  ```python
  raw = [lk(X, c1, c2, s) for s in SHEARS]
  assert None not in raw and len(set(raw)) == 1, f"bad projections {raw}"
  return raw[0]
  ```
  (Or, if occasional non-generic shears are expected in general, assert `len([v for v in raw if v is not None]) >= 2` and adjust the write-up's wording accordingly.)

#### 2C. Minor topological-invariance prose gaps
- **Step:** `writeup-under-review.md` lines 63–67 (*"An ambient isotopy keeps every lk. A reflection changes every sign, and an automorphism of K8 permutes the triangles. So the following object, considered up to relabelling the 8 vertices, is unchanged by any homeomorphism of R³ together with any graph automorphism."*).
- **What fails:** Two minor omissions:
  1. The signed linking number $\operatorname{lk}(T, U)$ requires choosing orientations on $T$ and $U$; an automorphism of $K_8$ can reverse a triangle's induced orientation and flip the sign of $\operatorname{lk}(T, U)$ even under an ambient isotopy. It is $|\operatorname{lk}(T, U)|$ (and hence $\operatorname{lk} \neq 0$) that is independent of triangle orientations.
  2. The sentence leaps from "ambient isotopy" and "reflection" to "any homeomorphism of $\mathbb{R}^3$" without justifying why every homeomorphism of $\mathbb{R}^3$ preserves $|\operatorname{lk}|$ (either directly from the homological definition $[T] = \pm \operatorname{lk}(T, U)[\text{meridian}]$ in $H_1(\mathbb{R}^3 \setminus U; \mathbb{Z})$, or by citing Fisher's theorem that every homeomorphism of $\mathbb{R}^3$ is isotopic to the identity or a reflection).
- **Fix:** State in one sentence that $|\operatorname{lk}(T, U)|$ is independent of triangle orientations and is preserved by every homeomorphism $h: \mathbb{R}^3 \to \mathbb{R}^3$ (since $h_*: H_1(\mathbb{R}^3 \setminus U; \mathbb{Z}) \to H_1(\mathbb{R}^3 \setminus h(U); \mathbb{Z})$ sends a meridian generator to $\pm$ a meridian generator).

---

### Item 6 (GAP): Overlooked $Cm$ symmetry of the periodic graph $G$, obstructing $E_1$ and $E_3$ from being full-symmetry embeddings / proper tilings

- **Step:** `periodic.py.txt` lines 58–72 and 142–150; `writeup-under-review.md` lines 106–113 and 148–150 (*"The periodic example has low symmetry... We have not computed the symmetry group of G with Systre."*).
- **What fails:** The write-up treats $G$ as low-symmetry without determining $\operatorname{Aut}(G)$ and does not check whether $E_1, E_2, E_3$ realize the full crystallographic symmetry of $G$ (i.e., are **proper tilings** in the paper's sense: *"Tilings with the full symmetry of the graph they carry are termed proper tilings [9]"*, Sec. 1.2 & Sec. 3). In fact:
  1. **Exact symmetry group of $G$ is $Cm$ (ITA No. 8, point group $m$ of order 2), not $P1$.**
     The two stellar-subdivided cells chosen by `periodic.py` are `s0` on $(c_1, c_2, n_5, n_6)$ and `s1` on $(c_2, c_3, n_4, n_5)$. Consider the unimodular involution $g: \mathbb{Z}^3 \to \mathbb{Z}^3$ defined by
     $$g(x, y, z) = (x,\; x - z,\; x - y), \qquad M = \begin{pmatrix} 1 & 0 & 0 \\ 1 & 0 & -1 \\ 1 & -1 & 0 \end{pmatrix}.$$
     We have $M^2 = I$ and $\det(M) = -1$. Its $+1$-eigenspace is the mirror plane $y + z = x$ (integer basis $(1,1,0), (0,1,-1)$), its $-1$-eigenspace is spanned by $(0,1,1)$, and $(0,0,1) = \frac{1}{2}((0,1,1) - (0,1,-1))$ gives a $C$-centered monoclinic lattice (space group $Cm$).
     - $g$ maps the Freudenthal edge set $\pm\text{FREUDENTHAL}$ to itself: $(1,0,0) \leftrightarrow (1,1,1)$, $(0,1,0) \leftrightarrow -(0,0,1)$, $(1,1,0) \mapsto (1,1,0)$, $(1,0,1) \mapsto (1,0,1)$, $(0,1,1) \mapsto -(0,1,1)$.
     - $g$ fixes $c_0 = (0,0,0)$ and $c_2 = (1,1,0)$, and swaps $c_1 = (1,0,0) \leftrightarrow c_3 = (1,1,1)$, preserving $T_0$.
     - Extending $g$ to the quotient vertices by fixing $L, n_5, n_7$ and swapping $n_4 \leftrightarrow n_6$, $s_0 \leftrightarrow s_1$ maps all 37 edges of `net.cgd` bijectively onto `net.cgd` (and maps the computed barycentric positions identically onto each other: e.g., $g(n_4) = (7/9, 7/9 - 37/140, 7/9 - 683/1260) = (7/9, 647/1260, 33/140) = n_6$, $g(n_5) = n_5$, $g(n_7) = n_7$, $g(s_0) = s_1$).
     - No other non-translational automorphism exists: any $\phi \in \operatorname{Aut}(G)$ preserves degrees ($L$ unique at 34, $n_5$ at 9, $n_7$ at 7, $\{n_4, n_6\}$ at 8, $\{s_0, s_1\}$ at 4) and maps the $K_8$ of $T_0$ to some $T_0 + v$; modulo translation by $-v$, $\phi$ preserves $\{s_0, s_1\}$ and hence either fixes $(c_0, c_1, c_2, c_3)$ pointwise or fixes $c_0, c_2$ and swaps $c_1 \leftrightarrow c_3$. Because $G$ is collision-free, $\phi$ acts as an affine map on the barycentric placement (Delgado-Friedrichs & O'Keeffe 2003 [6]), uniquely determined by its action on the 4 affinely independent corners of $T_0$. Thus $\operatorname{Aut}(G) = \mathbb{Z}^3 \rtimes \langle g \rangle \cong Cm$.
  2. **Neither $E_1$ nor $E_3$ can be ambient-isotoped to a full-symmetry ($Cm$) embedding (or carry a proper tiling) of $G$.**
     Suppose $E_k'$ were a full-symmetry ($Cm$) embedding of $G$ related to $E_k$ by a homeomorphism $h$ of $\mathbb{R}^3$ and $\psi \in \operatorname{Aut}(G)$ ($h \circ E_k = E_k' \circ \psi$), with isometry $r$ realizing $g$ on $E_k'$ ($r \circ E_k' = E_k' \circ g$). Then $H = h^{-1} \circ r \circ h$ is a homeomorphism of $\mathbb{R}^3$ satisfying $H \circ E_k = E_k \circ (\psi^{-1} g \psi)$. Because $\operatorname{Aut}(G)/\mathbb{Z}^3 = \{1, g\}$, $\psi^{-1} g \psi = \tau_v \circ g$ for some $v \in \mathbb{Z}^3$, which maps the $K_8$ in $T_0$ to the translate in $T_0 + v$ with vertex permutation $\sigma = (1\;3)(4\;6)$ (order 2, fixing the 4 labels $0, 2, 5, 7$). Since $E_k$ is $\mathbb{Z}^3$-periodic, $\sigma$ must preserve the linking graph (and in particular the set of 16 linked = non-2-face triangles) of $E_k$'s decorated $K_8$.
     - **In $E_1$** (`m0` is the identity on Type 1 in `types.json`): $\{1, 4, 6\}$ is not contained in any facet of Type 1, hence is one of the 16 linked triangles, whereas $\sigma(\{1, 4, 6\}) = \{3, 4, 6\}$ is a 2-face (contained in facet `[3, 4, 6, 7]`), hence unlinked. Contradiction.
     - **In $E_3$** (Type 3 in `types.json`, under *any* labelling `m2`): in Type 3, the 6 edges lying in 0 non-2-face (= linked) triangles—equivalently, in 6 facets—form two disjoint paths $0\text{--}1\text{--}2\text{--}3$ and $4\text{--}5\text{--}6\text{--}7$. Any involution $\tau \in S_8$ with 4 fixed points preserving the 16 linked triangles must preserve $\{0\text{--}1\text{--}2\text{--}3,\; 4\text{--}5\text{--}6\text{--}7\}$, so it must fix one path pointwise and reverse the other: either $\tau = (4\;7)(5\;6)$ or $\tau = (0\;3)(1\;2)$. Both fail on the non-2-face triangle $\{0, 5, 7\}$: $(4\;7)(5\;6)(\{0, 5, 7\}) = \{0, 4, 6\}$ (a 2-face inside facet `[0, 4, 5, 6]`), and $(0\;3)(1\;2)(\{0, 5, 7\}) = \{3, 5, 7\}$ (a 2-face inside facet `[3, 4, 5, 7]`). Contradiction.
     - Hence **at most one** of $\{E_1, E_2, E_3\}$ can be realized with full symmetry $Cm$ (or admit a proper tiling). If a reader interprets Conjecture 2 in the full-symmetry / proper-tiling sense used throughout Sections 3.1–3.5 of the paper, the current periodic example collapses.
- **Fix:** Break the $D_4$ stabilizer of $T_0$ in the Freudenthal symmetry group when choosing `stellar` in `periodic.py`. The stabilizer of $T_0$ in the Freudenthal lattice symmetries has order 8 (the dihedral group $D_4$ on the 4-cycle $c_0 \text{--} c_1 \text{--} c_2 \text{--} c_3$, whose 4 cycle edges $\{c_0,c_1\}, \{c_1,c_2\}, \{c_2,c_3\}, \{c_3,c_0\}$ have 6 common Freudenthal neighbors each while its 2 diagonals $\{c_0,c_2\}, \{c_1,c_3\}$ have 4). Add a check in `candidates()` requiring that no non-identity $\rho \in D_4$ preserves the multiset of corner-intersections $\{c \cap \{0,1,2,3\} : c \in \text{stellar}\}$ (or extends to a permutation of `stellar`). This can be achieved either with **2 stellar cells** (by also varying `m0`'s outer-corner labelling so the two 2-corner cells use one diagonal and one adjacent cycle edge, e.g. $\{c_0, c_2\}$ and $\{c_1, c_2\}$, whose $D_4$-stabilizer is trivial—keeping 7 vertices per cell) or with **3 stellar cells** (adding any third common cell that breaks $g$, e.g. a 3-corner cell on $\{c_0, c_1, c_2\}$). Verify the resulting `net.cgd` in Systre to confirm space group $P1$. Once $\operatorname{Aut}(G) = P1$, **all three** embeddings $E_1, E_2, E_3$ are automatically full-symmetry embeddings carrying **proper tilings** of $G$.

---

## 3. Item-by-Item Detailed Review

### Item 1: Reading of "tessellate" — **CORRECT**

**Paper's own definitions and illustrations (`refs/ijt1010001.txt`):**
- *Abstract (lines 28–31):* *"Graphs that admit a tiling in 3-dimensional Euclidean space are termed tessellate, those that do not decussate. We give examples of decussate and tessellate graphs that are finite and 3-periodic. We conjecture that a graph has at most one tessellate embedding."*
- *Section 1.2 (lines 70–75, 132–138):* *"We are concerned with tilings that fill space with generalized polyhedral cages, which may have 2-coordinated vertices but never 1-coordinated (leaves) or 0-coordinated vertices (isolated vertices)... Tiles with 2-coordinated vertices are called cages... Tilings with the full symmetry of the graph they carry are termed proper tilings [9]... Structures whose graph admits a tiling are called tessellate, and those that do not are termed decussate..."*
- *Section 2, planar polyhedra (lines 176–179):* *"A 2-dimensional embedding of the graph of a polyhedron is known as a Schlegel diagram. Note that the perimeter of the Schlegel diagram is a face of the polyhedron. Figure 2 shows two simple examples of Schlegel diagrams. These are clearly tessellate embeddings."*
- *Section 2, $K_5$ (lines 241–244):* *"For $K_5$, there is a tessellate embedding of four tetrahedra inside an envelope of a fifth tetrahedron. This is the Schlegel diagram of the 4-dimensional simplex and seems clearly to be the canonical embedding in 3-D; the symmetry is $\bar{4}3m$."*
- *Section 2, $K_{3,3}$ and $K_{n,n}$ (lines 300–308):* *"This is now tessellate, the tiling consisting of two extended 3-theta cages inside an envelope that is also an extended 3-theta cage... The tessellate embedding [of $K_{n,n}$] has $n$ extended $n$-theta cages as tiles."*
- *Section 3, periodic graphs (lines 354–362):* *"We note first that 3-periodic graphs may be tessellate, decussate, or both and that the tiles of a tiling may be polyhedra or cages, or both. We deal with simple periodic structures for which the intrinsic symmetry is a crystallographic space group: the so-called crystallographic graphs [1]. For such a structure, a maximum-symmetry tiling is a proper tiling [9]. There may be more than one proper tiling, but they all carry the same embedding of the net. There also may be possibilities for lower symmetry tilings of a net. In Figure 5, we show examples of lower-symmetry embeddings of pcu. These carry the same embedding of the pcu graph. This leads to the following claim: if a graph admits tilings, each tiling carries an ambient isotopic embedding of that graph."*
- *Section 3.3, `mok` (lines 484–487):* *"The 6-rings of the hcb layers are linked, but a tiling can be constructed from the other three unlinked strong rings... Thus, perhaps surprisingly, the interlinking of the hcb-type layers does not proscribe a tessellate structure."*
- *Section 4 (lines 657–669):* Conjecture 1, Conjecture 2, and: *"Further, our observations indicate that the tessellate embedding is always the maximum-girth embedding... It would be useful to identify an intrinsic property that makes a graph tessellate, apart from maximum volume and maximum girth, which do not definitively define the tessellate embedding."*

**Assessment of the write-up's reading:**
- Treating the Schlegel diagram of a simplicial 4-polytope (19 inner tetrahedra decomposing an outer tetrahedron envelope) as a tessellate embedding of its 1-skeleton $K_8$ is **completely fair and directly parallels the paper's own $K_5$ paradigm** (4 tetrahedra inside a 5th envelope tetrahedron). Every tile is a convex tetrahedron (no leaves, no isolated vertices, not even 2-coordinated vertices).
- **Possible stricter readings and whether the counterexamples survive:**
  1. *Presence of linked cycles:* Explicitly **not** disqualifying—the paper's `mok` example proves linked cycles do not forbid tessellate embeddings.
  2. *Outer region / choice of outer facet:* In $K_5$ and $K_{3,3}$, the paper explicitly counts the exterior "envelope" as one more tile. Moreover, in $S^3 = \mathbb{R}^3 \cup \{\infty\}$, since $S^3 \setminus K_8$ is path-connected, moving the point at infinity from the interior of one facet to another induces an ambient isotopy in $\mathbb{R}^3$, so the isotopy class is independent of the chosen outer facet.
  3. *Maximum girth / minimum density:* Explicitly **not** part of the definition; Section 4 states that maximum volume and maximum girth *"do not definitively define the tessellate embedding."* (If one redefined "canonical" to mean "maximum-girth tessellate", uniqueness would become tautological up to ties, which is a different claim.)
  4. *Symmetry / proper tilings:* For finite graphs, full graph symmetry is impossible for $K_n$ ($n > 4$, as the paper notes on line 239) and is not satisfied by the paper's tessellate embeddings of $K_5$, $K_{3,3}$, or $K_{4,4}$. For periodic graphs, Section 3 explicitly includes lower-symmetry tilings right before stating Conjecture 1. However, if Conjecture 2 is narrowed to **proper (full-symmetry) tilings**, the write-up's current periodic graph $G$ **fails** (Item 6), whereas the fixed $P1$ variant **survives**.
  5. *Natural tilings (Blatov et al. 2007 [9]):* The word "natural" never appears in the paper's body (only in ref. [9]'s title). Even under natural-tiling criteria (proper tiling, strong-ring faces, minimal tiles), every face here is a 3-ring (automatically a strong ring) and every tile is a minimal tetrahedron; once $\operatorname{Aut}(G) = P1$ (Item 6 fix), all three periodic tilings are proper tilings built of tetrahedra on strong 3-ring faces (with the 16 linked 3-rings left unfilled, analogous to the linked 6-rings of `mok`).

---

### Item 2: Linking-number invariant — **GAP**

- **Invariance argument:** Mathematically sound (with the minor prose clarifications in §2C above). Any homeomorphism $h: \mathbb{R}^3 \to \mathbb{R}^3$ preserves $|\operatorname{lk}(T, U)|$ homologically, and any $\phi \in \operatorname{Aut}(K_8) = S_8$ induces a bijection on the 56 triangles preserving disjointness, so the $|\operatorname{lk}|$ pattern up to $S_8$ relabelling (and hence the linking graph up to isomorphism) is invariant under all homeomorphisms of $\mathbb{R}^3$ composed with all graph automorphisms.
- **Crossing-sign formula in `lk()` (`linking.py.txt` lines 123–153):** Mathematically **exact**.
  - `p2(v) = (v[0] - al*v[2], v[1] - be*v[2])` is parallel projection along $d = (\alpha, \beta, 1)$ onto $z = 0$.
  - Checking `s = o[2] / (o[2] - o[3])` and `t = o[0] / (o[0] - o[1])`: since $\operatorname{orient}(b_0, b_1, a_0 + s(a_1 - a_0)) = (1 - s)o[2] + s\,o[3] = 0$, $s$ and $t$ give the exact crossing parameters ($0 < s, t < 1$) with $p_2(p_A) = p_2(p_B)$, hence $p_A - p_B = (z_A - z_B)\, d$.
  - Writing $u_A = (a_1 - a_0, 0) + u_{Az} d$ and $u_B = (b_1 - b_0, 0) + u_{Bz} d$, the $d$-components cancel in the determinant:
    $$\det(u_A, u_B, p_A - p_B) = (z_A - z_B) \cdot \big((a_1 - a_0) \times_{\text{2D}} (b_1 - b_0)\big).$$
  - This expression is symmetric under $(A \leftrightarrow B)$ (swapping two columns and negating the third multiplies by $(-1)^2 = +1$) and gives the exact signed crossing contribution for both over-crossings ($z_A > z_B$, preimage of $+d/\|d\|$ under the Gauss map) and under-crossings ($z_A < z_B$, preimage of $-d/\|d\|$). Summing over all crossings gives $2\operatorname{lk}(c_1, c_2)$ (checked on a Hopf link: gives $\operatorname{lk} = -1$ matching the right-hand rule), so halving yields the exact linking number.
- **Genericity handling:**
  - Checking `0 in o` rejects every projection where a vertex of one polygon projects onto the line of an edge of the other (catching vertex-on-vertex, vertex-on-edge, collinear edges, and edges parallel to $d$). Parallel non-collinear projected edges have `o[0]` and `o[1]` of the same nonzero sign and do not intersect. Triple points involving two edges of the same polygon and one of the other do not corrupt the sum of pairwise crossings (a tiny perturbation separates them without changing any pair's 2D orientation or height order). `assert e != 0` catches any actual 3D edge intersection.
  - However, **`lk()` fails to perform the claimed over/under-crossing check** (§2A), and **`lk_robust()` fails to require that all four (or even two) shears be non-`None`** (§2B).

---

### Item 3: Facet computation (`neighborly.py`) and Schlegel projection (`linking.py`) — **CORRECT**

- **`neighborly.py` (`neighborly.py.txt`):**
  - `normal(p0, p1, p2, p3)` computes exact integer cofactors $(-1)^k \det_3(M_k)$ of the $3 \times 4$ edge-vector matrix `u`, which equals the orthogonal vector to the hyperplane through `p0..p3` and vanishes iff the 4 points are affinely dependent.
  - `facets(pts)` rejects any 4-tuple with zero normal or any 5th point on its hyperplane (`0 in sides`), certifying exact affine general position in $\mathbb{R}^4$ (so $\operatorname{conv}(\text{pts})$ is a simplicial 4-polytope). A 4-tuple is recorded iff all other points lie strictly on one side, which is necessary and sufficient for a facet.
  - Line 80 checks `len({i for f in fs for i in f}) == N`, ensuring no point is interior and all 8 are vertices.
  - `neighborly(fs)` counts pairs of vertices occurring together in some facet. Because general position forces every facet to be a 3-simplex, every pair of vertices in a facet is genuinely a 1-face (edge) of the polytope, so 28 covered pairs is exact for 2-neighborliness.
  - `canonical(fs)` takes the lexicographic minimum of sorted facet lists over all $8!$ vertex permutations, exact for combinatorial equivalence of simplicial 4-polytopes.
- **Schlegel projection (`linking.py.txt` lines 49–76):**
  - `outward(pts, f)` orients `n` so every vertex not in `f` satisfies $n \cdot x < b$ (relying on `neighborly.py`'s general-position facet guarantee).
  - `schlegel()` puts `c` at the centroid (relative interior) of `outer`, where $n_F \cdot c = b_F$ and $n_f \cdot c < b_f$ strictly for every $f \neq \text{outer}$. Along $O = c + \varepsilon n_F$ ($\varepsilon = 2^{-m}$), $n_F \cdot O = b_F + \varepsilon \|n_F\|^2 > b_F$ always, and by continuity $n_f \cdot O < b_f$ holds for all $f \neq \text{outer}$ for sufficiently small $\varepsilon$, so the `while True` loop is guaranteed to terminate with a valid Schlegel viewpoint (Ziegler §5.2).
  - For every vertex $x \in \text{pts}$, $n_F \cdot x \le b_F < n_F \cdot O$, so the denominator $n_F \cdot (x - O) < 0$ never vanishes; `outer` vertices get $t = 1$ (fixed) and inner vertices get $0 < t < 1$ (projecting into the strict relative interior of `outer`).
  - Dropping a coordinate `drop` with $n_F[\text{drop}] \neq 0$ restricts to an affine isomorphism $H_F \to \mathbb{R}^3$ (possibly orientation-reversing, irrelevant since only $|\operatorname{lk}|$ is used).
- **Minor caveat on `check_tiling()` and `check_embedding()`:**
  - `check_tiling()` (lines 113–120) only checks `vol(f) != 0` and `sum(abs(vol(f))) == abs(vol(outer))`. Together with edge-disjointness (`check_embedding`), this is a **necessary** sanity check, not a standalone proof of non-overlap (in $\mathbb{R}^3$, tetrahedra can overlap or fold over each other without edges meeting). Because the write-up cites Ziegler §5.2 for the polytopal-complex property, the mathematics is valid; however, line 61 (*"`linking.py` also checks it directly"*) should be toned down to *"sanity-checks"* (or `check_tiling` strengthened to verify signed orientations across shared faces and containment in `outer`).
  - In `check_embedding()`, the shared-vertex branch (`not any(cross(u1, u2)) and dot(u1, u2) > 0`) would miss a zero-length edge (`u1 == 0`), though `vol(f) != 0` already rules out coincident vertices in $K_8$.

---

### Item 4: The comparison — **CORRECT**

- **`canonical_abs(L, n=8)` (`linking.py.txt` lines 174–183):**
  - Collects `(t, u, abs(v))` for all nonzero pairs in `L` (each unordered disjoint pair of triangles appears once in `triangle_pairs`). For every $\pi \in S_8$, maps each triangle to its sorted image, orders the pair `{t', u'}`, attaches `abs(v)`, sorts the list, and returns the lexicographic minimum over all $8!$ permutations. Two embeddings have the same `canonical_abs` iff some vertex bijection $\pi \in S_8$ matches their $|\operatorname{lk}|$ functions identically. Completely correct.
- **Simple invariant `e33` (8 / 7 / 6) (`linking_graph_invariants`, lines 186–195):**
  - Every homeomorphism of $\mathbb{R}^3$ composed with any $\phi \in S_8$ induces a graph isomorphism of the linking graph, preserving vertex degrees and hence the count `e33` of unordered edges joining two degree-3 nodes. Each unordered pair appears once in `L`, so `e33` has no double-counting.
  - **Independent hand verification from `types.json`:**
    - *Type 1 ($C(8,4)$, cyclic order $0\text{--}7$):* The 16 non-2-face triangles are the independent 3-sets of $C_8$, forming two 8-orbits $A_i = \{i, i+2, i+4\}$ and $B_i = \{i, i+2, i+5\}$. Each of the 28 $K_6$ subgraphs is a $C(6,4)$ with a unique linked alternating pair: 8 edges $A_i\text{--}A_{i+1}$, 8 edges $A_i\text{--}B_{i+1}$, 8 edges $B_i\text{--}B_{i+1}$, and 4 edges $B_i\text{--}B_{i+4}$. Thus every $A_i$ has degree 3, every $B_i$ has degree 4 (degree sequence $3^8 4^8$), and `e33` = **8**.
    - *Type 3:* Differs from Type 1 by replacing facets `{0457, 0567, 3456, 3467}` with `{0456, 0467, 3457, 3567}` (replacing non-2-faces $A_3 = \{3,5,7\}, A_4 = \{0,4,6\}$ with $N_1 = \{0,5,7\}, N_2 = \{3,4,6\}$). Its automorphism group is $\mathbb{Z}_4 = \langle r \rangle$ with $r = (0\;4\;3\;7)(1\;5\;2\;6)$, partitioning the 16 linked triangles into four 4-orbits: $O_1 = \{N_1, A_0, N_2, A_7\}$ (degree 3: 2 internal edges, 4 to $O_2$, 4 to $O_3$), $O_4 = \{B_2, B_6, B_7, B_3\}$ (degree 4: 4 internal edges, 4 to $O_2$, 4 to $O_3$), $O_2 = \{A_1, B_5, A_6, B_4\}$, and $O_3 = \{A_2, B_1, A_5, B_0\}$. The remaining $28 - 22 = 6$ edges force one of $O_2, O_3$ to have degree 3 (no internal edges, 4 edges to $O_1$) and the other degree 4 (2 internal edges, 4 edges to the degree-3 orbit). Thus degree sequence is $3^8 4^8$ and `e33` = $2 + 4 = \mathbf{6}$.
    - *Conway–Gordon "exactly one per $K_6$" claim (line 84–85):* Valid by pigeonhole—the 280 disjoint triangle pairs partition into 28 disjoint $K_6$ buckets of 10, `cg = True` forces $\ge 1$ linked pair per $K_6$, and the total is 28 with $|\operatorname{lk}| = 1$.
- **Minor presentation slip:** The write-up defines the linking graph on all **56** triangles (line 66), but the table (lines 75–77) reports degree sequences summing to 16 (`3^8 4^8`, `3^9 4^6 5^1`, `3^8 4^8`), omitting the 40 isolated (degree-0) triangles because `linking_graph_invariants` only populates `adj` for `v != 0`. Clarify the header as "degree sequence of non-isolated nodes" or include `0^40`.

---

### Item 5: The periodic construction — **CORRECT**

- **Freudenthal triangulation and edge set:** The 6 Kuhn tetrahedra in $[0,1]^3$ are $\{1 \ge x_{\pi(1)} \ge x_{\pi(2)} \ge x_{\pi(3)} \ge 0\}$; for $\pi = \text{id}$, $T_0$ has corners `(0,0,0), (1,0,0), (1,1,0), (1,1,1)` and $|\det| = 1$. Opposite cube faces carry parallel diagonals, so $\mathbb{Z}^3$-translates match face-to-face. Two vertices of $\mathbb{Z}^3$ share a Kuhn tetrahedron iff their difference lies in $\pm(\{0,1\}^3 \setminus \{0\}) = \pm\text{FREUDENTHAL}$ (7 vectors, degree 14). Correct.
- **Decorating one tetrahedron orbit per cell tiles $\mathbb{R}^3$:** In a Schlegel diagram, every vertex not on `outer` satisfies $n_f \cdot p < b_f$ strictly for all $f \neq \text{outer}$, so `n4..n7` map into the **strict interior** of $T_0$; the two stellar centroids `s0, s1` likewise lie strictly inside $T_0$. Consequently, the 4 boundary faces of $\partial T_0$ remain completely unsubdivided, so the 25 small tetrahedra inside each $T_0 + v$ meet the 5 undecorated Kuhn tetrahedra per unit cube face-to-face and tile $\mathbb{R}^3$. (Minor prose improvement: state this strict-interior / unsubdivided-$\partial T_0$ fact explicitly in Section 2.)
- **Identical abstract graph across all three types:** All 6 edges of $T_0$ are already in `FREUDENTHAL` (and all 6 corner-difference vectors are distinct, so no two translates of $T_0$ share an edge). Replacing $T_0$ by any neighborly 4-polytope Schlegel diagram adds the exact same 22 edges ($16$ from `n4..n7` to `c0..c3`, $6$ among `n4..n7`), and stellar-subdividing the two cells `[(1,2,5,6), (2,3,4,5)]` (asserted present in all three labellings) adds the exact same 8 edges (`s0, s1` to their 4 corners), yielding the exact same 37 simple quotient edges in `net.cgd` and degrees `L:34, n5:9, n4:8, n6:8, n7:7, s0:4, s1:4`. Correct.
- **Barycentric placement and collision test (`barycentric()` in `periodic.py`):**
  - Pinning $x_L = (0,0,0)$ and solving $\deg(v) x_v - \sum_{(w,d)\in\text{nbrs}[v]} x_w = \sum d$ for the 6 free vertices uses the invertible reduced Laplacian $A$ over $\mathbb{Q}$. Because the sum of all 7 barycentric equations over an undirected quotient graph is identically zero, the 7th equation at $L$ holds automatically.
  - Spot-checking the output fractions by hand confirms exact satisfaction (e.g., $x(n_7) = (3 + 273/351 + 277/351 + 273/351)/7 = 268/351$, $z(n_7) = (1 + 37/140 + 35/140 + 33/140)/7 = 1/4$, $x(s_0) = (2 + 277/351 + 273/351)/4 = 313/351$, $y(s_0) = (1 + 757/1404 + 647/1260)/4 = 25217/49140$).
  - Because $L$ has unique degree 34, the primitive translation lattice is $\mathbb{Z}^3$, so two vertices $(v, t_1) \neq (w, t_2)$ collide iff $v \neq w$ and $x_v - x_w \in \mathbb{Z}^3$. Checking `any((pos[v][k] - pos[w][k]).denominator != 1)` over all pairs $v \neq w$ is exact (and all 7 output positions lie distinctly in $[0,1)^3$).
- **$K_8$ subgraphs are exactly the decorated cells:** Every vertex in a $K_8$ has degree $\ge 7$, excluding the degree-4 stellar vertices `s0, s1`. An inner vertex `n` has only 7 non-stellar neighbors—the other 7 vertices of its cell—so any $K_8$ through `n` is that cell. A $K_8$ on `L`-vertices alone is impossible because the induced graph on `L` is the Freudenthal graph, whose cliques are chains $v^{(1)} < \dots < v^{(m)}$ in coordinatewise order with $v^{(m)} - v^{(1)} \in \{0,1\}^3$, limiting clique size to $m \le 4$. Completely airtight.
- **Non-isotopy argument:** `affine_to_T0` correctly computes an invertible affine map $\mathbb{R}^3 \to \mathbb{R}^3$ sending the outer facet to `CORNERS`, preserving $|\operatorname{lk}|$. Any homeomorphism $h$ of $\mathbb{R}^3$ and $\phi \in \operatorname{Aut}(G)$ with $h \circ E_i = E_j \circ \phi$ must map the $K_8$ of $T_0$ onto the $K_8$ of some $T_0 + v$, forcing isomorphic linking graphs, impossible for $i \neq j$. Completely airtight (modulo the inherited `lk_robust` / `check_tiling` code fixes from Items 2–3).

---

### Item 6: Conjecture 2 precisely — **GAP**

**Does $G$ meet every condition the paper attaches to periodic graphs?**
- **Satisfied:** 3-periodic in $\mathbb{R}^3$, simple, connected, no 0- or 1-coordinated vertices (minimum degree 4), collision-free barycentric placement (crystallographic in Delgado-Friedrichs & O'Keeffe [6]'s and Systre's exact sense), and tiles are convex tetrahedra.
- **Not satisfied (the key gap):** Full crystallographic symmetry / **proper tiling**. As proved in §2 (Item 6) above, $\operatorname{Aut}(G) \cong Cm$, not $P1$, and neither $E_1$ nor $E_3$ can even be isotoped to a $Cm$-symmetric embedding or carry a proper tiling. While Section 3 explicitly allows lower-symmetry tilings in introducing Conjecture 1, every concrete periodic graph examined in Sections 3.1–3.5 (`ana`, `rhr`, `bmn`, `mok`, `fau`) is analyzed at full symmetry and the paper centers on proper tilings [9]. Fixing `periodic.py` to force $\operatorname{Aut}(G) = P1$ makes all three embeddings genuine full-symmetry embeddings with proper tilings, closing this loophole permanently.

**Would the authors accept this, or consider Conjecture 2 meant for a narrower class?**
- The **degree-4 stellar vertices** are completely unobjectionable (4-connected nodes are standard in zeolites and reticular chemistry; the paper even allows 2-coordinated vertices).
- What makes $G$ far removed from the RCSR nets motivating O'Keeffe and Treacy is instead: (a) the **degree-34** lattice vertex $L$, (b) **low symmetry** ($Cm$ currently, transitivity $[5\;23]$; $P1$ after the fix, transitivity $[7\;37]$ with 2 stellar cells or $[8\;41]$ with 3) as opposed to vertex-transitive / low-transitivity RCSR nets (`[1 1]`–`[1 4]`), and (c) the presence of **$K_8$ subgraphs** (intrinsically linked and knotted, far denser than chemical nets).
- Thus, the literal conjectures (Abstract, Conjecture 1, Conjecture 2—and after the $P1$ fix, even the *proper-tiling* version of Conjecture 2 for crystallographic graphs) are **genuinely refuted**. At the same time, the authors could reasonably remark that the question remains wide open for chemically realistic classes (e.g., vertex-transitive / isogonal nets, nets with bounded coordination number, or nets with linkless/RCSR-like structure).

**Suggested wording for a public post (accurate and fair to the authors):**
> We construct counterexamples to the literal statements of Conjecture 1 and Conjecture 2 (and the abstract's claim) in O'Keeffe & Treacy (*Int. J. Topol.* 1, 2024, 1–10):
> 1. **Finite:** The complete graph $K_8$ admits at least three pairwise non-ambient-isotopic tessellate embeddings (even up to mirror image and graph automorphism), given by the Schlegel diagrams of the three combinatorial types of neighborly 4-polytopes with 8 vertices (19 tetrahedra filling an outer envelope tetrahedron, directly paralleling the paper's $K_5$ example).
> 2. **3-periodic:** Decorating one tetrahedron orbit per unit cell of the Freudenthal triangulation with each of the three $K_8$ Schlegel diagrams (plus asymmetric stellar subdivisions of common cells to eliminate barycentric collisions and break non-translational symmetry) gives a simple, collision-free crystallographic 3-periodic graph with space group $P1$ (all vertices of degree $\ge 4$, maximum degree 34) that admits three pairwise non-ambient-isotopic tessellate embeddings, each carrying a proper tiling by tetrahedra.
>
> **Scope and open questions:** Both examples are constructed via $K_8$ subgraphs (hence intrinsically linked, as the paper already shows is possible for tessellate nets via `mok`), and the periodic example has trivial point symmetry ($P1$) and high coordination (degree 34). This disproves the conjectures as stated for general finite and crystallographic 3-periodic graphs, while leaving completely open whether uniqueness of tessellate embeddings holds for the narrower classes motivating reticular chemistry—such as vertex-transitive (isogonal) nets, low-transitivity RCSR nets, or nets of low coordination number.

---

### Item 7: Novelty and status — **CORRECT**

- **Check of the write-up's literature claims:**
  - *Grünbaum & Sreedharan (1967) and Grünbaum, Convex Polytopes §7.2 (exactly 3 combinatorial types of neighborly 4-polytopes with 8 vertices):* **Accurate.** Every 2-neighborly 4-polytope is automatically simplicial (every facet has complete planar 1-skeleton, hence is a 3-simplex). Grünbaum & Sreedharan (*J. Combin. Theory* 2, 1967, 437–465) enumerated all 37 simplicial 4-polytopes with 8 vertices and found exactly 3 neighborly types (the cyclic polytope $C(8,4)$ and two non-cyclic ones, with combinatorial automorphism groups of orders 16, 4, and 2, matching `linking-output.txt`). Chapter 7 (§7.2, "$\lfloor d/2 \rfloor$-neighborly $d$-polytopes") of Grünbaum's *Convex Polytopes* covers this classification.
  - *Neighborly 4-polytopes with $\le 7$ vertices are cyclic:* **Accurate.** Every $\lfloor d/2 \rfloor$-neighborly $d$-polytope with $n \le d + 3$ vertices is combinatorially cyclic (Grünbaum, *Convex Polytopes*, §7.1–7.2); for $d = 4$ this covers $n = 5, 6, 7$, so $C(5,4), C(6,4), C(7,4)$ are unique.
  - *Conway & Gordon (1983):* **Accurate.** Theorem 1 of Conway & Gordon (*J. Graph Theory* 7, 1983, 445–453) proves that in every spatial embedding of $K_6$, the sum of linking numbers over its 10 disjoint triangle pairs is odd.
  - *Ziegler, Lectures on Polytopes §5.2:* **Accurate.** §5.2 proves that a Schlegel diagram constructed from a viewpoint strictly beyond one facet and beneath all others is a polytopal complex subdividing that facet.
- **Prior work / status:** I am not aware of any published paper that settles O'Keeffe & Treacy's (2024) Conjecture 1 or Conjecture 2, or that explicitly constructs two non-ambient-isotopic tessellate embeddings of the same finite or 3-periodic graph. While the three 8-vertex neighborly 4-polytopes are classical and linear embeddings of $K_6$–$K_8$ are studied in spatial graph theory, using their Schlegel diagrams (and periodic Freudenthal decoration) to refute O'Keeffe & Treacy's uniqueness conjectures appears to be new.

---

## 4. Overall Judgement

**The core mathematical proof is sound, clever, and genuinely refutes O'Keeffe & Treacy's Conjecture 1 and Conjecture 2 as literally stated—both for finite graphs ($K_8$) and for collision-free crystallographic 3-periodic graphs.**

**However, the write-up is NOT yet fit to post publicly as-is.** It should be published **only after the following required fixes** (plus recommended polish):

1. **Required — fix `linking.py` / write-up mismatch (Item 2):** Either implement the over-crossing vs. under-crossing equality check inside `lk()` or delete the false claim from both the docstring and write-up; and tighten `lk_robust()` so it asserts that all four projection directions are generic (`None not in raw`) and agree.
2. **Required — break the $Cm$ symmetry of $G$ in `periodic.py` (Item 6):** Choose stellar-subdivided common cells that break the order-8 $D_4$ stabilizer of $T_0$ so $\operatorname{Aut}(G) = P1$ (and confirm in Systre), ensuring that all three periodic embeddings $E_1, E_2, E_3$ are genuine **full-symmetry embeddings carrying proper tilings**—preventing the counterexample from failing under the paper's proper-tiling interpretation.
3. **Recommended polish:**
   - Clarify in one sentence why $|\operatorname{lk}|$ is independent of triangle orientations and invariant under arbitrary homeomorphisms of $\mathbb{R}^3$ via homology (Item 2).
   - Tone down "`linking.py` also checks it directly" (Item 3) to reflect that `check_tiling()` is a necessary sanity check supplementing Ziegler §5.2 (or add explicit interior/face-orientation checks).
   - Fix the linking-graph degree-sequence table to include `0^40` or label it "non-isolated nodes" (Item 4).
   - Add one sentence in Section 2 explaining that inner Schlegel vertices and stellar centroids lie in the *strict* interior of $T_0$, leaving $\partial T_0$ unsubdivided so the tiling matches the 5 undecorated Kuhn tetrahedra face-to-face (Item 5).
   - Note the degree-34 lattice vertex and $K_8$ subgraphs in "What this does not settle" (Item 6) so the framing is maximally fair to O'Keeffe and Treacy.
