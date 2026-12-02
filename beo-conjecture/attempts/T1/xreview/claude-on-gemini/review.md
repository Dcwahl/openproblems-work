# Cross-review: Claude refereeing Gemini's T1 attempt

- Under review: `../../gemini/answer.md` (Gemini 4 Neon).
- Referee: Claude (Opus 5.5), 2026-12-02. Not checked by a person.
- Sources:
  - `../../refs/*.txt`, quoted by line number. 2610 = 2610.04096; CF26 = 2405.19506; CEO23 = 2107.02372; CEO24 = 2306.09745.
  - One outside paper: Benson–Iyengar–Krause–Pevtsova, *Stratification for module categories of finite group schemes* (BIKP, arXiv:1510.06773). I used the copy already in `../../claude/downloads/bikp/paper.pdf`, read by crude text extraction into my scratchpad. Nothing new was downloaded.
- Steps 11–15 (Theorem A) were not checked, as the brief asks.
- I also ran one numerical check (§2.3), with a throwaway script in my scratchpad.

## 1. Verdict table

| # | Item | Verdict | One-line reason |
|---|---|---|---|
| 1 | Step 1, independence of ω | CORRECT | CF26 Lemma 3.1.2(3) gives ω₂ ≅ N □_C ω₁(−) with N injective. N is a summand of N⊗C, naturally, so the summand is S_n-equivariant. N may be infinite-dimensional; the argument copes with that. |
| 2 | Step 2, I⊗X injective | CORRECT | −⊗X^∨ is an exact left adjoint of −⊗X on Ind C, and a right adjoint of an exact functor preserves injectives. |
| 3 | Step 4, Claim 4.1 | CORRECT (small presentational gaps) | Checked against 2610 §3 (lines 303–771). The filtered-complement construction and the replacement for Nakayama both work. (iii) is right for every M, finite-dimensional or not. It agrees with Lemma 4.6 because c_{r−1} ≡ γ⁻¹u_{λ̄} mod J². A numerical test on 146 modules agrees. |
| 4 | Step 5, Claim 5.1 | CORRECT | T_l is injective as a right C^{⊗l}-comodule. The splitting is natural in the C^{⊗l}-comodule, hence G₁×…×G_l-equivariant. |
| 5 | Step 6, Proposition B | CORRECT | One non-zero projective forces I(1) to be a finite-length projective object of C. Step 3 is not needed: CF26 Lemma 2.2.2 or Prop 5.2.4 suffices. |
| 6 | Steps 7–8 (marked UNSURE) | GAP, fixable; the argument is sound | Step 7's outside inputs are true (checked in BIKP). Step 8's descent works, and it works for countable k. Step 8.4/8.5's base-change claim is asserted, not proved, but Claims 3.1 + 4.1(iii) prove it. Still conditional on Remark 4.4 over K and on base change of C to K. |
| 7 | Step 9, Proposition D | CORRECT (conditional on Remark 4.4, as Gemini says) | CEO24 Thm 5.2.1 and Def 3.2.1 say what is used. "Incompressible ⇒ finite" implies T1 without Remark 4.4. The converse needs Remark 4.4 and the standard fact that a tensor subcategory of a finite tensor category is finite. |
| 8a | Step 10.1, sd(I(1)) = ∞ in Rep G_a | CORRECT | Faithfulness on x₁x₂²⋯xₙⁿ. sd(k[x]/x^{p^k}) = p^k, because kS_n ↪ End_k(V^{⊗n}) iff n ≤ dim V. |
| 8b | Step 10.2, Ver_{p^∞}: M_n projective ∀n | CORRECT (p > 2), argument needs repair | The cited "Cor 4.9 + Thm 4.1" must be the minimal-m mechanism of Lemma 4.8 / proof of Cor 4.9. Two facts are also needed: I(1) = ∪_r P_r(1), and a directed union of projective kS_n-modules is projective. |
| 8c | Step 10.3, Ver_9 ⊠ Rep C_3 example | CANNOT CHECK | Needs explicit computations in Ver_9 that I did not do; "L_4" is not defined in the answer or refs. The lesson (Φ(Q) ≠ 0 does not give Φ(ι_Q) ≠ 0) is right and matches Claude's Theorem A. |
| 8d | Step 10.3, C_{p²} socle example | CORRECT | Checked by hand: Res_{C_p} J_{p²−1} = J_p^{⊕(p−1)} ⊕ J_{p−1}, and the socle lies in a free J_p summand. |
| 8e | Step 10.3, Rep G_a chain J_n | CORRECT, but weaker than it reads | The J_n are tensor ideals, strictly decreasing, with ∩J_n = 0. They are not kernels of Φ_λ's (those are all 0 in Rep G_a), so this does not refute Claude's Theorem B. |
| 9 | Sanity checks (§4 of the answer) | CORRECT, one overclaim | Rep G_a, finite group schemes and Ver_{p²} ⊠ Rep G_a all check out. "The F_{p²}-point λ" in check 3 rests on 2610 Remark 4.10, which is stated there without proof. |

**Bottom line.** I found no WRONG step in Steps 1–10. The first-pass review called Theorem C(2) open; I disagree. With Remark 4.4 granted (the T1 brief grants it), plus base change of tensor categories to K and the outside results in BIKP, Theorem C(2) holds: under finitely many simples and p > 2, **T1 ⇔ (★)**. Gemini's descent in Step 8 also closes the "countable k" gap (F2) that the Claude attempt left open (§4).

## 2. Item-by-item accounts

### 2.1 Step 1 (CORRECT)

- CF26 Lemma 3.1.2(3) (lines 360–381): (C₂, C₁)-bicomodules that are injective as right comodules ↔ exact k-linear functors Comod_{C₁} → Comod^∞_{C₂}. With C₂ = k this gives ω₂ ≅ N □_C ω₁(−), with N an injective right C-comodule.
- N is usually infinite-dimensional (for ω₂ = ω₁, N = C). So "ω₁(I^{⊗n})^{⊕ dim_k N}" is an infinite direct sum. That is harmless: direct sums of projective kS_n-modules are projective.
- The coaction N → N⊗C splits as right comodules because N is injective. Applying − □_C V gives maps natural in V. The S_n-action on ω₁(I^{⊗n}) is by comodule maps, so the summand is S_n-equivariant.
- − □_C V commutes with filtered colimits, so the extension to Ind C is fine.
- The "canonical" ω(X) = Hom_{Ind C}(X^∨, I_tot) is exact and faithful with dim ω(X) = ℓ(X), as claimed. On Ind C it must be defined as the colimit extension; X^∨ makes no sense for ind-objects. Gemini says this.

### 2.2 Step 2 (CORRECT)

- The chain of isomorphisms is right: compactness of M_α and of M_α ⊗ X^∨, plus rigidity of X.
- In short: −⊗X^∨ ⊣ −⊗X on Ind C, and the left adjoint is exact. Claude's A.3 uses the same fact.

### 2.3 Step 4, Claim 4.1 (CORRECT; the main item)

**Where 2610 §3 uses finite dimension.** Everything in §3 is stated for finite-dimensional modules: "let A_r-mod denote its category of finite-dimensional modules" (line 384). I read lines 303–771. Finite dimension enters in exactly four places:

- (a) filtered complements in the proof of Lemma 3.13 (line 625);
- (b) a filtered retraction in the proof of Prop 3.14 (line 663);
- (c) "A dimension count … Hence, by Nakayama's lemma" in Prop 3.15 (line 701);
- (d) multiplicities "⊕ dim H_X(a)" in Thm 3.18 and Thm 3.21 (lines 720, 765).

Lemma 3.2 through Lemma 3.12 are identities among polynomials and operators. I checked each one, including Lemma 3.7, where Hom_k(M, A⊗B⊗J_j) = Hom_k(M, A⊗B)⊗J_j needs only dim J_j < ∞. Gemini's claim that they "use no finite-dimensionality" is right.

**(a), (b) Filtered complement.** Gemini builds V′ by downward induction: V′_i = V′_{i+1} ⊕ U_i, with U_i a complement of (F_iV ∩ W) ⊕ V′_{i+1} in F_iV.
- The sum is direct, because (F_iV ∩ W) ∩ V′_{i+1} ⊂ F_{i+1}V ∩ W ∩ V′_{i+1} = 0.
- One more check is needed, and it holds: V′_i ∩ F_{i+1}V = V′_{i+1}. If u + v′ ∈ F_{i+1}V with u ∈ U_i, then u ∈ (F_{i+1}V ∩ W) ⊕ V′_{i+1}, so u = 0.
- Hence F_iV = (F_iV ∩ W) ⊕ (F_iV ∩ V′). This is exactly what Lemma 3.13 needs for ∂t and t∂ to be filtered. The same construction gives the filtered retraction in Prop 3.14, provided B_j carries the subspace filtration from Y/im(d^j); that is how the paper reads too.
- The filtrations are finite because F_{p^{r−1}} = 0 by Definition 3.11.

**(c) Prop 3.15 without Nakayama.** I checked each step.
- F̄ commutes with d = z_{r−1}: mod 𝔪 the operator R̄_Y vanishes (line 609).
- Each B_j(F̄) is an isomorphism: it is filtered by a finite filtration with identity associated graded.
- Hence W_j(Y) → W_j(Z) is an isomorphism, because W_{p+1} = 0.
- Injectivity: the "maximal k with d^k y ≠ 0" argument is correct.
- Surjectivity by induction on m: d^{m−1}z ∈ W_m(Z) = F̄(W_m(Y)), and W_m(Y) ⊂ im d^{m−1}, so d^{m−1}z = F̄(d^{m−1}y) and z − F̄(y) ∈ ker d^{m−1}. Correct.
- 𝔪 = (z₀,…,z_{r−2}) ⊂ A_{r−1} has 𝔪^{(r−1)(p−1)+1} = 0, so F is onto. A⊗Z is free, so the sequence splits. Reducing mod 𝔪 gives ker F = 𝔪 ker F = 0. Correct.

**(d) Multiplicities.** Replace "⊕ dim H" by H ⊗ −. The induction of Thm 3.18 (line 722) goes through because ⊗ commutes with arbitrary direct sums. The base case r = 1 is the Jordan decomposition of an arbitrary k[z]/z^p-module. Gemini's Prop 3.15 argument with A = k gives it, or use Prüfer–Baer. Gemini writes H_M(a) ⊗ (…) but does not spell out the base case. This is a cosmetic gap only.

**Part (2).**
- (i)⇒(ii), contrapositive. Projective over the local algebra kE_r means free. Θ_λ(kE_r) = 0, because the trivial subgroup is non-transitive (V-functor property, 2610 §2.2.3). Monoidality of Ind Θ_λ and Θ_λ(St) ≠ 0 then give Θ_λ(M) = 0. Correct.
- (ii)⇒(i). Use part (1). St⊗L(a) is a tilting module (Thm 3.21; [CF25, Lemma 3.1.6] as quoted on line 770). The indecomposable tilting T_j with j < p^r−1 survives in Tilt SL₂/I_r ↪ Ver_{p^r}, so Θ_λ(T_j) ≠ 0. These T_j are exactly the non-projective ones (2610 Lemma 4.6 proof, lines 887–891, citing CF26 Thm 5.3.5(1)). Correct.
- (ii)⇔(iii). Both sub-cases are right.
  - If a_{r−1} = p−1, then St_{r−1} ⊗ L(p−1)^{(r−1)} = L(p^r−1) is a tensor factor. It is projective by the same CF26 Thm 5.3.5(1).
  - If a_{r−1} ≤ p−2, the highest weight is ≤ p^r−2, so the module is non-projective.
  - The reduction "H_M(a) = 0 for all a with a_{r−1} < p−1 ⇔ B_j(c_{r−1}|M) = 0 for j < p ⇔ M free over k[c_{r−1}]/(c_{r−1}^p)" is right. A non-zero k[d]/d^p-module has some B_j ≠ 0, since ker d = W₁ ⊃ … ⊃ W_{p+1} = 0. Gemini does not even need the structure theorem here.

**Is (iii) right for finite-dimensional M? Yes.**
- Lemma 4.6 (lines 881–891) says St_{r−1} ⊗ M is non-projective ⇔ λ̄ ∈ supp M. The bar is lost in the extraction. That it is λ̄ follows from the proof of Cor 4.9 (lines 929–933), which uses Lemma 2.2.
- Gemini's (iii) says ⇔ M is not free over k[c_{r−1}].
- These agree. From Lemma 3.19(a), φ_λ(X_j) ≡ Σ_l λ_j^{p^l} z_l mod 𝔪². The relations Σ_j λ̄_j λ_j^{p^l} = 0 (l ≤ r−2) then give c_{r−1} ≡ γ⁻¹ Σ_j λ̄_j X_j mod J², with γ = Σ_j λ̄_j λ_j^{p^{r−1}} ≠ 0. I redid this computation; it is Gemini's Step 7 formula.
- Freeness over k[u] depends only on the linear part of u (Carlson for finite-dimensional modules; BIKP Example 1.6 in π-point language). So (iii) ⇔ λ̄ ∈ supp M.
- Numerical check: p = 3, r = 2, k ⊃ F₉ = F₃[i], λ = [1 : i].
  - I computed c₁ = φ_λ⁻¹(z₁) exactly. Its linear part equals γ⁻¹λ̄.
  - I tested 146 finite-dimensional kE₂-modules: all L(n) restricted along ι_μ for n ≤ 7 and every μ ∈ P¹(F₉), 60 random cyclic submodules of kE₂, and tensor products of these.
  - In every case three conditions agreed: (ii) St⊗M non-projective; (iii) M non-free over k[c₁]; λ̄ ∈ supp M. 71 modules satisfy them and 75 do not; there were 0 mismatches.

Gemini's proof therefore also re-derives Lemma 4.6's (1)⇔(2), given the J²-invariance.

### 2.4 Step 5, Claim 5.1 (CORRECT)

- **The bicomodule exists.** CEO23 §2.5 (lines 263–275) says multifunctors (Ind C)^{×l} → Ind C that are continuous in each variable correspond to (C, C^{⊗l})-bicomodules B, via B □_{C^{⊗l}} (M₁ ⊠ ⋯ ⊠ M_l). So T_l exists. CF26 eq. (3.4) (line 534) is the case l = 2.
- **T_l is injective.** CF26 Lemma 3.1.2(2) (line 362) is stated for two coalgebras, so "iterating" it needs a word. Either route works:
  - The proof of 3.1.2(2) uses only that the simple C₁⊗⋯⊗C_l-comodules are external tensor products (k algebraically closed). It therefore extends verbatim to l factors.
  - Alternatively, T₃ = T □_{C⊗C} (T ⊗ C) is the composite of two coflat bicomodules, so it is coflat, hence injective by 3.1.2(1). Induct on l.
- **The splitting is equivariant.** ρ : T_l → T_l ⊗ C^{⊗l} splits as right C^{⊗l}-comodules. The left C-coaction is not preserved, but it is not needed. Apply − □_{C^{⊗l}} N with N = ω(X₁)⊗⋯⊗ω(X_l). The maps obtained are natural in the C^{⊗l}-comodule N, and G₁×⋯×G_l acts on N by comodule automorphisms. So the splitting is equivariant.
- The identification of the Young-subgroup action on ω(I^{⊗m}) with the product of braiding actions on the factors I^{⊗κ_i} is symmetric-monoidal coherence. Correct.
- Gemini's version gives a summand, not a decomposition. Claude's C.2 gives a decomposition through ω₀ = ⊕Hom(−, I(L))*. Either suffices.

### 2.5 Step 6, Proposition B (CORRECT)

**Does one non-zero projective force I(1) to be a finite-length projective? Yes.** Gemini's first sentence of Step 6 is garbled. A clean argument:
- CF26 §2.1.4 (lines 168–169): "the existence of one (non-zero) projective object implies that C has enough projective objects; and projective objects are injective."
- So 1 embeds into an injective E of finite length, for example via coev : 1 ↪ P ⊗ P^∨.
- E is injective in Ind C as well. An object of C that is injective in C has Ext¹_{Ind C}(S, E) = Ext¹_C(S, E) = 0 for all simple S. For comodules this criterion implies injectivity: if E ≠ E(E), a simple S ⊂ E(E)/E gives a non-split extension.
- I(1) is a summand of E. So I(1) ∈ C, and it is projective as a summand of a projective.
- The first-pass review's argument (P^∨ injective and projective as a summand of P ⊗ P^∨ ⊗ P^∨) is also correct.

**The moderate-growth step.**
- CEO23 Def 4.1(3) (line 462) defines sd. CEO23 Cor 4.11, (1)⇔(3) (lines 623–627), says sd(X) < ∞ for all X in a moderate-growth category. Prop A.1 (line 1533) is as used.
- The invariant vector, "P₀(n) is a summand" (kS_n is self-injective) and the factorization through End_C(Q^{⊗n}) → End_C(Q^{⊗n′}) → End_k(M_{n′}) all hold for an arbitrary faithful exact ω. I agree with the first-pass review that 2610 Lemma 4.8 does not need a projective generator.
- Everything after that is as in Lemma 4.8 / Cor 4.9: Step 5, Chouinard, Lemmas 2.3, 2.4, 2.2, 4.6. All modules are finite-dimensional because Q ∈ C.

**Does the last step need Step 3? No.**
- C has (P) in CF26's sense, so CF26 Lemma 2.2.2 (line 202) applies. Exactness follows from Φ(Q) ≠ 0 for the projective Q = I(1).
- Φ(Q) ≠ 0 follows from Θ_λ(ω(Q^{⊗p^r})) ≠ 0, through the commutative diagram in the proof of CF26 Prop 5.2.3 (lines 1005–1015).
- Equivalently, use Prop 5.2.4 (line 1020) with ω = ⊕_P Hom(P, −) (Remark 3.4.3, line 611). Θ is additive, so some P has Θ(Hom(P, Q^{⊗p^r})) ≠ 0. Step 3 is a valid alternative but not needed.

**Two nits.**
- Gemini calls "has a non-zero projective" "property (P)". CF26's (P) (lines 176–177) is the weaker "union of tensor subcategories with projectives".
- Prop B is stated for all p > 0. I see nothing in Steps 5/6 or 2610 §2, §4.2 that needs p > 2, so that is fine.

### 2.6 Steps 7–8 (GAP, fixable; I could not find a failure point)

The brief asks for the precise point where they fail. I looked for one and did not find it. The argument goes through once the following are supplied.

**Step 7.2, Chouinard for arbitrary modules.** True. BIKP's introduction states it for arbitrary G-modules ("a G-module is projective if and only if its restriction to all elementary abelian subgroups of G is projective"; reference [20] = Chouinard, JPAA 7, 1976).

**Step 7.3, the outside inputs.** These are the UNSURE items. I checked them in BIKP's text:
- *Detection (Dade's lemma for infinite modules).* BIKP Theorem 5.3: "Any G-module M with π-supp_G(M) = ∅ is projective." BIKP says the earlier proof in Friedlander–Pevtsova (Duke 2007, Thm 5.3) had a flaw (their Remark 5.4) and re-proves it. For finite groups, BIKP's introduction credits the infinite-module Dade lemma to Benson–Carlson–Rickard. **Fix:** cite BIKP Thm 5.3 rather than FP07. I could not confirm whether BCR 1995 or BCR II (1996) is the right BCR reference.
- *Linear representatives.* BIKP Example 1.6 (citing Friedlander–Pevtsova 2005, Prop 2.2). For E elementary abelian, a map K[t]/t^p → KE is a π-point iff α(t) has a non-zero linear part. Two π-points are equivalent iff their linear parts are proportional.
- *Invariance under equivalence for infinite M.* BIKP Def 1.8: π-supp of an arbitrary G-module is "well defined on the equivalence classes of π-points; see [11, Theorem 3.1]" (= BIKP, *Stratification and π-cosupport: finite groups*, Math. Z.).
- Together these give exactly what Gemini uses:
  - M non-projective ⇒ there are K and μ with M_K non-free over K[u_μ];
  - non-freeness over K[c_{r−1}] equals non-freeness over K[γ⁻¹u_{λ̄}], since c_{r−1} is flat with that linear part (A_r is free over k[z_{r−1}]).
- **Small gap in the hyperplane step.** For ν ∈ P_H(K), u_ν is generally *not* in KH. It is only congruent mod J² to an element w of J(KH). The step needs the same π-point equivalence: BIKP Remark 1.5(3) plus Example 1.6, with KH free over K[w]. Gemini's sentence "free over KH and hence free over K[Σν_jX_j]" skips this. It is covered by the inputs above.
- The transcendence-degree bookkeeping is fine but unnecessary: any field K′ from BIKP can be replaced by its algebraic closure, because freeness over K[t]/t^p is ker t = im t^{p−1}, which commutes with field extension.

**Step 7.4–7.5.** Claim 4.1 over K, and Claim 3.1 for C_K with I_K = I ⊗ K. I_K is a summand of the cofree I ⊗ C_K, hence injective. Correct, given base change.

**Base change (not proved in the answer).** C_K := Comod_{C⊗K} with the base-changed copseudo-Hopf structure should be a pretannakian category over K. Its simples are the L_i ⊗ K (Step 8.1's coradical argument is right). Θ_λ and Φ_λ should exist over K. This is standard for perfect k (CF26 §3.3.1, line 532, points to [CEOP §6] for rigidity), but it is not proved in `refs/`. Claude's attempt flags the same input as (BB4).

**Step 8.2, Remark 4.4 over K.**
- 2610 Remark 4.4 (lines 855–858) says Theorem 4.1(1) holds for pretannakian categories with finitely many simples, p > 2. The T1 brief grants it. It is applied to C_K over the algebraically closed K, with V = Ver_{p^r}(K). V has the Frobenius-twisted autoequivalence (2610 proof of Thm 4.7, citing BEO23 §4.9 / CF26 Remark 2.3.8).
- Gemini also checked that Lemma 4.3 survives without projectives, by replacing Hom(P, −) with η(Y) = Hom(Y, I(V_max))*. I agree that this works for the dimension count on lines 822–826. It needs the commutative square of CF26 Prop 5.2.3's proof for the exact, non-monoidal functor η. That proof (lines 1005–1015) uses only an exact faithful ω, and η is exact, so it applies.
- The remaining input, C_ex Serre for p > 2 without projectives ([EO21, Cor 9.5], line 846), is part of what Remark 4.4 asserts. I did not check it.
- The product functor Ver_p ⊠ Ver_{p^r} → Ver_{p^r} exists, as in the proof of Thm 4.7 (lines 933–941).

**Step 8.3–8.5, the descent.** This is the key new idea, and it is correct.
- Ver_{p^r}(k) is finite, so 2610 Cor 4.9 gives s and ν ∈ P^{s−1}_f(**k**) with Ver_{p^r}(k) Φ_ν-exact.
- Then C_K → Ver_{p^r}(K) together with CF26 Lemma 4.1.3(1) (line 659) over K make C_K Φ_ν-exact.
- Finally descend from C_K to C. ν is k-rational, so nothing about K-points remains.
- **The gap.** Steps 8.4 and 8.5 rely on "Φ_ν commutes with base change", justified only by a pointer to "the explicit formula" (CF26 Conj 5.4.2(3), Thm 5.4.3 + 2610 Thm 3.21). That pointer is not a proof.
- **Fix, using Gemini's own claims.** For ν ∈ P^{s−1}_f(k), Claims 3.1 and 4.1(2)(iii) give:
  - C is Φ_ν-exact ⇔ M_{p^s} is not free over k[c_{s−1,ν}];
  - C_K is Φ_ν-exact ⇔ M_{p^s} ⊗ K is not free over K[c_{s−1,ν}], with ω_K(I_K^{⊗p^s}) = M_{p^s} ⊗ K and c_{s−1,ν} ∈ kE_s.
  - Freeness is ker c = im c^{p−1}, which ⊗_k K preserves and reflects.
  - So C is Φ_ν-exact ⇔ C_K is Φ_ν-exact. The same argument gives Step 8.4 (Ver_{p^r}(k) ⇒ Ver_{p^r}(K)).
- Note that r changes to s. That is fine for T1, which asks only for some (r, λ).

**Conclusion on item 6.** Theorem C(2) holds, given:
- (i) Remark 4.4 over K (granted by the T1 brief);
- (ii) base change of pretannakian categories and of Θ_λ to K;
- (iii) BIKP Thm 5.3, Example 1.6 and Def 1.8 (checked as statements in BIKP; not re-proved).

No finite generation is used. Hence: **for p > 2 and C with finitely many simples, T1 ⇔ (★).**

### 2.7 Step 9, Proposition D (CORRECT, conditional on Remark 4.4)

- CEO24 Thm 5.2.1 (line 723): "Every pretannakian category of moderate growth C admits a surjective tensor functor to an incompressible category (of moderate growth)." CEO24 Def 3.2.1(1) (line 408): incompressible means every tensor functor out of it is injective (an embedding; abstract, lines 3–5).
- Step 9.3 is correct. Every simple of D is a composition factor of some F(L_i), so D has finitely many simples. D is generated by F(X).
- "Every such incompressible D is finite ⇒ T1": Cor 4.9 for D, then CF26 Lemma 4.1.3(1). This direction needs neither Remark 4.4 nor p > 2.
- "T1 ⇒ every such D is finite": T1 for D, Remark 4.4, the product functor to Ver_{p^n}, incompressibility. So D is a tensor subcategory of Ver_{p^n}. That D is then finite is a standard fact (EGNO §6.3) that is not in `refs/` and that Gemini does not state.
- This is the finitely-many-simples case of 2610 Prop 4.16(3) (lines 1052–1062). Claude's §6.3 has the same equivalence.

### 2.8 Step 10

**8a. sd in Rep G_a.**
- x₁x₂²⋯xₙⁿ has trivial stabiliser, so Σc_σσ ↦ Σc_σ σ(x₁⋯xₙⁿ) is injective into End_k. The S_n-action is by G_a-maps, so it is injective into End_{G_a} too.
- For G_{a(k)}: I(1) = k[x]/x^{p^k} has dimension p^k, and sd = dim, by the classical fact above.

**8b. Ver_{p^∞}, M_n projective for all n.** True for p > 2. The written argument has three holes:
- (i) "Cor 4.9 + Thm 4.1" must be read as follows.
  - If ω(P_r(1)^{⊗n}) is non-projective for some n < p^r, take the minimal such m ≤ n.
  - As in Lemma 4.8, m = p^s with p^s ≤ n, and the proof of Cor 4.9 gives Φ_λ-exactness for some λ ∈ P^{s−1}_f.
  - Thm 4.1(1) then gives Ver_{p^r} → Ver_{p^{max(1,s)}}. That is impossible for max(1,s) < r: incompressible means injective, and Ver_{p^r} has more simples.
  - The statement of Cor 4.9 alone ("some r, λ") does not give this.
- (ii) I(1) = ∪_r P_r(1) needs a line. Each P_r(1) embeds in P_{r+1}(1) as an essential extension of 1. The union is injective in Ind Ver_{p^∞}, because an extension of a simple by P_r(1) dies in some P_R(1).
- (iii) kS_n is noetherian, so directed unions of injectives are injective. kS_n is QF, so injective = projective.

With these, the claim holds and supports the conclusion that (★) must use finite generation or (S).

**8c. Ver_9 ⊠ Rep C_3, Q = (E₁ ⊕ V₂)/Δ(1).** CANNOT CHECK.
- "Fr(ι_Q) = 0" and the Ver_9 claims about v₃ and Σ(v₃) need explicit computations in Ver_9 that I did not do.
- What I could check: there is no map Q → V₂ or Q → E₁ extending ι, because Hom(E₁, 1) = 0 when E₁ is non-split. So the obvious witnesses for Fr(ι_Q) ≠ 0 are absent, and the claim is plausible.
- The conceptual point is right: the correct criterion is about the morphisms 1 ↪ Z, not the objects Z (Claude's Theorem A, (A3)).

**8d. C_{p²} socle example.** Correct.
- kC_{p²} = k[x]/x^{p²}, and any map from k into a projective lands in x^{p²−1}P. Its image in J_{p²−1} is 0, so the inclusion does not factor through a projective.
- The subgroup C_p acts through y = x^p. J_{p²−1} restricts to p−1 chains of length p and one of length p−1. The socle x^{p²−2} heads a length-p chain, i.e. a free summand.

**8e. Rep G_a chain.** Correct as stated.
- Inclusions: kG_{a(n+1)} is free over kG_{a(n)}, so J_{n+1} ⊂ J_n.
- ∩J_n = 0, and the chain is strict: a morphism between objects of Pol_{n−1} that factors through a projective A_n-module is 0, because z_{n−1} kills both ends.
- The caveat: these are not the ideals ker Φ_λ (all zero in Rep G_a, which is Frobenius exact). So the example shows only that "∩ = 0 ⇒ some = 0" fails for arbitrary chains of tensor ideals. It does not bear on Claude's Theorem B, which treats the family {ker Φ_λ : λ ∈ P^{r−1}_f(k)} for fixed r and uncountable k.

### 2.9 Sanity checks (§4 of the answer)

- **Rep G_a.** Correct. ω(Y) = Hom(Y^∨, k[x]) ≅ Y. The degree grading is S_n-stable, though not G_a-stable, which is all that is needed. The degree-0 summand is trivial, so M_p is non-projective. The Theorem A part was not checked.
- **Finite group scheme.** Correct. With the forgetful (monoidal) ω, which Step 1 permits, constant basis tensors give trivial C_p-summands and the rest are free orbits.
- **Ver_{p²}.** "M_p projective" follows from 8b's mechanism (Ver_{p²} is not Frobenius exact).
- **Ver_{p²} ⊠ Rep G_a.** Correct as far as minimal m = p², r = 2.
  - I(1) = P(1) ⊠ k[x] and M_n = ω_V(P(1)^{⊗n}) ⊗ k[x₁,…,xₙ] are right; a projective tensored with any module is projective.
  - The overclaim: "exactness of Φ_λ for **the F_{p²}-point** λ" uses 2610 Remark 4.10, which the paper states without proof (line 943 onwards). Theorem C(1) gives exactness exactly for those λ with λ̄ ∈ supp ω_V(P(1)^{⊗p²}); Lemma 2.4 shows this set is non-empty.

## 3. Overall judgement

| Statement | Accept? |
|---|---|
| **Proposition B** (moderate growth + one non-zero projective ⇒ some Φ_λ exact; any p) | **Accept as stated.** Rewrite the first sentence of Step 6 (§2.5) and rename "(P)". |
| **Theorem C(1)** (Φ_λ exact ⇔ IndΦ_λ(I) ≠ 0 ⇔ Θ_λ(ω(I^{⊗p^r})) ≠ 0 ⇔ St_λ ⊗ ω(I^{⊗p^r}) non-projective) | **Accept.** Claim 3.1 (first-pass check) and Claim 4.1 (§2.3) both hold. Add the H ⊗ − bookkeeping and the r = 1 base case. A clean corollary: Φ_λ exact ⇔ ω(I^{⊗p^r}) is not free over k[c_{r−1,λ}]. |
| **Theorem C(2)** (finitely many simples, p > 2: T1 ⇔ (★)) | **Accept with changes.** (a) Cite BIKP Thm 5.3, Ex. 1.6, Def. 1.8 for Step 7.3, not FP07 Thm 5.3 (whose proof BIKP says was flawed). (b) Add the π-point-equivalence step in the hyperplane argument. (c) Replace Step 8.4/8.5's "explicit formula" by the Claim 3.1 + 4.1(iii) base-change argument (§2.6). (d) State base change of pretannakian categories to K as an assumption, or prove it. It remains conditional on Remark 4.4 over K, as Gemini says. |
| **Proposition D** (T1 ⇔ incompressible f.g. with finitely many simples ⇒ finite) | **Accept, conditional on Remark 4.4.** Add "tensor subcategory of a finite tensor category is finite". |
| Theorem A | Not checked here (prior art per the first-pass review). |

I disagree with the first-pass review (`../../review-gemini.md`) on one point. It says Theorem C(2) "rests on Steps 7–8 … Treat as open". In my reading, Steps 7–8 are sound modulo standard inputs that I located in the literature. I agree with it that the real missing input for T1 is (★).

## 4. Comparison with the Claude attempt (`../../claude/answer.md`)

**Claim 3.1 ↔ Claude Theorem A, A.2–A.3.** They agree: Φ_λ exact ⇔ IndΦ_λ(I(1)) ≠ 0. Both proofs are correct.
- Gemini tensors the split sequence by W = Φ(I) and uses rigidity.
- Claude uses the split mono I → I ⊗ Z.
- Claude's (A3)/(A4) adds a criterion on finite subobjects (Φ(u_Z) ≠ 0 for all Z) that Gemini lacks. It is the right replacement for Gemini's failed "finite Q ⊂ I" idea (§2.8c).

**Claim 4.1(2) ↔ Claude A.5, A.7–A.8.** They agree on the statement (A5) ⇔ (A6) ⇔ Gemini (i) ⇔ (ii).
- Claude's A.7 (rigorous) is Gemini's (i)⇒(ii).
- For (A6)⇒(A5), Claude needs Lenzing's theorem (direct limits of add T lie in Add T). Gemini's Claim 4.1(1), the Steinberg splitting for infinite-dimensional modules, gives the decomposition St ⊗ M ≅ ⊕_a H_M(a) ⊗ (St ⊗ L(a)) directly. So it **replaces Lenzing**, and I checked it.
- Gemini also gives the concrete criterion (iii), which Claude does not have.
- Claude's A.5 is a different statement: a split-mono criterion for morphisms out of 1. It is compatible with Gemini's.

**(★) ↔ Claude (b) / (F1).** These are the same statement. They use different ω (Hom(X^∨, I_tot) vs ⊕_L Hom(−, I(L))*), which Step 1 makes irrelevant.
- Both prove necessity (Gemini Step 8 converse; Claude C.1).
- Both identify sd(I(1)) = ∞ in Rep G_a as the reason Lemma 4.8's argument fails.
- Both leave (★) open. Neither has an argument for it.

**Steps 7–8 ↔ Claude Theorems B, C and C.5.** Here they disagree, and **Gemini is right, conditional on Remark 4.4.**
- Claude proves (b) ⇒ T1 only for uncountable k. It does so by Theorem B: constructible sets S_m and the Baire-type Lemma B.5. Claude leaves the descent from a K-point to a k-point open for countable k ((F2)).
- Gemini avoids k-points of the support altogether. Over K, Remark 4.4 turns Φ_λ-exactness of C_K into a fibre functor C_K → Ver_{p^r}(K). Ver_{p^r}(k) is finite, so it is Φ_ν-exact for some ν **defined over k** (Cor 4.9). Base change and CF26 Lemma 4.1.3(1) then make C Φ_ν-exact.
- Claude's §6.3 already records the ingredient ("BEO ⇒ T1, via Cor 4.9 for the finite Ver_{p^n} and CF26 Lemma 4.1.3(1)") but never applies it over K. So for T1 the countable-k gap closes, under the same standing assumptions (Remark 4.4 granted, base change (BB4)).
- What stays open from Claude's side is (F2) as literally stated (same r). T1 does not need it.
- Claude's Theorem B itself (fixed r, uncountable k: joint faithfulness of {Φ_λ} ⇒ one Φ_λ faithful) is a correct and independent result. Gemini's kernel-ideal example (§2.8e) does not touch it.

**Outside inputs.** Both attempts need the same outside results: Chouinard, BIKP/BCR detection, base change. Gemini's route needs a little less π-point theory than Claude's (BB2). Gemini uses only detection plus invariance under equivalence of π-points (BIKP Thm 5.3, Ex. 1.6, Def. 1.8). Claude additionally invokes the tensor-product property of π-supports.

**Net.** Combining the two attempts, for p > 2 and C with finitely many simples, the following is established modulo Remark 4.4 and base change: T1 ⇔ (★) ⇔ (Claude) (b), **over any algebraically closed k**. Finite generation is needed for neither direction. The open problem is (★) alone.

## 5. What I could not check

- Steps 11–15 (by instruction).
- The Ver_9 ⊠ Rep C_3 computations in Step 10.3 (§2.8c).
- [EO21, Cor 9.5] and the rest of Remark 4.4's "very minor changes" (granted by the T1 brief).
- Base change of pretannakian categories to K, and of Θ_λ to K, at the level of a proof.
- The BIKP statements were checked as statements in BIKP's text, not re-proved. Which BCR paper (1995 or 1996) is the right citation for infinite-module Dade, I could not settle from BIKP's extracted text.
- The finiteness of tensor subcategories of finite tensor categories (EGNO §6.3): standard, but its number was not checked.
