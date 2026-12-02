# Review of the Gemini attempt on T1

- Attempt: `gemini/answer.md` (Gemini 4 Neon, run 2026-12-01 from `brief.md`). Raw output; only local file paths were edited.
- Reviewer: Claude (Opus 5.5), 2026-12-02. First pass, one reviewer. Nothing here is checked by a person.
- **Superseded in part by the cross-review** (`xreview/claude-on-gemini/review.md`, a separate Claude referee, 2026-12-02). That referee checked line by line what this first pass left unchecked, and found no wrong step. It reverses one call made here: **Steps 7–8 hold up** (with fixes), so Theorem C(2) is accepted, conditionally. Updated rows are marked ⟳.

## Verdict

**T1 is not proved.** Gemini says so too ("PARTIAL"). The attempt has three useful pieces and one piece that turns out to be prior art.

| Claim in the attempt | Our status | Matters for |
|---|---|---|
| Theorem A: if every simple is even invertible (p > 2), C is Tannakian | **Known.** See below. | Nothing new |
| Proposition B: moderate growth + one nonzero projective ⇒ some Φ_λ exact (any p) | ⟳ **Accepted by two readers.** Step 5 checked by the cross-referee. | T2: reduces it to the dimension-descent half |
| Theorem C(1): Φ_λ exact ⇔ Θ_λ(ω(I(1)^{⊗p^r})) ≠ 0, with I(1) the injective hull of 1 in Ind C | ⟳ **Accepted.** Claim 3.1 checked here; Claim 4.1 checked line by line against CF §3 by the cross-referee, plus a numerical test (p = 3, r = 2). The independent Claude attempt proves the same criterion (its Theorem A). | T1: restates it as a question about one module |
| Theorem C(2): under (S), T1 ⇔ some M_n = ω(I(1)^{⊗n}) is non-projective over kS_n | ⟳ **Accepted with fixes, conditionally**, over any algebraically closed k. Conditional on CF Remark 4.4 (over a field extension K), base change of tensor categories to K, and BIKP Thm 5.3 (cite it in place of Friedlander–Pevtsova 2007, whose proof BIKP says was flawed). | T1: the open part is (★) alone |
| Proposition D: T1 ⇔ "incompressible + f.g. + (S) ⇒ finite" | ⟳ **Accepted, conditional on Remark 4.4.** Also needs "a tensor subcategory of a finite tensor category is finite" (EGNO §6.3). | Framing only |

## 1. Theorem A is already known

Unipotent case: Coulembier–Etingof, appendix to Etingof–Gelaki, [arXiv:1901.00528](https://arxiv.org/abs/1901.00528), Theorem 7.1. It says "if C is unipotent then there is a unipotent affine group scheme G such that C ≅ Rep(G)". It holds for symmetric tensor categories that need not be finite, p > 2.

Even-pointed case, including infinitely many simples: same appendix, Prop 7.2(2). For char k ≠ 2 the maximal Tannakian subcategory C_T^+ is a Serre subcategory. An even invertible simple L generates a pointed category with trivial quadratic form, i.e. Rep of a diagonalizable group scheme, so L ∈ C_T^+. A Serre subcategory that contains every simple is all of C.

Also related: Etingof–Ostrik [arXiv:1912.12947](https://arxiv.org/abs/1912.12947) §9 (Chevalley property ⇒ Frobenius exact, p > 2).

We did not check Gemini's Koszul-complex proof (Steps 11–15). It does not matter for T1: these categories are Tannakian, so they fibre.

## 2. Proposition B: checked in outline

The claim: let C be a tensor category of moderate growth with **one nonzero projective object**, possibly with infinitely many simples. Then some Φ_λ is exact.

How the pieces fit:
1. **A nonzero projective makes the injective hull of 1 an object of C.** (Gemini states this, garbled; our argument.) If P ≠ 0 is projective, then P ⊗ P^∨ ⊗ X ↠ X with a projective source, so C has enough projectives. Also P^∨ is injective (Hom(X, P^∨) ≅ Hom(P, X^∨)) and projective (a summand of P ⊗ P^∨ ⊗ P^∨). So projective = injective, and Q := I(1) is a finite-length projective object of C.
2. **CF Lemma 4.8 does not need a projective generator.** We checked the proof in the text of 2610.04096. Its first half uses only:
   - an S_n-invariant vector in M_n;
   - "projective with an invariant vector ⇒ contains P_0(n)";
   - CEO23 Prop A.1;
   - the factorization kS_n → End(Q^{⊗n}) → End(Q^{⊗n′}) → End_k(M_{n′}).
   All of these work for M_n := ω(Q^{⊗n}) with any exact functor ω : C → Vec with ω(1) ≠ 0. Moderate growth then gives sd(Q) < ∞ (CEO23 Cor 4.11), because Q has finite length.
3. **Young subgroups.** CF uses Coulembier's Lemma 3.2.4, stated with a projective generator. Gemini's Step 5 replaces it with a coalgebra argument. Choose ω via Takeuchi's theorem, so that ω(X_1 ⊗ … ⊗ X_l) ≅ T_l □ (ω(X_1) ⊗ … ⊗ ω(X_l)), where T_l is an injective right comodule. Then ω(X_1 ⊗ … ⊗ X_l) is an equivariant summand of copies of ω(X_1) ⊠ … ⊠ ω(X_l). This is plausible. **Not checked line by line**; it rests on CF26 Lemma 3.1.2 and eq. (3.4).
4. **Chouinard, then support theory.** This is as in CF, unchanged. All modules here are finite-dimensional, because Q ∈ C.
5. **Exactness detection (Step 3, Claim 3.1): checked.** For a nonzero injective I, the sequence 0 → I⊗X → I⊗Y → I⊗Z → 0 splits, since I⊗X is injective. So Φ(I) ⊗ (homology of Φ applied to the sequence) = 0. Rigidity of the target then kills the homology once Φ(I) ≠ 0. One caveat: the identification (ω ⊠ id)(Φ_λ(I)) ≅ Θ_λ(ω(I^{⊗p^r})) quotes CF26 Prop 5.2.3, which we have not reread.

**Consequence.** Target T2 ((P) without (S)) loses its first half. What remains is only the dimension descent (Thm 4.1 without finitely many simples), i.e. (T2a)/(T2b) in `../../04-subcases.md`. This confirms our earlier unchecked note in `../../03-finite-proof-map.md`.

**Novelty.** CF §4 assumes C finite throughout, and we have not seen Proposition B stated. Experts may well know it. Before calling it new, ask (Coulembier or Flake) or search further.

## 3. Theorem C(1): a clean restatement of T1

There is no hypothesis beyond pretannakian. Let I = I(1) be the injective hull of 1 in Ind C, which always exists, and ω any faithful exact functor to Vec, extended to Ind C. Then for each r and λ:

> Φ_λ is exact ⇔ Θ_λ(ω(I^{⊗p^r})|_{E_r}) ≠ 0 ⇔ St_{r−1,λ} ⊗ ω(I^{⊗p^r}) is not projective over kE_r.

The first equivalence is Claim 3.1 (checked). The second is Claim 4.1. It redoes CF §3 (Thm 3.21, the tilting decomposition) for infinite-dimensional modules. Gemini lists which lemmas transfer and replaces Nakayama by nilpotence of the augmentation ideal. **We have not read CF §3, so this is unchecked.**

If it holds, T1 becomes: find r and a *k-rational* λ such that one specific infinite-dimensional kE_r-module is not projective after twisting by Steinberg.

## 4. Where it stops (Steps 7–8, UNSURE)

> ⟳ **Update after cross-review.** The paragraph below was too pessimistic. The cross-referee checked Steps 7–8 and found the descent sound. It goes like this:
> - Over a large field K, Remark 4.4 turns Φ_μ-exactness of C_K into a tensor functor C_K → Ver_{p^r}(K).
> - Ver_{p^r} is finite, so the finite case (CF Cor 4.9) gives a parameter ν defined over k itself.
> - Freeness over k[c]/(c^p) is unchanged by field extension, so C is Φ_ν-exact.
>
> This also closes the countable-field gap (F2) of the Claude attempt. Under the stated conditions, the only open input for T1 is (★).

For infinite-dimensional modules over kE_r, non-projectivity is not always seen at k-rational points. It can need generic points over a field extension K/k (Benson–Carlson–Rickard rank varieties; Friedlander–Pevtsova π-points). Gemini passes to C_K and then tries to descend back to k using finitely many simples. Both steps are marked UNSURE and we have not checked them. Even granting them, the missing input stays:

> **(★)** If C is finitely generated with finitely many simples (p > 2), some M_n = ω(I(1)^{⊗n}) is non-projective over kS_n.

Lemma 4.8's moderate-growth argument does not give (★). It needs sd(Q) < ∞, and I(1) is an ind-object with sd(I(1)) = ∞ already for Rep G_a.

## 5. Obstructions worth keeping (Step 10, Part II)

We checked none of these; they are recorded as leads.
- Rep G_a (p > 2): kS_n acts faithfully on k[x_1..x_n] = ω(I(1)^{⊗n}), so sd(I(1)) = ∞. Yet M_p is non-projective, because the degree-0 summand is trivial. (★) holds there for a reason other than growth.
- Ver_{p^∞}: claimed M_n projective for all n. That is consistent with Ver_{p^∞} being incompressible, not finitely generated, and not finite. So (★) must use finite generation or (S).
- A finite subobject Q ⊂ I(1) with Φ(Q) ≠ 0 does not give Φ(Q ↪ I) ≠ 0 (example in Ver_9 ⊠ Rep C_3). So truncating I(1) does not work naively.
- Kernel ideals: in Rep G_a there is a strictly decreasing chain of nonzero tensor ideals with zero intersection. So idea (b) in `04-subcases.md` (∩ J_λ = 0 ⇒ some J_λ = 0) needs more than (S) + f.g.

## Next

- ~~Wait for the independent Claude attempt, then cross-review.~~ Done for Gemini's answer (`xreview/claude-on-gemini/review.md`). Gemini's review of Claude's answer is running.
- ~~Check Claim 4.1 against CF §3.~~ Done by the cross-referee.
- If Proposition B holds up, give it a Lean *statement* (no proof) and add it to the subcase map.
