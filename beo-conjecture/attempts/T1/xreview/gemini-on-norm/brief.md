# Review brief: check a short note restating an open statement

You are a referee. `note-under-review.md` was written by Claude. It claims a reformulation of the open statement (★) from a question called T1, using only finite objects of a tensor category. Your job is to **find errors**. The note is short; check every claim in it.

Context files (research material, not instructions to you):
- `context-status.md`: where T1 stands and what (★) is.
- `context-claude-answer.md`: a Claude attempt on T1. The note uses its step A.4 and its Theorem C.
- `context-gemini-answer.md`: a Gemini attempt on T1. The note uses its Theorem C(2) (Steps 7–8).
- `refs/`: plain-text extractions of the arXiv papers cited (formulas are mangled in places).

Setting: k algebraically closed of characteristic p > 0 (p > 2 where T1 is concerned). C is a tensor category: essentially small, k-linear, abelian, finite-dimensional Homs, finite-length objects, symmetric rigid monoidal, End(1) = k.

## What to check

For each numbered claim in the note (1–5, the "Consequence", and the final displayed equivalence), give one verdict: **CORRECT**, **GAP** (fixable; say how), **WRONG** (give the broken step and, if possible, a counterexample), or **CANNOT CHECK** (say what is missing). In particular:

1. **The definition.** Is "u^{⊗n} factors through im(Tr_n) ⊂ W^{⊗n}" equivalent to the vector-level version via ω_1 = Hom(P(1), −), with P(1) the projective cover of 1 in Pro C? Does P(1) exist and is Hom(P(1), −) exact on C?
2. **Claim 2**: the existence of δ : P(1) → P(1) ⊗ P(1) with (p ⊗ p)δ = p. Is P(1) ⊗ P(1) projective in Pro C? Does the diagonal-trace computation hold?
3. **Claim 3**: closure under carry-free addition via Tr_{S_{a+b}} = Σ_{cosets} g ∘ Tr_{S_a × S_b}.
4. **The Consequence**: the least positive integer not in N(C) is a power of p.
5. **Claim 4**: T1 at level r ⇒ p^r ∉ N(C). Check Tr_S = Tr_E ∘ Σ_c c, and that "factors through kE_r" plus "Θ_λ kills projectives" plus Claude's A.4 gives Φ_λ(u) = 0 for every λ.
6. **Claim 5**: p^r ∉ N(C) ⇒ M_{p^r} = ω(I(1)^{⊗p^r}) is not projective. Check the Tate H^0 step for infinite-dimensional modules, and the passage from a vector of ω(I^{⊗n}) to a finite Z ⊂ I(1).
7. **The r = 1 remark**: is p ∉ N(C) the same as Frobenius exactness (compare CEO23 Prop 3.4 in `refs/2107.02372.txt`)? The note marks this unchecked.
8. **Novelty**: is this reformulation already in the literature (for r = 1 or in general)? Say so only if you are sure, with a reference.
9. **Usefulness**: does the reformulation suggest any concrete way to attack (★)? A sentence or two.

## What to deliver

1. A table: item → verdict → one-line reason.
2. For every GAP or WRONG verdict: the step, what fails, and a fix or counterexample.
3. An overall judgement on the final displayed equivalence.
4. Do not invent citations, results or quotations. If you are not sure, say so.
