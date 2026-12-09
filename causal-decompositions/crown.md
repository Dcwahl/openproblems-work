# Part II. The crown case

**Abstract.** Part I proves van der Lugt's Conjecture 4.13 for at most three inputs and three outputs except in the
*crown* case: three inputs and three outputs, where each output b_j can be influenced by every input except a_j. To each unitary representation σ of a
three-generator group Γ we attach a unitary U_σ with the crown's no-influence constraints; Conjecture 4.13 implies that
every U_σ has approximate crown decompositions, so one σ without them would refute it. For "ring" circuits, U_σ has an
exact decomposition iff σ is a subrepresentation of a "staircase" representation. The σ solvable in this way exactly,
and those solvable approximately, each form a tensor category: the continuous representations of a fixed quotient of
the Bohr compactification of Γ. We
prove that every qubit instance in which two of the generators commute or anticommute has exact ring data, built from a
4-qubit stabilizer code (Theorem 7). This leaves "three-cut" qubit instances, for which the optimiser does not reach
zero; that does not show that they are unsolvable. We also prove that no linear or Clifford staircase (for example
a stabilizer code with Clifford gates) can produce a three-cut instance on a 2-dimensional piece (Proposition 8).

## Introduction

**The problem.** Corollary B of Part I leaves one case of Conjecture 4.13 with |A|, |B| ≤ 3 open: the crown on three
inputs and three outputs, G_M = {(a_i, b_j) : i ≠ j}. By Cor. 4.23 this case would follow if the crown's G♯ implied approximate causal decompositions.
This G♯ is Lorenz–Barrett's Fig. 34, one of their six open 4 × 4 relations: e may influence every output, every input
(including e) may influence f, and each b_j may be influenced only by e and the two inputs a_i with i ≠ j.

**Results.** We study one family of unitaries with this causal structure.

* *The family* (§1). For each unitary representation σ of a group Γ with generators x, y, z and two relations, U_σ
  copies three input bits to the outputs and applies to an environment a word in x, y, z selected by the bits; its
  causal structure lies in the crown's G♯ (Prop. 1). Conjecture 4.13 implies that every U_σ is a diamond-norm limit of
  circuits with connectivity in the crown's G♯, so **one σ without such approximations would refute Conjecture 4.13.**
* *Ring circuits* (§§2–3). For the ring circuits of §2, U_σ is implemented exactly iff three *staircase conditions*
  hold, and to within 10ε in diamond norm if they hold to within ε in operator norm (Prop. 2); exact solvability means that σ is a
  subrepresentation of a *staircase representation* ρ_g of Γ.
* *Structure* (§4). The classes R_ex and R_ap of instances with exact, respectively approximate, ring data contain every
  1-dimensional representation and are closed under direct sums, tensor products, subrepresentations and complex
  conjugation (Prop. 3). Hence each consists of the representations that factor continuously through a fixed quotient of
  the Bohr compactification of Γ (Cor. 4), and σ ∈ R_ex iff σ factors continuously through the closure of some ρ_g(Γ)
  (Prop. 5). §5 adds an arc lemma (Lemma 6).
* *Two-cut qubit instances* (§6, Theorem 7, proved). If some pair of x, y, z commutes or anticommutes, σ ∈ R_ex
  with qubit sites. The ring data are explicit: in the main case, a 4-qubit stabilizer code, Pauli bond gates, and
  one gate made from x. The relations of Γ turn out to be exactly what the construction needs. This includes
  non-Clifford and non-monomial instances (image 2T), checked in exact arithmetic.
* *Three-cut qubit instances* (§7). Linear staircases have no three-cut 2-dimensional subquotient (Proposition 8,
  proved). Linear staircases include the one-excitation sectors of staircases and the Pauli action of Clifford
  staircases. So the stabilizer-code route of Theorem 7 cannot be pushed to three-cut instances.
* *Numerics* (§7). For three-cut qubit instances the optimiser never reached zero. But it also gets stuck from
  random starts on a control instance for which ring data of cost 9.8e-14 are known, so this does not show
  unsolvability.

**Open.** **We do not settle the crown case**; an arXiv search on 2026-12-02 found no paper that settles Conjecture 4.13
or Lorenz–Barrett's Fig. 34. The question (§8) is whether three-cut qubit instances such as `fg_icosa_11` (image 2I) or
`pt0` (dense image) lie in R_ap. A negative answer would refute Conjecture 4.13 only together with a proof that the ring
form is necessary in approximate form; approximations for every σ would settle this family only, not the crown case in
general.

**Scope.** Written by Claude, an AI model, and refereed by another (Gemini 4 Carbon;
[`review-carbon/NOTE.md`](review-carbon/NOTE.md)); not checked by a person. As in Part I, our circuits use general
gates, not Lorenz–Barrett's routed/extended form. The propositions, corollary and lemma of §§1–5 are proved; the
necessity of the ring form is a sketch (§2), and the facts about particular instances in §§1, 4 and 5 are computed
numerically, as marked. Theorem 7 (§6) is proved, its identities are checked symbolically by `twocut.py`, and it was refereed
separately by Gemini 4 Neon ([`review-neon/theorem7.md`](review-neon/theorem7.md)). Proposition 8 (§7) was proved by
Gemini 4 Neon and checked by Claude and by `linstair.py`. The rest
of §§6–7 is numerical (floating point, not certified; §6 gives the residual bound) except where marked "(proved)". Notation follows Part I, §0, except that here σ is a representation and Γ a group (in Part I they
are a permutation and an isometry). Scripts are in [`scripts/`](scripts/), data in [`data/`](data/).

## 1. The pass-through family

Let Γ be the group with generators x, y, z and relations

  y x y⁻¹ z y = x z x⁻¹ y x = z y z⁻¹ x z  (=: r).

An **instance** is a unitary representation σ of Γ on C^K, i.e. unitaries x, y, z ∈ U(K) satisfying these relations
(we use the same letters for the matrices). Put R_000 = 1, R_100 = x, R_010 = y, R_001 = z, R_011 = zy, R_101 = xz,
R_110 = yx and R_111 = r. Define

  U_σ |a1 a2 a3⟩_A |e⟩_E = |a3⟩_{B1} |a1⟩_{B2} |a2⟩_{B3} ⊗ R_a |e⟩_F.

So each B_j is a copy of one input bit, and E is the "environment" input.

**Proposition 1.** U_σ is unitary, and its causal structure lies in the crown's G♯: a1 ↛ B1, a2 ↛ B2, a3 ↛ B3.

*Proof.* Unitarity is clear. C_{B1} is spanned by the diagonal operators |s⟩⟨s|_{A3} ⊗ 1 and by
Σ_{a1,a2} |a1 a2 1⟩⟨a1 a2 0| ⊗ R_{a1a21}⁻¹R_{a1a20} and its adjoint. So a1 ↛ B1 iff R_{a1a21}⁻¹R_{a1a20} does not
depend on a1:
* for a2 = 0 both are z⁻¹;
* for a2 = 1 they are (zy)⁻¹y = y⁻¹z⁻¹y and R_111⁻¹yx, which agree iff R_111 = yxy⁻¹zy.

In the same way, a2 ↛ B2 iff R_111 = zyz⁻¹xz: compare R_101⁻¹R_001 = z⁻¹x⁻¹z with R_111⁻¹R_011 = R_111⁻¹zy. And
a3 ↛ B3 iff R_111 = xzx⁻¹yx: compare R_110⁻¹R_100 = x⁻¹y⁻¹x with R_111⁻¹R_101 = R_111⁻¹xz. The other comparisons
(those not involving R_111) hold automatically. With R_111 = r, all three hold by the defining relations of Γ. ∎

So, given the other seven R_a, the relations of Γ are exactly the conditions for U_σ to have the crown's causal
structure.

**The ξ's.** Put

  ξ1 := z y⁻¹ z⁻¹ y,  ξ2 := x z⁻¹ x⁻¹ z,  ξ3 := y x⁻¹ y⁻¹ x,

and, for any unitaries x, y, z, r1 := yxy⁻¹zy, r2 := xzx⁻¹yx, r3 := zyz⁻¹xz. Expanding the words gives

  r2⁻¹r3 = x⁻¹ (y⁻¹ ξ2 y ξ2⁻¹) x,  r1⁻¹r2 = y⁻¹ (z⁻¹ ξ3 z ξ3⁻¹) y,  r3⁻¹r1 = z⁻¹ (x⁻¹ ξ1 x ξ1⁻¹) z.

So [y, ξ2] = 1 ⇔ r2 = r3, [z, ξ3] = 1 ⇔ r1 = r2 and [x, ξ1] = 1 ⇔ r3 = r1. In Γ each ξ_i therefore commutes with
its generator, and Γ is also presented by any two of these three commutation relations.

**Why this family matters.** Conjecture 4.13 implies Conjecture 4.26 (Thm. 4.28). Concretely, the proof of Thm. 4.28
applies Lemma 4.27 to G_{U_σ}, a relation between four inputs (a1, a2, a3, e) and four outputs (b1, b2, b3, f). This
gives a spacetime situation M in 3+1-dimensional Minkowski space with G_M = G_{U_σ}, so U_σ ∈ IC_M. Conjecture 4.13
for M then makes U_σ a diamond-norm limit of circuits implementable in M, whose connectivity lies in G_M ⊆ the crown's
G♯. So **one instance σ for which U_σ has no such approximation would refute Conjecture 4.13.** Conversely, approximations for every σ would settle this family only,
not the crown case in general.

Two kinds of instance are easy:
* **Pauli point** x, y, z = iX, iY, iZ: U_σ is Clifford, and Clifford unitaries are covered by Thm. 4.32 of the thesis.
* **Scalar ξ's:** we call σ *k-cut* if exactly k of ξ1, ξ2, ξ3 are not scalars. For qubits, ξ3 is a scalar iff x and y
  commute or anticommute (likewise for the other pairs): each ξ is a commutator, so det ξ = 1, and a scalar ξ is ±1.
  The Pauli point is 0-cut.

`passthru.py` finds random qubit instances. `tangent8.py` checks numerically that at every point we sampled, the qubit
instances have a 6-dimensional tangent space in SU(2)³ (3 dimensions modulo conjugation).

## 2. Ring circuits

Label the six message wires of a crown circuit as a ring of sites 1, …, 6, each C^d. Each input a_i owns the two sites
of a bond α_i, and each output b_j collects the two sites of a bond β_j:

| Bond | Sites | Bond | Sites |
|---|---|---|---|
| α1 (a1) | {6, 1} | β2 (b2) | {1, 2} |
| α3 (a3) | {2, 3} | β1 (b1) | {3, 4} |
| α2 (a2) | {4, 5} | β3 (b3) | {5, 6} |

Each site lies in one α-bond and one β-bond, and b_j's two sites come from the two inputs other than a_j. *Ring data*
consist of:
* an isometry V : C^K → (C^d)^{⊗6};
* six two-site unitaries τ1 on {6,1}, τ2 on {4,5}, τ3 on {2,3}, and φ1 on {3,4}, φ2 on {1,2}, φ3 on {5,6}.

**The circuit.**

| Gate | Action |
|---|---|
| e-gate | prepares V\|e⟩ and sends each site to the a-gate of its α-bond |
| a_i-gate | applies τ_i controlled on a_i, then sends its sites on along their β-bonds; the bit a_i travels with site 1 (a1, to b2), site 3 (a3, to b1) or site 5 (a2, to b3) |
| b_j-gate | applies φ_j† to its two sites, controlled on the bit it received, and outputs that bit as B_j |
| f-gate | receives the six sites and applies a channel that inverts V on its range, for example ρ ↦ V†ρV + Tr[(1 − VV†)ρ] ω for a fixed state ω |

The connectivity of this circuit lies in the crown's G♯.

**Proposition 2.** This circuit implements U_σ exactly iff

  τ1 V = φ2 V x,  τ2 V = φ3 V y,  τ3 V = φ1 V z    (the *staircase conditions*).

If the three residuals ‖τ1V − φ2Vx‖, ‖τ2V − φ3Vy‖ and ‖τ3V − φ1Vz‖ are at most ε (operator norm, as everywhere
below unless marked; `check_ring.py` prints Frobenius norms, which are at least as large), the circuit's channel is
within 10ε of U_σ in diamond norm.

*Proof.* Let T_a = τ1^{a1}τ2^{a2}τ3^{a3} and O_a = (φ1†)^{a3}(φ2†)^{a1}(φ3†)^{a2}. After the a- and b-gates the state
is Σ_a ψ_a |a3 a1 a2⟩_B ⊗ O_a T_a V|e⟩. So the circuit implements U_σ iff O_a T_a V = V R_a for all eight a.
* a = 100, 010, 001 give the three conditions.
* Conversely, put ρ(x) := φ2†τ1, ρ(y) := φ3†τ2, ρ(z) := φ1†τ3 (unitaries on the ring). Bonds commute when they are
  disjoint: the τ's pairwise, the φ's pairwise, and τ_i with φ_i. This gives O_a T_a = ρ(w_a), where w_a is the word
  defining R_a. For example, for a = 111:

    ρ(y)ρ(x)ρ(y)⁻¹ρ(z)ρ(y) = φ3†φ2†φ1† τ1τ2τ3 = O_111 T_111,

  and by cyclic symmetry the same holds for the other two words for r.
* The staircase conditions say ρ(s)V = Vσ(s) for s = x, y, z. Hence ρ(w)V = Vσ(w) for every word w.

For the bound: every w_a has length ≤ 5, so ‖O_aT_aV − VR_a‖ ≤ 5ε. Before f, the circuit applies an isometry that is
block-diagonal in a (the bits are copied), so it is within 5ε in operator norm of the isometry with blocks VR_a, which
followed by f gives U_σ. For isometries W1, W2, ‖W1·W1† − W2·W2†‖⋄ ≤ 2‖W1 − W2‖, and applying f does not increase
the diamond norm. ∎

**Ring circuits as a sufficient condition.** For circuits of exactly the form above, the staircase conditions are also
necessary (Prop. 2). That every crown circuit for U_σ can be brought to this shape at some larger d we have only in outline (sketch):
copy each bit into a site, and merge the remaining wires into the sites. We therefore treat the ring form as a
sufficient condition: all positive results below give genuine exact crown decompositions, while a negative result about
ring data would say nothing about Conjecture 4.13 until that sketch is made rigorous.

`ring8.py` (K = 2) and `ring8k.py` (any K) minimise the squared Frobenius residual of twelve equivalent conditions,
φ_j T_a V = T_{a′} V R_{a′}⁻¹R_a with a′ the flip of the bit read by b_j, normalised by 24. These conditions include
the three staircase conditions and follow from them, given the relations. `check_ring.py` recomputes both the
twelve-term cost and the three staircase residuals in plain numpy.

## 3. Staircase representations

The unitaries ρ(x), ρ(y), ρ(z) of §2 satisfy the defining relations of Γ identically: all three words for r equal
Φ†T, where Φ = φ1φ2φ3 and T = τ1τ2τ3. So every choice g of bond unitaries gives a representation ρ_g of Γ on
(C^d)^{⊗6}, which we call the **staircase representation**. Proposition 2 says:

> σ has exact ring data ⇔ σ is (isometric to) a subrepresentation of some staircase representation ρ_g.

Let
* R_ex = the instances with exact ring data, for some d;
* R_ap = the instances with ring data of arbitrarily small residual, for some d depending on the residual.

By Prop. 2, U_σ has exact (respectively approximate) crown decompositions for σ ∈ R_ex (respectively R_ap). Note that
ρ_g ∈ R_ex itself (take V = 1). In ρ_g the elements x, y, z, ξ1, ξ2, ξ3 act on three consecutive sites:

| Element | Image | Sites |
|---|---|---|
| x | φ2†τ1 | {6,1,2} |
| y | φ3†τ2 | {4,5,6} |
| z | φ1†τ3 | {2,3,4} |
| ξ1 | φ1†τ2†φ1τ2 | {3,4,5} |
| ξ2 | φ2†τ3†φ2τ3 | {1,2,3} |
| ξ3 | φ3†τ1†φ3τ1 | {5,6,1} |

## 4. Structure of R_ex and R_ap

**Proposition 3.** R_ex and R_ap contain every 1-dimensional representation. Both are closed under direct sums, tensor
products, subrepresentations, complex conjugation and unitary equivalence.

*Proof.*
* **1-dimensional:** d = 1 with phases.
* **Subrepresentations:** restrict V.
* **Conjugation:** use ḡ and V̄.
* **Tensor products:** use sites C^{d1} ⊗ C^{d2}, bond unitaries u¹ ⊗ u² and V1 ⊗ V2. Then ρ_g = ρ_{g1} ⊗ ρ_{g2},
  and residuals add.
* **Direct sums:** use sites C^{d1} ⊕ C^{d2} ("flag" 1 or 2). Each bond unitary acts as u¹ on the flag-(1,1) part, as
  u² on the flag-(2,2) part, and as the identity on mixed flags. Take V(ψ1 ⊕ ψ2) = V1ψ1 + V2ψ2, placed in the
  all-flag-1 and all-flag-2 subspaces respectively. These subspaces are invariant, and ρ_g acts on them as ρ_{g1} and
  ρ_{g2}. ∎

**Corollary 4.** Let bΓ be the Bohr compactification of Γ. There are closed normal subgroups N′ ⊆ N ⊆ bΓ such that
R_ex consists of the representations σ whose continuous extension σ̂ to bΓ is trivial on N (that is, σ factors
continuously through bΓ/N), and R_ap of those with σ̂ trivial on N′.

*Proof.* Take R = R_ex or R_ap and N := ∩_{σ∈R} ker σ̂, where σ̂ is the extension of σ to bΓ. Every σ ∈ R factors
through bΓ/N. The matrix coefficients of members of R form a unital *-algebra of functions on bΓ/N (Prop. 3), and it
separates points, so by Stone–Weierstrass it is dense in C(bΓ/N). Let π be an irreducible representation of bΓ/N. By
Schur orthogonality its coefficients are orthogonal to those of every irreducible representation not equivalent to π.
Members of R decompose into irreducibles inside R, so π must be equivalent to a member of R. Direct sums then give
every representation of bΓ/N. ∎

**Proposition 5 (criterion for R_ex).** σ ∈ R_ex iff for some choice g of bond unitaries, σ = π ∘ ρ_g for a continuous
representation π of the compact group K_g := closure of ρ_g(Γ).

*Proof.* "⇒": the range of V is ρ_g-invariant, hence K_g-invariant. "⇐": the representation ρ_g is a faithful
representation of K_g. Every irreducible representation of K_g occurs in some ρ_g^{⊗a} ⊗ ρ̄_g^{⊗b}, and that is again a
staircase representation (Prop. 3). ∎

Consequences:
* **Finite image.** If σ(Γ) = G is finite, then σ ∈ R_ex iff every representation of G (pulled back to Γ) is in R_ex,
  because the tensor powers of a faithful representation of G contain every irreducible of G. The same holds for R_ap.
  In particular, whether σ ∈ R_ex (or R_ap) depends only on ker σ.

  Example (numerical): `fg_icosa_5` and `fg_icosa_11` both have image the binary icosahedral group 2I (the generated
  group has 120 elements, computed by script). Up to a sign on each generator (a 1-dimensional representation), one is
  the Galois conjugate (√5 → −√5) of the other; we checked this numerically on the traces of 320 random words. Given
  these checks, they are in R_ex together or not at all, and likewise for R_ap. Their best ring data at d = 2 (§7) have
  the same cost to 13 digits, 0.118203395424. Such a σ needs a staircase group K_g whose component group maps onto G.
* **Dense image.** By Prop. 5, a qubit σ whose image is dense in SU(2) (numerically, `pt0` is one) is in R_ex only if some K_g has
  a quotient isomorphic to SU(2): π(K_g) is compact and, by continuity, equals the closure of σ(Γ).

## 5. What a subsystem of the ring can know (arc lemma)

**Lemma 6.** Let ring data have ‖ρ_g(h)V − Vσ(h)‖ ≤ δ for some h ∈ Γ such that ρ_g(h) acts only on a set S of sites.
Let K = 2, and let σ(h) rotate the Bloch sphere by an angle θ ∈ (0, π] about an axis n. Let Λ(ρ) := Tr_S(VρV†), the
state on the complementary sites. Then for every v ⊥ n:

  ‖Λ(v·σ⃗)‖₁ ≤ 2δ|v| / sin(θ/2).

For exact data (δ = 0), the complementary sites see only the n-component of the logical Bloch vector.

*Proof.* Tr_S is unchanged by conjugation with a unitary on S. Hence
‖Λ(σ(h)ρσ(h)†) − Λ(ρ)‖₁ ≤ 2δ‖ρ‖₁ for every operator ρ. Apply this to ρ = w·σ⃗ with w ⊥ n, for which
σ(h)ρσ(h)† = (Rw)·σ⃗. Use |(R − 1)w| = 2 sin(θ/2)|w|, so that every v ⊥ n is of the form (R − 1)w. ∎

**Cuts.** Suppose x, y, z are not scalars. This is automatic when at least two ξ's are non-scalar: if x is a scalar
then ξ2 = ξ3 = 1, and cyclically. (For one non-scalar ξ it can fail: x = 1 gives a valid instance, and the arc argument
below then says nothing.) With h = x, the arc {3,4,5} sees only the n_x component. If ξ1 is not a scalar, it commutes
with x and so has the same axis; then the arc {6,1,2} also sees only that component. So an instance with k non-scalar
ξ's forces k "cuts" of the ring, each separating two arcs that both see only one Bloch component.

Three cuts can be satisfied exactly for special axis configurations: `hexweyl2.py` builds them from Z_3 and
Z_5 hexagon Weyl codes. The Z_5 configuration is exactly that of `fg_icosa_11`. So the arc constraints alone do not rule
out `fg_icosa_11`; the obstruction, if there is one, is in the staircase factorisation.

## 6. Exactly solvable instances

**Theorem 7 (proved).** Every qubit instance (K = 2) in which some pair of x, y, z commutes or anticommutes, that is,
every qubit instance with at most two non-scalar ξ's, is in R_ex, with qubit sites (d = 2). So U_σ has an exact crown
decomposition for all of them.

*Proof.* Three reductions first.
* *Rotation.* The site map s ↦ s + 4 (mod 6) maps the bonds τ1 → τ2 → τ3 → τ1 and φ2 → φ3 → φ1 → φ2, so it permutes
  the three staircase conditions cyclically: ring data for (x, y, z) become ring data for (z, x, y). The relations are
  also invariant under this cyclic shift. So we may assume that the special pair is (y, z).
* *Phases.* Each relation word contains each generator with exponent sum 1. So multiplying a generator by a scalar
  of modulus 1 keeps the relations, and ring data follow by multiplying the matching τ by the same scalar.
* *Basis.* Ring data V for WσW† give ring data VW for σ.

*Case A: y and z anticommute.* Then tr y = tr z = 0 (from y = −zyz⁻¹). Scaled into SU(2), y = i n·σ⃗ and z = i m·σ⃗
with unit vectors n, m, and yz + zy = −2(n·m) forces n ⊥ m. A rotation (an element of SU(2)) takes (n, m) to the x- and
z-axes. So after the reductions, y = iX, z = iZ and x = u = a + i(bX + cY + dZ), with a, b, c, d real and
a² + b² + c² + d² = 1. A direct computation gives r1 = r3 identically and
r1 − r2 = −4(ac − bd)u, so the relations hold iff **ac = bd**.

Take the 4-qubit code on sites 1, 2, 4, 6 with stabilizers X1X2X4X6, Z1Z2Z4Z6, Z1Z2, Z3 and Z5. Its basis is
V|0⟩ = (|000000⟩ + |110101⟩)/√2 and V|1⟩ = (|000101⟩ + |110000⟩)/√2 (sites 1–6), with logical X̄ = X4X6 and Z̄ = Z2Z4.
* **y:** τ2 = iX ⊗ 1 on {4,5} and φ3 = 1 ⊗ X on {5,6}. Then φ3†τ2 = iX4X6 acts on the code as iX.
* **z:** τ3 = iZ ⊗ 1 on {2,3} and φ1 = 1 ⊗ Z on {3,4}. Then φ1†τ3 = iZ2Z4 acts as iZ.
* **x:** φ2 = (CNOT₁₂ (u ⊗ 1) CNOT₁₂)† on {1,2}, and τ1 = |0⟩⟨0| ⊗ 1 + |1⟩⟨1| ⊗ D on {6,1}, with
  D = u†XuX.

  Why this works for x:
  * Decoding sites 1 and 2 with CNOT₁₂ leaves site 2 in |0⟩ and site 1 holding k ⊕ m, where k is the logical bit and
    m is the common bit of sites 4 and 6. So u applied to site 1 acts on the logical qubit as u when m = 0, and as XuX
    when m = 1.
  * τ1 first applies the correction D in the m = 1 branch, read off site 6. Since D is diagonal (next point), it
    commutes with CNOT₁₂, so site 1 receives D and then u. In the m = 1 branch site 1 holds k ⊕ 1, so this acts on the
    logical qubit as X(uD)X = X(XuX)X = u. Both branches therefore act as u.
  * D must act on the encoded site 1 without disturbing Z1Z2 = 1, so it must be diagonal. Now
    XDX = Xu†Xu = (a² + b² − c² − d²) + 2i(ac − bd)Y + 2i(ad + bc)Z, which is diagonal exactly when ac = bd: the
    relations are precisely what makes the construction work.

*Case B: y and z commute.*
* If y is a scalar, put the logical qubit on site 2 (other sites |0⟩). Use φ2 = (1 ⊗ x)† on {1,2}, τ3 = z ⊗ 1 on
  {2,3}, τ2 = y (a scalar), and identities elsewhere.
* If z is a scalar, put it on site 6 instead. Use τ1 = x ⊗ 1 on {6,1}, φ3 = (1 ⊗ y)† on {5,6}, τ3 = z (a scalar),
  and identities elsewhere.
* Otherwise y and z are diagonal and non-scalar in a common basis: y = diag(p, p⁻¹) and z = diag(q, q⁻¹), up to
  phases, with p² ≠ 1 ≠ q². Write x = a + i(bX + cY + dZ) ∈ SU(2), up to a phase, with a, b, c, d real, as in case A. Then r1 = r3
  identically, and
  (r1 − r2)₁₁ = (a + id)(b² + c²)(1 − p²)(1 − q²)/(pq). So x is diagonal (b = c = 0) or anti-diagonal (a = d = 0).

  Use the repetition code V|k⟩ = |k⟩₂|k⟩₆ (other sites |0⟩, identities for the gates not named) with φ3 = (1 ⊗ y)† on {5,6} and τ3 = z ⊗ 1 on {2,3}. For x, use either
  τ1 = x ⊗ 1 on {6,1} (diagonal x), or τ1 = x ⊗ 1 and φ2 = 1 ⊗ X on {1,2} (anti-diagonal x). ∎

[`twocut.py`](scripts/twocut.py) runs four checks in about a second:
1. It checks the identities of the proof symbolically. These are the relations in both cases, and the staircase
   conditions for all real (a, b, c, d) with a² + b² + c² + d² = 1 and ac = bd, by Gröbner reduction, and for case B
   with generic entries.
2. It builds ring data for the four finite 2T instances below and checks them in exact arithmetic over Q(i, √5),
   starting from the exact triples that the stored arrays round.
3. It applies the construction to every stored qubit instance with a commuting or anticommuting pair (cost ≤ 1e-28
   with `check_ring.py`, gates unitary and V an isometry to 1e-12) and confirms that the other stored instances are
   three-cut.
4. It runs random instances of every case, rotated and conjugated at random.

For qubits, then, exact solvability is open only for the three-cut instances of §7.

**What the optimiser found.** Before the theorem, the optimiser had found the ring data below, recomputed by
`check_ring.py` (solutions in `data/solutions/`). The status column says what is now proved.

| Instance | K | ξ1, ξ2, ξ3 (SO(3) angle, degrees; 0 = scalar) | d | cost | status |
|---|---|---|---|---|---|
| `pauli_xyz` | 2 | 0, 0, 0 | 2 | 2.4e-16 | Thm. 7 |
| `mono_0` (monomial) | 2 | 93.4, 0, 0 | 2 | 1.4e-15 | Thm. 7 |
| `twocut_k1_s4` | 2 | 0, 162.0, 5.4 | 2 | 4.7e-14 | Thm. 7 |
| `twocut_k2_s4` | 2 | 65.1, 0, 30.3 | 2 | 3.7e-15 | Thm. 7 |
| `twocut_k3_s1` | 2 | 31.5, 176.8, 0 | 2 | 2.0e-15 | Thm. 7 |
| `twocut_k3_s2` | 2 | 94.2, 175.4, 0 | 2 | 1.5e-15 | Thm. 7 |
| `fg_octa_2` (image 2T) | 2 | 0, 180, 180 | 2 | 3.1e-16 | Thm. 7; exact data |
| `fg_octa_6` (image 2T) | 2 | 180, 0, 180 | 2 | 1.8e-16 | Thm. 7; exact data |
| `fg_icosa_2` (image 2T) | 2 | 0, 180, 180 | 2 | 2.2e-16 | Thm. 7; exact data |
| `fg_icosa_7` (image 2T) | 2 | 180, 0, 180 | 2 | 3.1e-16 | Thm. 7; exact data |
| `qudit_k3_s3` | 3 | non-scalar, non-scalar, scalar | 3 | 3.8e-15 | numerical |
| `twocut_k3_s1 ⊗ twocut_k1_s4` (Prop. 3) | 4 | non-scalar, non-scalar, non-scalar | 4 | 9.8e-14 | Thm. 7 + Prop. 3 |

What the table shows:
* **Beyond Clifford (proved).** Prop. 3 already gives non-Clifford examples, such as diagonal x, y, z with generic
  phases. Theorem 7 adds every qubit instance with a commuting or anticommuting pair, including random ones with
  irrational angles.
* **Not only monomial instances (proved).** Call an instance *monomial* if it preserves a pair of distinct lines. The four
  finite two-cut instances generate the binary tetrahedral group 2T (order 24, element orders ≤ 6). 2T acts
  irreducibly on C², so it fixes no line. It has no subgroup of index 2, so it swaps no pair of lines. Hence these
  instances are not monomial, and Theorem 7 makes them exactly solvable. The `fg_*` names come from the search that
  produced them, not from their image groups.
* **Not killed by triple commutators (proved).** ρ_g ∈ R_ex for every g, and `circrep.py` evaluates
  ‖[[ξ1, ξ2], ξ3] − 1‖ ≈ 8 (Frobenius) for a random ρ_g, far above rounding error.
* **All three ξ's non-scalar (proved).** The K = 4 tensor instance has all three ξ's non-scalar and is in R_ex by
  Theorem 7 and Prop. 3. (Its triple commutator is trivial, since each factor has a scalar ξ.)

**What is still numerical.** Only the qutrit instance `qudit_k3_s3`. Its cost c bounds each staircase residual by
√(24c) in Frobenius norm, about 3e-7 here, and by Prop. 2 its circuit is within about 3e-6 of U_σ in diamond norm. A
proof would need a certification step (for example a Newton–Kantorovich argument), which we have not done.

## 7. Three-cut qubit instances

For qubit instances where no pair of x, y, z commutes or anticommutes, the optimiser never reached zero:

| Instance (ξ angles) | d = 2 | d = 3 | d = 4 |
|---|---|---|---|
| `fg_icosa_5`, image 2I (72, 72, 72) | 0.1182034 | — | — |
| `fg_icosa_11`, image 2I (144, 144, 144) | 0.1182034 (300 restarts; 230 reach it) | 0.1182034 (60/60) | — |
| `fg_octa_1`, image 2O (120, 180, 120) | 0.1604840 (300; 274) | 0.1604840 (60/60) | 0.1604840 |
| `pt0`, dense image (151.9, 135.4, 33.9) | 0.03990 (400; 4) | 0.03678 (60; 1) | 0.04120 (12, iteration-capped) |
| `xi3fam_10` (117.9, 118.2, 10.0) | 1.07995e-3 | 1.07995e-3 | 1.07995e-3 |

`xi3family.py` makes instances whose third ξ has a prescribed angle θ. Their d = 2 optimum is about
1.08e-5 · θ² (θ in degrees), for 0.01° ≤ θ ≤ 10°. At θ = 10° (and for pt0 at d = 2), the optimal ring data are
*exact* ring data for a nearby two-cut instance.

**These numbers do not show that three-cut instances are unsolvable.**
* **Control.** For the K = 4 tensor instance, ring data with cost 9.8e-14 exist at d = 4 (§6, built by Prop. 3), and
  at d = 2 the optimiser once reached 4.9e-13. But from random starts:
  * at d = 2 it stopped at 5.752e-4 in 17 of 20 restarts;
  * at d = 3 it stopped at 5.752e-4 in 3 of 3;
  * at d = 4 it stopped at 5.752e-4 in 2 of 2.

  So the optimiser can stall far above the lowest attainable cost.
* **pt0 still improves.** Its best value drops from 0.03990 (d = 2, 400 restarts) to 0.03678 (d = 3, 60 restarts). The
  d = 4 runs (12 restarts, iteration-capped) did not get below 0.04120.
* **The arc constraints do not exclude `fg_icosa_11`.** At d = 5 they can be met exactly (§5), yet the optimiser
  started there still ends at 0.1182034.

**A special family.** `su2circ.py` and `su2scan2.py` scan staircase representations that commute with a global SU(2)
(sites carry spins up to 3/2) and read off the irreducible pieces of their multiplicity spaces. Among these, every
2-dimensional piece has at most one non-scalar ξ, and every 3-dimensional piece has at most two. Nontrivial triple
commutators first appear in dimension 4. So this family contains no three-cut qubit instance. This is weak evidence
only, since the family is very special.

### Linear and Clifford staircases cannot be three-cut (Proposition 8, proved)

A *linear staircase* replaces the tensor product of sites by a direct sum. Take W = W_1 ⊕ … ⊕ W_6 over a field F,
invertible gates on W_a ⊕ W_b with the bonds of §2, and L(x) = φ2⁻¹τ1, L(y) = φ3⁻¹τ2, L(z) = φ1⁻¹τ3. The relations
of Γ hold for the same reason as in §3. Linear staircases arise in two ways.
* *Over C, with unitary gates:* the one-excitation sector of an ordinary staircase. Give site s the space C ⊕ W_s and
  let each gate fix the vacuum, act on the one-excitation space W_a ⊕ W_b, and act as the identity on the rest. The
  one-excitation subspace ⊕ W_s is invariant, so these representations lie in R_ex.
* *Over a finite field F_q:* the linear gates permute the basis of C[W_1] ⊗ … ⊗ C[W_6]. So they are staircase
  representations with finite image L(Γ), and by Prop. 5 every representation of L(Γ), pulled back to Γ, is in R_ex.
  The action of a staircase of Clifford gates on Pauli operators modulo phases is a linear staircase over F_p. The
  logical action of a stabilizer or subsystem code on one logical qudit is a 2-dimensional subquotient of it.

**Proposition 8.** In every 2-dimensional subquotient of a linear staircase, over any field and with any sites, two of
x, y, z act by commuting matrices. In particular no such subquotient is three-cut.

*Proof* (found by Gemini 4 Neon; checked by us and by `linstair.py`). Put A = L(x) − 1, B = L(y) − 1, C = L(z) − 1
and A′ = L(x)⁻¹ − 1, B′, C′ likewise.
* *Supports.* A and A′ vanish on W_3 ⊕ W_4 ⊕ W_5 and map into W_6 ⊕ W_1 ⊕ W_2. Moreover A(W_2) ⊆ W_1 ⊕ W_2, since τ1
  fixes W_2, and A′(W_6) ⊆ W_6 ⊕ W_1, since φ2 fixes W_6. The same holds for B and C after shifting sites.
* *Identities.* Chasing subspaces, e.g. BAC(W) ⊆ BA(W_2) ⊆ B(W_1 ⊕ W_2) = 0, gives

    BAC = ACB = CBA = 0 and CA′B = BC′A = AB′C = 0

  on W, hence on every subquotient. Let a, b, c, a′, b′, c′ be the induced 2 × 2 matrices.
* *Rank cases.* The set of identities is invariant under x → z → y → x.
  * If one of a, b, c is 0, that generator acts trivially.
  * If two are invertible, one of the first three identities forces the third to be 0.
  * Suppose a is invertible and b, c have rank 1. Then acb = 0 gives cb = 0, and bc′a = 0 gives bc′ = 0. For a 2 × 2
    matrix M with rank(M − 1) = 1, Cayley–Hamilton gives M⁻¹ − 1 = −(det M)⁻¹(M − 1). So c′ is a multiple of c,
    hence bc = cb = 0, and y, z commute.
  * Suppose a, b, c all have rank 1. Then a′, b′, c′ are multiples of a, b, c, so all six products of a, b, c in
    distinct orders vanish. Write a = u_x α_xᵀ, and so on, and put p_ij = α_iᵀu_j. Every ordering (i, j, l) gives
    p_ij p_jl = 0. So two of p_yx, p_xz, p_zy vanish, and two of p_xy, p_yz, p_zx. Some pair then has
    p_ij = p_ji = 0, and those two generators commute. ∎

`linstair.py` checks the six identities exactly over F_7 for random gates with 1, 2 and 3 dimensions per site. It
checks the 2 × 2 step exhaustively over GL(2,3) and SL(2,5), and with `--full` over GL(2,5) (480³ triples).

So the natural generalisations of Theorem 7 cannot reach three-cut instances:
* no Clifford staircase acts three-cut on a logical qudit;
* the one-excitation sector of a staircase has no three-cut 2-dimensional piece.

A construction must use several excitations, that is, genuine tensor-product structure. Proposition 8 does not rule
out a finite L(Γ) mapping onto 2I in some other way, through a larger subquotient. Every subquotient satisfies the six
identities, though, and numerically no symmetric power Sym^j σ (j ≤ 5) of `fg_icosa_11`, `fg_icosa_5` or `fg_octa_1`
satisfies them under any character twist.

### Remarks: refuted working conjectures

We record four working conjectures that we refuted, so that nobody repeats them.
1. *Only monomial instances are exactly solvable.* Refuted (proved) by the non-monomial 2T instances of §6
   (Theorem 7).
2. *R_ex is the class of representations that kill triple commutators.* Refuted (proved) in §6: ρ_g ∈ R_ex for every
   g, and a random ρ_g has ‖[[ξ1, ξ2], ξ3] − 1‖ ≈ 8.
3. *The optimiser's floors are identical for d = 2…6* (our working notes). This rested on too few restarts and is false
   for pt0 (above).
4. *With qubit sites, the arc constraints of §5 force the axes to be pairwise orthogonal or parallel* (our working
   notes). The numerics pointed this way at 30°, 80° and 89°, but the claim is false.
   * Gemini 4 Neon found exact qubit data meeting all six arc constraints with axes at 90°, 90° and 60°: a Bell pair
     on sites 1, 3 times the 2-dimensional space of 4-qubit singlets on sites 2, 4, 5, 6.
   * `arc60.py` checks it.
   * So at d = 2 too, any obstruction for three-cut instances lies in the staircase factorisation and not in the arc
     constraints alone.

## 8. The open question

> Is a three-cut qubit instance with finite image, such as `fg_icosa_11`, in R_ap? (By §4 the answer depends only on
> ker σ.) Is a dense-image three-cut instance such as `pt0` in R_ap?

* **If some three-cut σ is not in R_ap**, and the ring form is shown to be necessary in approximate form, then U_σ has
  no approximate crown decomposition, and Conjecture 4.13 fails for a situation with four inputs and four outputs in
  3+1-dimensional Minkowski space.
* **If all are in R_ap**, the pass-through family is settled. The crown case in general would still be open.

By Proposition 5, a proof of R_ex-membership amounts to exhibiting a staircase circuit whose closure group has the
right quotient (2I for `fg_icosa_11`). By Theorem 7, three-cut instances are the only qubit instances whose exact
solvability is open. The construction of Theorem 7 does not extend directly: in its code the y and z conditions can
only apply logical Paulis, and a three-cut instance needs a non-Pauli action on at least two of the three
conditions. By Proposition 8, swapping in other stabilizer codes or Clifford gates does not help either: a logical
qudit of a Clifford staircase is never three-cut.

## Appendix: the group behind the ring

The flip operators of a crown circuit are involutions with prescribed commutations. They generate a quotient of the
right-angled Coxeter group W on the triangular-prism graph. Let H be the subgroup generated by f2t1, f3t2 and f1t3; it
has index 8 in W (`coset.py`), and these elements act on the a = 000 sector as ρ(x), ρ(y), ρ(z). `rs8.py` computes a
Reidemeister–Schreier presentation of H: six relators of length 10. `rs_relators_check.py` checks two directions:
* every bundled instance satisfies these relators (with p = x, q = y⁻¹, r = z);
* random non-abelian SU(2) solutions of the relators satisfy the pass-through relations.

So H and Γ have the same SU(2) points we sampled. We have not proved H ≅ Γ, and nothing above depends on it.
