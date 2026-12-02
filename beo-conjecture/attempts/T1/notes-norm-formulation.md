# A norm formulation of T1 (our observation, not yet checked by a second reader)

Written 2026-12-02 by Claude (the orchestrating session) after reading both T1 attempts. It restates their missing statement, (★) in Gemini's answer and (b)/(F1) in Claude's, in terms of ordinary objects of C. It needs no ind-objects and no field extensions. Gemini's §5.1 remark that norm maps are morphisms internal to C (noted in `../../03-finite-proof-map.md`) points the same way.

## Definition

Let C be a tensor category over k (char p > 0). For an object W, a monomorphism u : 1 ↪ W and n ≥ 1:
- S_n acts on W^{⊗n} through the symmetry, and u^{⊗n} : 1 → W^{⊗n} is S_n-invariant;
- Tr_n := Σ_{σ ∈ S_n} σ, an endomorphism of W^{⊗n} in C.

Say that **n is a norm degree of C**, written n ∈ N(C), if for some (W, u) the morphism u^{⊗n} factors through the subobject im(Tr_n) ⊂ W^{⊗n}.

The same in terms of vectors: let P(1) ↠ 1 be the projective cover of 1 in Pro C, write p for this map, and set ω_1 := Hom(P(1), −). Then ω_1 is exact, and a morphism 1 → Y is zero iff ω_1 of it is zero. So n ∈ N(C) iff for some (W, u) there is x : P(1) → W^{⊗n} with Tr_n ∘ x = u^{⊗n} ∘ p.

## Claims

**1. N(C) contains 1, …, p−1.** For n < p, Tr_n restricted to invariants is multiplication by n!, which is invertible.

**2. One witness serves any finitely many norm degrees.** Suppose a ∈ N(C) via (W, u), and (W′, u′) is any other pair. Then a ∈ N(C) via (W ⊗ W′, u ⊗ u′).
- P(1) ⊗ P(1) is projective and maps onto 1, so there is δ : P(1) → P(1) ⊗ P(1) with (p ⊗ p) ∘ δ = p.
- Put x′ := (x ⊗ u′^{⊗a} p) ∘ δ. Since u′^{⊗a} is invariant, the diagonal trace gives Tr_a ∘ x′ = (Tr_a x ⊗ u′^{⊗a} p) ∘ δ = (u ⊗ u′)^{⊗a} ∘ p.

**3. N(C) is closed under carry-free addition.** If a, b ∈ N(C) and the binomial coefficient C(a+b, a) is nonzero mod p (no carries in base p, by Lucas), then a + b ∈ N(C).
- Take a common witness (claim 2), and put y := (x_a ⊗ x_b) ∘ δ.
- Then Tr_{S_a × S_b}(y) = u^{⊗(a+b)} ∘ p.
- Hence Tr_{a+b}(y) = C(a+b, a) · u^{⊗(a+b)} ∘ p.

**Consequence.** The least positive integer outside N(C), if one exists, is a power of p. This is the analogue of the m = p^r step in Lemma 4.8 (2610.04096 Lemma 2.3).
- Every n is a carry-free sum of copies of 1, …, p−1 times powers of p.
- So if every p^i with i < r lies in N(C), then every n < p^r does.

**4. T1 at level r ⇒ p^r ∉ N(C). Rigorous, given the identity in step A.4 of the Claude answer.** That identity is Φ_λ(f) = 0 ⇔ Θ_λ(Res_E ω(f^{⊗p^r})) = 0, from the proof of CF26 Prop 5.2.3, and both attempts use it.
- Suppose u^{⊗p^r} is an S_{p^r}-norm in ω(W^{⊗p^r}).
- Then it is an E_r-norm: Tr_S = Tr_E ∘ Σ_{c ∈ E\S} c.
- So the E_r-map k → ω(W^{⊗p^r}) factors through the free module kE_r.
- Θ_λ kills projective modules (2610.04096 Lemma 4.6), so Θ_λ kills this map, and Φ_λ(u) = 0 for every λ.

**5. p^r ∉ N(C) ⇒ (★) at n = p^r.** Suppose M_{p^r} = ω(I(1)^{⊗p^r}) were projective.
- Then its invariant vector would be a norm, because projective modules of any dimension have vanishing Tate H^0.
- That norm would come from a finite Z ⊂ I(1), so p^r ∈ N(C) via (Z, u_Z).

**Together with (★) ⇒ T1.** This is Gemini's Theorem C(2), accepted by the cross-referee for C with finitely many simples, p > 2 and any algebraically closed k. It is conditional on Remark 4.4 over field extensions, base change, and BIKP Thm 5.3; Claude's Theorem C gives the same for uncountable k. Together they give:

> T1 ⇔ N(C) is not all of ℕ_{≥1} ⇔ for some r, no u^{⊗p^r} (u : 1 ↪ W, W ∈ C) factors through the image of the symmetrizer on W^{⊗p^r}.

"⇒" is unconditional (claim 4).

For r = 1 this should be the known criterion: C is Frobenius exact iff Fr_+(u) ≠ 0 for every nonzero u : 1 → X (CEO23 Prop 3.4(4)). **Not checked**: that p ∉ N(C) matches Fr_+(u) ≠ 0 exactly.

## Why it might help, and why it does not finish anything

- **It removes ind-objects and generic points from the statement.** Failure of T1 means that for every r there is a witness (W_r, u_r) with u_r^{⊗p^r} a norm. In Ver_{p^∞}, which is not finitely generated and has infinitely many simples, the projective covers of 1 in Ver_{p^{r+1}} should serve as witnesses (not checked). T1 says that finite generation plus finitely many simples rule out such a tower of witnesses.
- **The obstruction is the same one both attempts hit.** Nothing bounds the size of W_r. The counting bound in the Claude answer (§6.2) has the same shape: a witness for n forces FPdim(W) ≳ √(n/e), which is no contradiction.
- **Possible next angle.** With finitely many simples, find an invariant of the witnesses that is bounded (FPdim field, Ext-quiver, Loewy length of the part of I(1) the witness occupies) and that must grow with r.
