# 3. Where the finite-case proof uses finiteness

Source: Coulembier–Flake, [arXiv:2610.04096](https://arxiv.org/abs/2610.04096) v3. We read §1, §2.2 and all of §4. We did not read §3, the proof of Theorem A, which is pure modular representation theory of elementary abelian p-groups and needs no finiteness of the tensor category. Supporting statements come from Coulembier–Flake, [arXiv:2405.19506](https://arxiv.org/abs/2405.19506) (cited below as CF26).

## Structure of the proof of Theorem 4.7

The setup has three pieces:
- For r ≥ 1 and λ ∈ P^{r−1}_f, there is an embedding ι_λ : C_p^r → (k,+) ⊂ SL_2(k).
- Theorem A, proved in §3, gives a V-functor Θ_λ : Rep C_p^r → Ver_{p^r} (Prop 4.5).
- This yields the higher Frobenius functor Φ_λ : C → C ⊠ Ver_{p^r}, the map X ↦ X^{⊗p^r} followed by restriction to E_r < S_{p^r} and then Θ_λ.

Φ_λ is linear symmetric monoidal. It is a tensor functor exactly when it is exact, and by CF26 Thm 2.2.1 that holds exactly when it is faithful.

The proof runs in four steps:
- **A. Lemma 4.8 (find a non-projective symmetric-group module).**
  - Inputs: P is a projective generator of C, and Q is the injective hull of 1, which is projective. M_n = Hom(P, Q^{⊗n}) is an S_n-module.
  - Moderate growth enters only here, through CEO23 Cor 4.11: kS_n → End(Q^{⊗n}) cannot be injective for all n. That forces some M_n to be non-projective.
  - Take the minimal such m. The Young-subgroup restriction formula (Coulembier, Ann. ENS 2026, Lemma 3.2.4), Chouinard's theorem and Lemma 2.3 then give s with Hom(P, Q^{⊗p^s}) non-projective over E_s but projective over every proper subgroup.
- **B. Corollary 4.9 (some Φ_λ is exact).**
  - Support theory for E_r-modules (Lemmas 2.2, 2.4) gives λ in the support of Hom(P, Q^{⊗p^r}).
  - Lemma 4.6 says λ ∈ supp(M) ⇔ Θ_λ(M) ≠ 0.
  - CF26 Prop 5.2.4 says Φ is exact iff Θ(Hom(Q, P^{⊗p^i})) ≠ 0 for some projectives P, Q.
- **C. Theorem 4.1 (Φ-exact ⇒ functor to Ver_p ⊠ V, p > 2; Ver_4^+ ⊠ V for p = 2).**
  - C_ex ⊂ C is the subcategory where FPdim(Fr X) = FPdim X (Etingof–Ostrik 2021, §7). Lemma 4.2 compares multiplicities of simples in X^{⊗p^s} mod p with FPdim.
  - Lemma 4.3: if C_ex misses some simple, take a simple V_max ∉ C_ex of maximal FPdim. Then Φ_C lands in C′ ⊠ V for a proper tensor subcategory C′.
  - Iterating Φ at most N ≤ #simples times lands in C_ex ⊠ V^{⊠N}. C_ex fibres over Ver_p (EO21 Thm 8.1, Cor 9.5).
- **D. Assembly.** C → Ver_{p^2} ⊠ Ver_{p^r} → Ver_{p^max(2,r)}. Uniqueness comes from CEO24 Rem 6.1.9 plus Coulembier–Stroiński–Zorman 2025, Thm 7.1.

## Dependency table

(S) means the step needs finitely many simples. (P) means it needs enough projectives.

| Step | Uses (S)? | Uses (P)? | Notes |
|---|---|---|---|
| A. Lemma 4.8 | no (as far as we can see) | **yes**: P projective with P ↠ 1, Q = injective hull of 1 projective | The invariant-vector argument needs only an epimorphism P ↠ 1 from a projective P, not a full projective generator. *Our observation, unchecked:* we have not read Coulembier's Lemma 3.2.4, which may need more. |
| B. Cor 4.9 | no | **yes**: exactness is detected on projectives (CF26 Prop 5.2.4) | CF26 Lemma 2.2.2 extends detection to (P), i.e. unions of categories with projectives |
| C. Thm 4.1 | **yes**: FPdim, C_ex, a maximal-FPdim simple, termination after ≤ #simples steps | **yes** in the written proof: projective cover of V_max, the functor-category picture (2.2) | Remark 4.4: part (1), p > 2, "remains true for pretannakian categories with finitely many simple objects (but not necessarily enough projectives)", with CEO23 Thm 1.1 replacing EO21 Thm 8.1. Part (2), p = 2, "seems slightly more subtle". |
| D. Assembly | no | no | |

## What this means

Finiteness enters through two independent doors:
- **(S), finitely many simples**, drives the Frobenius–Perron induction in Theorem 4.1.
- **(P), enough projectives**, drives the detection that some Φ_λ is exact (Lemma 4.8 and Cor 4.9).

Known partial extensions:
- Thm 4.1 works under (S) alone for p > 2 (Remark 4.4).
- Exactness detection works under (P) alone (CF26 Lemma 2.2.2). Lemma 4.8 plausibly needs only a projective cover of 1 plus a projective injective hull of 1.

So each of the two "half-finite" classes is missing exactly one half of the proof. See `04-subcases.md`.

## Cross-check against the independent OpenAI proof

OpenAI's proof (openai/math family 208, see `02-literature.md`) has the same two-door structure.
- **Selection of an exact Φ (§4–6).** It uses a projective generator P: the module Hom(P, P^{⊗p^r}) over E_r, and "exact evaluation by a projective generator detects internal norm maps" (start of §5). Exactness follows once Θ(Hom(Q, P^{⊗q})) ≠ 0 for projectives P, Q (Prop 4.3).
- **Removal of the C factor (§7).** This is an FPdim descent on the finite graph of simple constituents. It needs "only finitely many simple isomorphism classes" (§7, on the Etingof–Ostrik inputs).

Idea for target T1, unverified: the norm-map criterion in §5 is stated through ω = Hom(P, −). For an E-object X in C, however, the norm ν_H(X): X_H → X^H is a morphism *in C* (§5.1). An internal version of "projectivity" that needs no P is a natural candidate replacement.
