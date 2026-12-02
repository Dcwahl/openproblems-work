# A norm formulation of T1 (our observation; refereed once, by Gemini)

Written 2026-12-02 by Claude (the orchestrating session) after reading both T1 attempts. It restates their missing statement, (★) in Gemini's answer and (b)/(F1) in Claude's, in terms of ordinary objects of C. It needs no ind-objects and no field extensions. Gemini's §5.1 remark that norm maps are morphisms internal to C (noted in `../../03-finite-proof-map.md`) points the same way.

**Review.** Gemini 4 Neon refereed this note (`xreview/gemini-on-norm/review.md`; the version it read is `xreview/gemini-on-norm/note-under-review.md`). It found one gap (the proof of Claim 2), one wrong side remark (the counting bound), and settled the r = 1 question. This version applies its fixes, marked ⟳. Nothing here is checked by a person.

## Definition

Let C be a tensor category over k (char p > 0). For an object W, a monomorphism u : 1 ↪ W and n ≥ 1:
- S_n acts on W^{⊗n} through the symmetry, and u^{⊗n} : 1 → W^{⊗n} is S_n-invariant;
- Tr_n := Σ_{σ ∈ S_n} σ, an endomorphism of W^{⊗n} in C.

Say that **n is a norm degree of C**, written n ∈ N(C), if for some (W, u) the morphism u^{⊗n} factors through the subobject im(Tr_n) ⊂ W^{⊗n}.

The same in terms of vectors: let P(1) ↠ 1 be the projective cover of 1 in Pro C, write p for this map, and set ω_1 := Hom(P(1), −). Then ω_1 is exact, and a morphism 1 → Y is zero iff ω_1 of it is zero. So n ∈ N(C) iff for some (W, u) there is x : P(1) → W^{⊗n} with Tr_n ∘ x = u^{⊗n} ∘ p. (Referee: CORRECT.)

## Claims

**1. N(C) contains 1, …, p−1.** For n < p, Tr_n restricted to invariants is multiplication by n!, which is invertible. (CORRECT.)

**2. One witness serves any finitely many norm degrees.** Suppose a ∈ N(C) via (W, u), and (W′, u′) is any other pair. Then a ∈ N(C) via (W ⊗ W′, u ⊗ u′).

⟳ Proof (the referee's finite version; our first proof lifted along the wrong map):
- Since u′^{⊗a} is S_a-invariant, the map τ ∘ (id ⊗ u′^{⊗a}) : W^{⊗a} → (W ⊗ W′)^{⊗a} is S_a-equivariant, where τ is the shuffle isomorphism.
- So it carries im(Tr_a) on W^{⊗a} into im(Tr_a) on (W ⊗ W′)^{⊗a}.
- Composing with u^{⊗a} shows that (u ⊗ u′)^{⊗a} factors through im(Tr_a).

A lift δ : P(1) → P(1) ⊗ P(1) with (p ⊗ p) ∘ δ = p also exists, because P(1) is projective and p ⊗ p is an epimorphism. It is used in Claim 3.

**3. N(C) is closed under carry-free addition.** If a, b ∈ N(C) and the binomial coefficient C(a+b, a) is nonzero mod p (no carries in base p, by Lucas), then a + b ∈ N(C). (CORRECT.)
- Take a common witness (claim 2), and put y := (x_a ⊗ x_b) ∘ δ.
- Then Tr_{S_a × S_b}(y) = u^{⊗(a+b)} ∘ p.
- Hence Tr_{a+b}(y) = C(a+b, a) · u^{⊗(a+b)} ∘ p.

**Consequence.** The least positive integer outside N(C), if one exists, is a power of p. This is the analogue of the m = p^r step in Lemma 4.8 (2610.04096 Lemma 2.3). (CORRECT.)
- Every n is a carry-free sum of copies of 1, …, p−1 times powers of p.
- So if every p^i with i < r lies in N(C), then every n < p^r does.

**4. T1 at level r ⇒ p^r ∉ N(C).** Unconditional, given the identity in step A.4 of the Claude answer: Φ_λ(f) = 0 ⇔ Θ_λ(Res_E ω(f^{⊗p^r})) = 0, from the proof of CF26 Prop 5.2.3, which both attempts use. (CORRECT.)
- Suppose u^{⊗p^r} is an S_{p^r}-norm in ω(W^{⊗p^r}).
- Then it is an E_r-norm: Tr_S = Tr_E ∘ Σ_{c ∈ E\S} c.
- So the E_r-map k → ω(W^{⊗p^r}) factors through the free module kE_r.
- Θ_λ kills projective modules (2610.04096 Lemma 4.6), so Θ_λ kills this map, and Φ_λ(u) = 0 for every λ.

**5. p^r ∉ N(C) ⇒ (★) at n = p^r.** Unconditional. Suppose M_{p^r} = ω(I(1)^{⊗p^r}) were projective. (CORRECT.)
- Then its invariant vector would be a norm, because projective modules of any dimension have vanishing Tate H^0.
- That norm would come from a finite Z ⊂ I(1), so p^r ∈ N(C) via (Z, u_Z).

**Together with (★) ⇒ T1.** This is Gemini's Theorem C(2), accepted by the cross-referee for C with finitely many simples, p > 2 and any algebraically closed k.

⟳ Its conditions, in full:
1. Chouinard's theorem for arbitrary kS_m-modules.
2. BIKP arXiv:1510.06773 Thm 5.3 (Dade's lemma for infinite-dimensional modules).
3. π-point equivalence (invariance modulo J(KE_r)²).
4. Base change C_K, and the fact that Φ_ν commutes with − ⊗_k K.
5. 2610.04096 Remark 4.4 over K. That paper asserts it without proof, and it relies on EO21 Cor 9.5 without projectives.

Claude's Theorem C gives (★) ⇒ T1 for uncountable k. It needs finite generation, but not Remark 4.4. Together they give:

> T1 ⇔ N(C) is not all of ℕ_{≥1} ⇔ for some r ≥ 1, no u^{⊗p^r} (u : 1 ↪ W, W ∈ C) factors through the image of the symmetrizer on W^{⊗p^r}.

The referee's verdict on this display is GAP before the Claim 2 fix, and valid after it. The parts T1 ⇒ (some p^r ∉ N(C)) ⇒ (★) are unconditional; "⇐" carries the five conditions above.

⟳ **r = 1.** The referee checked this case against CEO23 Prop 3.4(4), which says that C is Frobenius exact iff Fr_+(u) ≠ 0 for every nonzero u : 1 → X.
- **Category level: true for every p > 0.** p ∉ N(C) ⇔ C is Frobenius exact.
  - One direction: im(Tr_p) ⊆ ker(W^{⊗p} → (W^{⊗p})_{S_p}).
  - The other direction: if Fr_+(u) = 0, then (W^{⊗(p−1)}, u^{⊗(p−1)}) is a norm witness for p. The proof is in the review, §2, item 7. It uses a p-cycle and Wilson's theorem.
- **Object by object: false for p ≥ 3.** The two conditions differ for a single u. The referee gives a counterexample in Ver_9: W = rad(T_4), with Fr_+(u) = 0 but u^{⊗3} not a norm. Not yet checked by us.

So for r = 1 our condition is a known criterion, in a slightly different form. The general-r set N(C), and its carry-free closure, do not appear in the four papers the referee had. It could not rule out recent papers it did not have, such as Coulembier [Cou26a–c].

## Why it might help, and why it does not finish anything

- **It removes ind-objects and generic points from the statement.** Failure of T1 means that for every r there is a witness (W_r, u_r) with u_r^{⊗p^r} a norm.
  - ⟳ In Ver_{p^∞}, which is not finitely generated and has infinitely many simples, the projective cover of 1 in Ver_{p^{r+1}} is such a witness. The referee checked this (CORRECT).
  - T1 says that finite generation plus finitely many simples rule out such a tower of witnesses.
- **The obstruction is the same one both attempts hit.** Nothing bounds the size of W_r.
  - ⟳ Our earlier remark that "a witness for n forces FPdim(W) ≳ √(n/e)" misread Claude §6.2. That bound is for a witness of a much larger n′. A witness for n only forces the projective cover of the trivial kS_n-module to be a summand of ω_1(W^{⊗n}).
  - The referee: moderate growth of a single object rules out one uniform witness, but nothing here shows that some invariant of (W_r, u_r) stays bounded while having to grow with r.
- **Possible next angle.** With finitely many simples, find an invariant of the witnesses that is bounded (FPdim field, Ext-quiver, Loewy length of the part of I(1) the witness occupies) and that must grow with r.
