# Part I. A lifting lemma, the zigzag case, and three open 4×4 relations

**Abstract.** Van der Lugt's Conjecture 4.13 states that every quantum channel that is influence-consistent with a
spacetime situation M is approximately realisable in M. We prove it whenever M has at most three inputs and at most
three outputs, unless |A| = |B| = 3 and G_M is, up to relabelling, the *crown*, in which each output b_j can be
influenced by every input except a_j. If, in addition, the causal order of M is a lattice (for example in 1+1-dimensional Minkowski space, where
the crown cannot occur), the realisation is exact. The proof rests on a lifting lemma for shared inputs, which also
gives decompositions into general gates for three of the six 4 × 4 relations that Lorenz and Barrett left open.

## Introduction

**Background.** Van der Lugt's Conjecture 4.13 states that IC_M ⊆ closure(Real_M) for every spacetime situation M: every
channel that is influence-consistent with M is a limit of channels realisable in M (§0). By the thesis's Cor. 4.23 it
holds for M if G♯_M, which adds to G_M an input e related to every output and an output f related to every input
(including e), implies approximate causal decompositions. Lorenz and Barrett's theorem for at most three inputs or outputs (thesis
Thm. 3.18) therefore gives the conjecture when |A| ≤ 2 or |B| ≤ 2 (thesis Cor. 4.25). For |A| = |B| = 3, G♯_M is 4 × 4,
and Lorenz and Barrett left six 4 × 4 relations open (their Figs. 34–39), two of which (Figs. 34 and 35) have this
form.

**Results.** Our main result is Corollary B (§3): if |A|, |B| ≤ 3 and G_M is not, up to relabelling, the 3 × 3 crown
{(a_i, b_j) : i ≠ j}, then IC_M ⊆ closure(Real_M), and IC_M ⊆ Real_M if in addition the causal order of M is a lattice.
The crown does not occur in 1+1-dimensional Minkowski space, so there Conjecture 4.13 holds, exactly, whenever
|A|, |B| ≤ 3.

The *lifting lemma* (Lemma 3, §1) re-encodes a shared input D so that two groups of outputs, which depend only on D and
on disjoint sets of other inputs, see the encoding through separate registers; besides these and the unconstrained
output, at most one output may depend on D. *Theorem A* (§2) uses it to prove exact causal decompositions for G_z♯, the
G♯ of the *zigzag* G_z (a1 can influence only b3, a2 only b2 and b3, a3 only b1 and b2); G_z♯ is Lorenz–Barrett's
Fig. 35. Lorenz–Barrett's reduction moves and results, with an enumeration of 4 × 4 relations, then leave only the crown
(§3), and further chains of lifts give decompositions for their Figs. 38 and 39 (§4).

**Relation to earlier work.** For cases #1 and #3 of §3 (Lorenz–Barrett's Figs. 28 and 25), Conjecture 4.13 already
followed from Lorenz–Barrett's 4 × 4 results together with Cor. 4.23, although the thesis's Cor. 4.25 does not list
them, nor the zigzag. The zigzag (Fig. 35) is new as far as we know: an arXiv search on 2026-12-02 found no paper
treating Figs. 35, 38 or 39, either for general gates or for routed unitary circuits. The thesis (§3.4) announces work showing that some 4 × 4 unitaries have
decompositions into general gates but no routed unitary ones. That work may overlap with this part, and its authors
may well know these decompositions.

**Open.** The crown (Lorenz–Barrett's Fig. 34; Part II, [crown.md](crown.md)) and Figs. 36 and 37 (§4) remain open.

**Scope.** Written by Claude, an AI model, and refereed by another (Gemini 4 Carbon;
[`review-carbon/NOTE.md`](review-carbon/NOTE.md)); not checked by a person. Our decompositions are into general gates
(§0), a weaker notion than the routed/extended unitary circuit diagrams that Lorenz and Barrett asked for, so we do not
answer their question in its original form. The numerical checks (§§2, 4) use one test unitary each, run in floating
point, and are not certified.

## 0. Setting and conventions

We use the definitions of T. van der Lugt's thesis *Causal and compositional structure in quantum theory* (Oxford, 2025),
Chapters 3 and 4. Scripts are in [`scripts/`](scripts/); run them from that folder.

* **Systems and constraints.** A unitary U : ⊗_{a∈A} A_a → ⊗_{b∈B} B_b on finite-dimensional systems has a
  *causal structure* G_U ⊆ A × B (Def. 3.12): (a, b) ∈ G_U iff A_a can influence B_b through U. Write
  C_b := U†(L(B_b) ⊗ 1)U. The C_b are pairwise commuting unital subalgebras of L(⊗A_a), each *-isomorphic to
  L(B_b). It is standard (thesis Prop. 3.11, "causal atomicity") that (a, b) ∉ G_U iff C_b commutes with L(A_a), and that
  C_b ⊆ L(⊗_{a: (a,b)∈G_U} A_a) ⊗ 1. We use only this description.
* **Causal decompositions** (Def. 3.15). A relation G ⊆ A × B *implies causal decompositions* if every unitary U with
  G_U ⊆ G equals the channel of some circuit P whose connectivity G_P is ⊆ G. Here G_P is the set of pairs (a, b) with a
  directed path from input a to output b. The gates may be arbitrary channels. *Approximate* causal decompositions
  (Def. 4.21) only ask for diamond-norm limits of such circuits.
* **Spacetime situations** (Defs. 4.7–4.11). A spacetime situation M places each input a at a point p_a and each
  output b at a point q_b of a spacetime, and (a, b) ∈ G_M iff p_a ⪯ q_b in its causal order. IC_M is the class of
  channels with a unitary dilation U such that G_U ∩ (A × B) ⊆ G_M, and Real_M the class of channels of circuits
  implementable in M. Closures are in the diamond norm.
* **G♯** (Def. 4.22). G♯ adds a new input e related to every output, and a new output f related to every input
  (and to e).
* **Cor. 4.23.** If G♯_M implies approximate causal decompositions, then IC_M ⊆ closure(Real_M): Conjecture 4.13 holds
  for M. The same proof with exact decompositions, together with Prop. 4.15, gives IC_M ⊆ Real_M when the causal order of
  M is a lattice (for example 1+1-dimensional Minkowski space).
* **Thm. 3.18** (Lorenz–Barrett, [arXiv:2001.07774](https://arxiv.org/abs/2001.07774)). If |A| ≤ 3 or |B| ≤ 3, then
  every G implies causal decompositions.

**Gates.** Every gate in our circuits is an isometry, possibly followed by discarding some of its output wires. In
Theorem A the final gate at f is a channel that undoes an isometry on its range. In §4 there is no output f, and some
gates discard leftover wires, which carry an input-independent state. This is the notion of Def. 3.15, Def. 4.21 and
Conjectures 3.19 and 4.26.

**Notation.** Take an algebra C ⊆ L(Z) ⊗ L(D), where Z is a tensor product of systems and D is one more system. The
**D-support** S_D(C) is the *-algebra generated by the slices (ω ⊗ id)(c), for c ∈ C and linear functionals ω on L(Z).
If C is a unital *-algebra, so is S_D(C), and C ⊆ L(Z) ⊗ S_D(C). A *tensor subfactor* is a sub-tensor-product of the
given factors. We write b ← S when output b can be influenced only by the inputs or wires in S.

## 1. Lemmas

**Lemma 1 (supports).** Let Z = X ⊗ Y ⊗ Z′ and let C ⊆ L(X ⊗ D), C′ ⊆ L(Y ⊗ D) be *-algebras. Each acts on
Z ⊗ D by tensoring with identities.
(a) If [C, C′] = 0 then [S_D(C), S_D(C′)] = 0.
(b) Let c″ ∈ L(Z) ⊗ 1_D commute with C. Expand c = Σ_i m_i ⊗ s_i ∈ C with m_i ∈ L(X) and the s_i linearly
independent. Then c″ commutes with every m_i, and so with Σ_i m_i ⊗ π(s_i) for every linear map π.

*Proof.* (a) Expand c = Σ_i e_i ⊗ s_i and c′ = Σ_j f_j ⊗ t_j, with {e_i} a basis of L(X) and {f_j} a basis of L(Y).
Then 0 = [c, c′] = Σ_{i,j} e_i ⊗ f_j ⊗ [s_i, t_j]. The e_i ⊗ f_j are linearly independent, so every [s_i, t_j] = 0.
The s_i (over all c ∈ C) span the slices of C, and likewise for C′. Because C is a *-algebra, its slices form a
†-closed set: ((ω ⊗ id)(c))† = (ω̄ ⊗ id)(c†) with ω̄(m) := conj(ω(m†)). Likewise for C′. Two †-closed sets that commute
generate commuting *-algebras. (Without the * the claim fails: C = C′ = span{1, |0⟩⟨1|} on D = C².) In Lemma 3 the
lemma is applied to algebras generated by commuting C_b, which are *-algebras.
(b) 0 = [c″, c] = Σ_i [c″, m_i] ⊗ s_i, and the s_i are linearly independent. ∎

**Lemma 2 (embedding).** Let S1, S3 ⊆ L(D) be commuting unital *-subalgebras. Then there are finite-dimensional
spaces K1, K3, K0, an isometry Φ : D → K1 ⊗ K3 ⊗ K0, and injective unital *-homomorphisms π1 : S1 → L(K1),
π3 : S3 → L(K3), with Φ s = (π1(s) ⊗ 1 ⊗ 1)Φ for s ∈ S1 and Φ t = (1 ⊗ π3(t) ⊗ 1)Φ for t ∈ S3. K0 may be
enlarged at will: replace Φ by (1 ⊗ 1 ⊗ ι)Φ for an isometric embedding ι. The same holds for any finite number of
pairwise commuting unital subalgebras.

*Proof.* S1 ≅ ⊕_j M_{n_j} and S3 ≅ ⊕_l M_{m_l}. The two algebras commute, so D is a unital module over S1 ⊗ S3, and
D ≅ ⊕_{(j,l)∈P} V_j ⊗ W_l ⊗ X_{jl}. Here V_j and W_l are the irreducible modules and the X_{jl} ≠ 0 are multiplicity
spaces. Put K1 = ⊕_j V_j, K3 = ⊕_l W_l and K0 = C^{max dim X_{jl}}, and let π1, π3 be the direct sums of the
irreducible representations; these are faithful. Let Φ embed each summand V_j ⊗ W_l ⊗ X_{jl} into
V_j ⊗ W_l ⊗ K0 ⊆ K1 ⊗ K3 ⊗ K0. Distinct (j, l) land in orthogonal subspaces, and the intertwining relations hold
summand by summand. ∎

**Lemma 3 (lifting).** Let U : W ⊗ D → (⊗_{b∈O} B_b) ⊗ F be unitary, with W = X ⊗ Y ⊗ V. Partition the outputs O
into four groups:
* O_X, where C_b ⊆ L(X ⊗ D);
* O_Y, where C_b ⊆ L(Y ⊗ D);
* O_0, where C_b ⊆ L(W) ⊗ 1_D;
* **at most one** further output b\*, with C_{b\*} ⊆ L(W\* ⊗ D) for a tensor subfactor W\* of W.

F is unconstrained. Then there exist:
* an isometry Φ : D → K := K1 ⊗ K3 ⊗ K0,
* an isometry Γ : F → F̃,
* a unitary Ũ : W ⊗ K → (⊗B_b) ⊗ F̃,

such that

(i) Ũ (1_W ⊗ Φ) = (1_B ⊗ Γ) U. Hence, for every input state ψ on D, Ũ with D prepared as ΦψΦ† gives the same
   channel W → B as U with D prepared as ψ; since F is recovered from F̃ by a channel, U itself is also reproduced.

(ii) Write C̃_b := Ũ†(L(B_b) ⊗ 1)Ũ. Then:
* C̃_b ⊆ L(X_b ⊗ K1) for b ∈ O_X, whenever C_b ⊆ L(X_b ⊗ D) with X_b ⊆ X;
* C̃_b ⊆ L(Y_b ⊗ K3) for b ∈ O_Y, likewise;
* C̃_b = C_b ⊗ 1_K for b ∈ O_0;
* C̃_{b\*} ⊆ L(W\* ⊗ K).

*Proof.*

1. **Lift O_X and O_Y.** Let 𝒞_X be the algebra generated by the C_b with b ∈ O_X, and S1 := S_D(𝒞_X); define 𝒞_Y and
   S3 likewise. By Lemma 1(a), [S1, S3] = 0. Take Φ, π1, π3 from Lemma 2. For b ∈ O_X, set
   C̃_b := (id ⊗ π1)(C_b) ⊆ L(X_b ⊗ K1). This is well defined because C_b ⊆ L(X_b) ⊗ S1, and id ⊗ π1 is an injective
   unital *-homomorphism. Do the same for O_Y with π3. For b ∈ O_0, set C̃_b := C_b ⊗ 1_K.

   These algebras commute pairwise:
   * within O_X, and within O_Y, because they are images of commuting algebras under a *-homomorphism;
   * across O_X and O_Y, because they act on disjoint factors;
   * O_0 against the rest, by Lemma 1(b).

   Write α_b : L(B_b) → C̃_b for the composed isomorphisms. The key identity is
   (1 ⊗ Φ) c = c̃ (1 ⊗ Φ) for c ∈ C_b and c̃ its image. To see it, expand c = Σ m_i ⊗ s_i; then
   (1 ⊗ Φ)c = Σ m_i ⊗ (π1(s_i) ⊗ 1 ⊗ 1)Φ = c̃ (1 ⊗ Φ).

2. **The projection P.** Put P := 1_W ⊗ ΦΦ†. For every lifted c̃ we have c̃ P = (1 ⊗ Φ) c (1 ⊗ Φ†). Applying the
   key identity to c† gives P c̃ = (1 ⊗ Φ)c(1 ⊗ Φ†) as well. So P commutes with every C̃_b (b ≠ b\*).

3. **The commutant 𝔅.** Let 𝔅 be the set of T ∈ L(W\* ⊗ K) whose extension T ⊗ 1 commutes with all C̃_b, b ≠ b\*.
   All of these algebras act trivially on K0. Expanding T in a basis of L(K0) shows 𝔅 = 𝔅_0 ⊗ L(K0), where 𝔅_0 is
   the corresponding commutant inside L(W\* ⊗ K1 ⊗ K3). So every irreducible block of 𝔅 has size divisible by
   k0 := dim K0. Also P ∈ 𝔅.

4. **Embed C_{b\*}.** Let J(c) := (1 ⊗ Φ) c (1 ⊗ Φ†) for c ∈ C_{b\*}. Then J is an injective *-homomorphism into
   P 𝔅 P with J(1) = P. Commutation with each c̃ follows from c̃(1 ⊗ Φ) = (1 ⊗ Φ)c and its adjoint form
   c(1 ⊗ Φ†) = (1 ⊗ Φ†)c̃. So J(C_{b\*}) is a copy of M_{d\*} with unit P, where d\* := dim B_{b\*}. In each block
   M_{m_i} of 𝔅 where P has rank p_i > 0, this forces d\* | p_i.

5. **Complete C_{b\*} to a unital algebra.** Enlarge K0 (Lemma 2) so that d\* | k0; this does not change 𝔅_0. Then
   d\* | m_i, so d\* | m_i − p_i, and there is a unital *-homomorphism θ : M_{d\*} → P^⊥ 𝔅 P^⊥. Define
   α_{b\*}(m) := J(U†(m ⊗ 1)U) + θ(m) and C̃_{b\*} := α_{b\*}(L(B_{b\*})). This is a unital factor in
   𝔅 ⊆ L(W\* ⊗ K) that commutes with all the other C̃_b. Since θ(m)(1 ⊗ Φ) = θ(m)P^⊥P(1 ⊗ Φ) = 0, the key identity
   (1 ⊗ Φ)c = α_{b\*}(m)(1 ⊗ Φ) also holds for b\*.

6. **Assemble Ũ.** The α_b have pairwise commuting images, so they combine into a unital *-homomorphism
   α : L(⊗B_b) → L(W ⊗ K). It is injective because the full matrix algebra is simple. Every unital representation of a
   full matrix algebra is unitarily equivalent to m ↦ m ⊗ 1_{F̃}. So there is a unitary Ũ with
   Ũ†(m ⊗ 1)Ũ = α(m), which gives (ii).

7. **Prove (i).** Put T := Ũ(1 ⊗ Φ)U†. For m ∈ L(B_b), with c = U†(m ⊗ 1)U:
   T(m ⊗ 1) = Ũ(1 ⊗ Φ)cU† = Ũ α_b(m)(1 ⊗ Φ)U† = (m ⊗ 1)T.
   So T commutes with L(⊗B_b) ⊗ 1, which forces T = 1 ⊗ Γ. Γ is an isometry because T is. ∎

**Lemma 4 (peeling).** Let U : Z ⊗ Z′ → B1 ⊗ R′ be unitary with C_1 ⊆ L(Z) ⊗ 1. Then
U = (1_{B1} ⊗ U′)(U_1 ⊗ 1_{Z′}) for unitaries U_1 : Z → B1 ⊗ R1 and U′ : R1 ⊗ Z′ → R′. Suppose another output b of U
has C_b ⊆ L(Z_b ⊗ Z′_b), with Z_b ⊆ Z and Z′_b ⊆ Z′. Then its algebra for U′ lies in L(R1 ⊗ Z′_b); it lies in
L(Z′_b) if Z_b is trivial.

*Proof.* C_1 is a factor in L(Z), so U_1 exists with U_1 C_1 U_1† = L(B1) ⊗ 1. Then U(U_1† ⊗ 1) commutes with
L(B1) ⊗ 1, so it equals 1 ⊗ U′. For b, conjugating C_b by U_1 ⊗ 1 lands in L(B1 ⊗ R1 ⊗ Z′_b). The result commutes
with L(B1) ⊗ 1, because C_b commutes with C_1. ∎

## 2. The zigzag relation (Lorenz–Barrett Fig. 35)

Let G_z on A = {a1, a2, a3}, B = {b1, b2, b3} be the *zigzag* a1 → b3; a2 → b2, b3; a3 → b1, b2, where a → b means
that a may influence b. As a 4 × 4 relation on {A1..A4} × {B1..B4}, G_z♯ is Lorenz–Barrett's Fig. 35. As we read the
figure, its outputs have parental sets (the sets of inputs that may influence them) {1,2,3,4}, {1,3,4}, {1,2,3} and
{3,4}. `scripts/enum44.py` lists it as the class ['34','234','124','1234'].

**Theorem A.** G_z♯ implies causal decompositions, exactly. Every unitary U : A1A2A3E → B1B2B3F with G_U ⊆ G_z♯
is the channel of the circuit below, with connectivity ⊆ G_z♯. All its gates are isometries except the final gate at f.

*Proof.*

**Step 1.** Apply Lemma 3 to U with D = E and:
* O_X = {b1}, X = A3;
* O_Y = {b3}, Y = A1A2;
* b\* = b2, with W\* = A2A3.

This gives Φ : E → K1 K3 K0 and Ũ with C̃_{b1} ⊆ L(A3 K1), C̃_{b3} ⊆ L(A1A2 K3) and
C̃_{b2} ⊆ L(A2A3 K1K3K0).

**Peel b1** (Lemma 4 with Z = A3K1). This gives Ũ_1 : A3K1 → B1 R1 and
U″ : A1 A2 R1 K3 K0 → B2 B3 F̃, in which:
* B3 depends only on A1, A2, K3;
* B2 depends only on A2, R1, K3, K0.

**Step 2.** Apply Lemma 3 to U″ with D = A2K3 and:
* O_X = {b3}, X = A1;
* O_Y = {b2}, Y = R1K0;
* no b\*.

This gives Φ′ : A2K3 → K_L K_R K0′ and Ũ″ with B3 ← A1 K_L and B2 ← R1 K0 K_R.

**Peel both:**
* Ũ_{b3} : A1 K_L → B3 R_L;
* Ũ_{b2} : R1 K0 K_R → B2 R_R;
* a remaining unitary W_f on R_L, R_R, K0′ → F̃′.

**The circuit.**

| Gate | Inputs | Outputs |
|---|---|---|
| e-gate Φ | E | K1 → a3-gate; K3 → a2-gate; K0 → b2-gate |
| a3-gate Ũ_1 | A3, K1 | B1; R1 → b2-gate |
| a2-gate Φ′ | A2, K3 | K_L → b3-gate; K_R → b2-gate; K0′ → f |
| b3-gate Ũ_{b3} | A1, K_L | B3; R_L → f |
| b2-gate Ũ_{b2} | R1, K0, K_R | B2; R_R → f |
| f-gate | everything left | applies W_f, then the channel that inverts the isometry Γ′Γ on its range |

Two identities hold, Ũ″(1 ⊗ Φ′) = (1 ⊗ Γ′)U″ and Ũ(1 ⊗ Φ) = (1 ⊗ Γ)U, so the circuit's channel is exactly U.

**Paths.** Every input reaches f, and E reaches everything; G_z♯ allows both. Among A1–A3 and B1–B3:
* A3 reaches B1 directly, and B2 via R1.
* A2 reaches B3 via K_L, and B2 via K_R.
* A1 reaches only B3.

No other path from A1–A3 to B1–B3 exists. ∎

**Numerical check.** `zigzag_example.py`, `lift_step1_checks.py` and `lift_step2.py` build every map above for one
test unitary. It has qubits A1, A2, A3, E, B1, B2 and a ququart B3, and is built from a GHZ-type Clifford, a
non-Clifford E-controlled unitary and random local unitaries. The six-gate circuit reproduces the channel to 4.4e-14
(difference of Choi matrices, Frobenius norm). The scripts assert this.

## 3. Conjecture 4.13 for |A|, |B| ≤ 3

**Corollary B.** Let M be a spacetime situation with |A| ≤ 3 and |B| ≤ 3. Unless G_M is, up to relabelling, the
"crown" {(a_i, b_j) : i ≠ j} (K_{3,3} minus a perfect matching), we have IC_M ⊆ closure(Real_M). If, in addition, the
causal order of M is a lattice, then IC_M ⊆ Real_M. The crown does not occur as G_M in 1+1-dimensional Minkowski space,
so in 1+1 dimensions Conjecture 4.13 holds, exactly, whenever |A|, |B| ≤ 3.

*Proof.* If |A| ≤ 2 or |B| ≤ 2, then G♯_M has at most 3 inputs or at most 3 outputs, so Thm. 3.18 gives exact causal
decompositions of G♯_M. Cor. 4.23 then gives the claim, and Prop. 4.15 gives the lattice clause (this is the thesis's
proof of Cor. 4.25(a), (b), with exactness kept). Let |A| = |B| = 3. Then G♯_M is a 4 × 4 relation with a
full row (e) and a full column (f).

* Lorenz–Barrett's reduction moves (R1)–(R4) (arXiv:2001.07774, §6) apply to any G with:
  * an output with a single parent,
  * an input with a single child,
  * two equal parental sets, or
  * two equal child sets.

  We apply them to the *constraint* relation G♯_M, not to G_U. For example, if Pa_G(b) = {a}, then every U with
  G_U ⊆ G has C_b ⊆ L(A_a), and Lemma 4 peels b off. Equal parental sets in G let the two outputs be merged. Each move
  rewrites U exactly through a unitary whose constraint relation has one input or one output fewer. After one move,
  one side has at most 3 systems, and Thm. 3.18 (a statement about constraint relations) applies. The moves use only
  inclusions and exact identities, so they work for decompositions into general gates as well.
* `scripts/enum44.py` enumerates all 4 × 4 relations up to permutations of rows and columns. It finds 15 irreducible
  classes (no move applies, and no input or output is isolated), matching Lorenz–Barrett's Figs. 25–39. Exactly four
  have a full row and a full column. With e = the input common to all non-full parental sets, and f = the full output,
  they are the G♯ of the relations G_M below; each figure cited shows the G♯ of the G_M in its row.

  | Class | G_M | Status |
  |---|---|---|
  | #1 | perfect matching a_i → b_{σ(i)} | Lorenz–Barrett Fig. 28, solved there |
  | #3 | a1 → b3; a2 → b2; a3 → b1, b3 | Fig. 25, solved there |
  | #6 | the zigzag | Fig. 35, open there |
  | #8 | the crown | Fig. 34, open there |

* #6 is Theorem A. For #1 and #3 we also have short proofs with Lemmas 2–4.
  * #1: lift E along the three pairwise commuting E-supports.
  * #3: lift E along S_E(C_{b2}) and S_E(C_{b1} ∨ C_{b3}). Peel b2 at the a2-gate and b1 at the a3-gate, then send
    the a3-gate's remainder R1 to the b3-gate.
* Then apply Cor. 4.23. For lattices, use the same argument with exact decompositions together with Prop. 4.15.

**The crown is impossible in 1+1 dimensions.** There the causal order is (u, v) ≤ (u′, v′) iff u ≤ u′ and v ≤ v′.
Suppose p_i ⪯ q_j for all i ≠ j but p_i ⋠ q_i. Each failure p_i ⋠ q_i happens in u or in v, so two indices fail in the
same coordinate, say u_{p1} > u_{q1} and u_{p2} > u_{q2}. Then u_{p1} ≤ u_{q2} < u_{p2} ≤ u_{q1} < u_{p1}, a
contradiction. ∎

## 4. Two more of Lorenz–Barrett's open 4 × 4 relations (Figs. 38, 39)

Lemma 3 allows one constrained further output per lift, and its D can be any input, or any group of wires produced
earlier, not just E. Chaining lifts and peels gives decompositions for two further relations from Lorenz–Barrett's open
list. The parental sets below are as we read their figures, and the classes are matched by `enum44.py`.

In these relations every output is constrained, so there is no output f to collect leftover wires. We take F = C in
the first lift, so Γ : C → F̃ just prepares a fixed unit vector, and later lifts carry F̃ along as part of a
remainder. Every lift and peel is an exact identity, so the whole circuit, before anything is discarded, maps an input
ψ to Uψ ⊗ η, where η is a fixed state of all the leftover wires (remainders R and unused K0-type factors). Each gate can
therefore trace out its own leftover wires; partial traces over different wires commute, so this gives the channel of U
exactly and changes no connectivity. `run4.py` and `run2.py` do this and check the resulting channel.

**Fig. 38**: b1 ← {a3, a4}, b2 ← {a2, a3, a4}, b3 ← {a1, a2}, b4 ← {a1, a2, a4} (`run4.py`, `ex4.py`).
1. Lift D = A4 with O_X = {b1} (X = A3), O_Y = {b4} (Y = A1A2), O_0 = {b3} and b\* = b2 (W\* = A2A3). This gives
   A4 → K1 K4 K0. Peel b1 at the a3-gate: A3K1 → B1 R1.
2. Lift D = A2 with O_X = {b3} (X = A1), O_Y = {b2} (Y = R1K4K0) and b\* = b4 (W\* = A1K4). This gives
   A2 → L3 L2 L0. Peel b3: A1L3 → B3 R3.
3. In what remains, b4 depends only on R3L0 and K4L2, and b2 only on R1K0 and K4L2. Lift D = K4L2, which is fed only by
   a4 and a2, with O_X = {b4} (X = R3L0) and O_Y = {b2} (Y = R1K0). Peel b4 and b2.

The circuit's connectivity is exactly the relation. The test unitary (`ex4.py`, four qubits) is a Clifford unitary
with this causal structure, found by search and dressed with random local unitaries. The circuit reproduces its
channel to 5.6e-12. This is a weak test: Clifford unitaries are already covered by the thesis's Thm. 4.32.

**Fig. 39**: b1 ← {a3, a4}, b2 ← {a2, a4}, b3 ← {a1, a3, a4}, b4 ← {a1, a2, a3} (`run2.py`, `ex2.py`).
1. Lift D = A2 with O_X = {b2} (X = A4), O_Y = {b4} (Y = A1A3) and O_0 = {b1, b3}. This gives A2 → M2 M4 M0.
2. Lift D = A4 with O_X = {b2} (X = M2), O_Y = {b1, b3} (Y = A1A3) and O_0 = {b4}. This gives A4 → K2 K13 K0. Peel b2.
3. Lift D = A3 with O_X = {b1} (X = K13), O_Y = {b4} (Y = A1M4) and b\* = b3 (W\* = A1K13). This gives
   A3 → J1 J4 J0. Peel b1.
4. Lift D = A1J4 with O_X = {b3} (X = R1J0) and O_Y = {b4} (Y = M4). Peel b3 and b4.

The connectivity is exactly the relation. The test unitary (`ex2.py`; A1 a qubit, A2–A4 ququarts) is the product of a
random circuit whose wiring already lies inside the relation, so this checks that the lift sequence reconstructs a
decomposition, not that one exists. The pure-channel residual ‖T − T0(T0†T)/‖T0‖²‖ is 5.9e-14, where T and T0 are the
circuit's and the unitary's Choi vectors; this comparison avoids forming 16384 × 16384 Choi matrices.

**Status.** For Figs. 38 and 39 the lift sequences are the proofs: each step uses only Lemmas 3 and 4, and we checked
each step's hypotheses by hand. The scripts carry out the sequences on one test unitary each, assert the channel and
the connectivity, and check the support hypotheses numerically; neither test unitary is generic. Figs. 36 and 37, the
other two open relations, are not done. (Our attempts on Fig. 37 ended at a triangle-shaped core resembling the crown;
we have not written this up and make no claim about it.)
