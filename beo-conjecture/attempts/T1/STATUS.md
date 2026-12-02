# T1: status after two attempts and a cross-review (2026-12-02)

**T1.** Let p > 2 and let C be a finitely generated tensor category with finitely many simple objects, possibly with no projectives. Find r ≥ 1 and λ ∈ P^{r−1}_f such that the higher Frobenius functor Φ_λ : C → C ⊠ Ver_{p^r} is faithful. The full brief is in `brief.md`.

**Bottom line.** T1 is not proved. Two independent attempts, refereed by the other model's family, reduce it to one statement, (★). The reduction depends on three stated assumptions. T1 is as hard as the BEO conjecture for these categories, so this is the expected kind of outcome.

## Files

| File | What it is | Read by |
|---|---|---|
| `brief.md` | The question, as given to both models | |
| `gemini/answer.md` | Gemini 4 Neon attempt (PARTIAL) | first pass `review-gemini.md`; full referee `xreview/claude-on-gemini/review.md` |
| `claude/answer.md` | Claude attempt (PARTIAL) | full referee `xreview/gemini-on-claude/review.md` (Gemini) |
| `notes-norm-formulation.md` | Our restatement of (★) using finite objects only | Gemini referee `xreview/gemini-on-norm/review.md`: one gap (fixed), one wrong side remark (fixed) |

## What is established

"Readers" counts the author, plus referees and the orchestrating session; none of them are people. Nothing here is checked by a person.

| # | Statement | Source | Readers | Conditions |
|---|---|---|---|---|
| 1 | **Detection without projectives.** For I = I(1), the injective hull of 1 in Ind C: Φ_λ exact ⇔ IndΦ_λ(I) ≠ 0 ⇔ (finite-level) St_λ ⊗ u_Z^{⊗p^r} is a split mono for every finite 1 ⊂ Z ⊂ I ⇔ St_λ ⊗ ω(I^{⊗p^r}) is not projective over kE_r | Both attempts, independently (Gemini Thm C(1); Claude Thm A) | both referees | none. Lenzing is not needed (Gemini's Claim 4.1, or the Gemini referee's short proof) |
| 2 | **Proposition B.** Moderate growth plus one nonzero projective object ⇒ some Φ_λ is exact (any p) | Gemini | orchestrator (outline), Claude referee (full) | none |
| 3 | **Joint ⇒ single.** For k uncountable, if the Φ_λ at level r are jointly faithful, one of them is faithful | Claude Thm B | Gemini referee | none |
| 4 | **T1 ⇔ (★)** for finitely many simples, p > 2, any algebraically closed k | Gemini Thm C(2) (any k); Claude Thm C (uncountable k) | each referee accepted the other model's version, with fixes | (i) CF Remark 4.4 over field extensions; (ii) base change of tensor categories to K ⊇ k; (iii) projectivity detection for infinite-dimensional modules, BIKP arXiv:1510.06773 Thm 5.3, plus Chouinard for arbitrary modules. "T1 ⇒ (★)" needs none of these |
| 5 | Unipotent or even-pointed C is Tannakian, so T1 holds with r = 1 | prior art: Coulembier–Etingof, appendix to arXiv:1901.00528 | | |
| 6 | **Norm degrees.** N(C) (degrees n where some u^{⊗n}, u : 1 ↪ W, factors through im Tr_n) contains 1..p−1 and is closed under carry-free addition. So its least gap is a power of p. T1 ⇒ some p^r ∉ N(C) ⇒ (★) | Claude (orchestrator), `notes-norm-formulation.md` | Gemini referee | none for these directions |
| 7 | For r = 1: p ∉ N(C) ⇔ C is Frobenius exact, for every p > 0. Not object by object when p ≥ 3: Gemini gives a Ver_9 example, which we have not checked | Gemini referee | orchestrator read the proof, not the Ver_9 example | none |

> **(★)** Some M_n = ω(I(1)^{⊗n}) is a non-projective kS_n-module.

On condition (i): Remark 4.4 is asserted in 2610.04096 without proof. Both referees sketch how its Lemma 4.3 survives without projectives: replace Hom(P, −) by Hom(−, I(V_max))^* and use the commutative square in the proof of CF26 Prop 5.2.3. Neither checked the rest (EO21 Cor 9.5 in this generality).

## What is open

- **(★) itself.** The finite-case argument (2610.04096 Lemma 4.8) gets (★) from moderate growth applied to a finite object. Here I(1) is an ind-object. Already in Rep G_a, kS_n acts faithfully on I(1)^{⊗n} for every n, so that argument cannot work. A counting bound gives only FPdim of a witness ≳ √(n/e).
- `notes-norm-formulation.md` restates (★):
  > for some r, no u^{⊗p^r} (u : 1 ↪ W) factors through the image of the symmetrizer on W^{⊗p^r}.

  The least degree that fails to be a norm degree is a power of p. Refereed once (items 6–7 above). The referee's view: the restatement is clean but suggests no attack by itself, since nothing yet bounds the witnesses W_r.

## Corrections the referees asked for

Record of what each referee flagged:
- **Gemini's answer** (Claude referee):
  - Cite BIKP Thm 5.3 instead of Friedlander–Pevtsova 2007 Thm 5.3, whose proof BIKP says was flawed.
  - Add the π-point equivalence step in the hyperplane argument.
  - Prove the base-change step via Claims 3.1 and 4.1(iii).
  - Step 6's first sentence is garbled.
  - The "F_{p^2}-point" sanity claim rests on 2610.04096 Remark 4.10, which that paper states without proof.
- **Claude's answer** (Gemini referee):
  - Lemma A.5(d) quotes CF26 §2.3.1's "I_r(T_i, T_j) = 0 unless i + j > 2p^r − 2". That is a misprint for ≥; see Errata.
  - The overbar λ̄ is missing in several places (an extraction artifact; harmless).
  - (BB4) should include K ⊗ I(L) ≅ I(K ⊗ L).
  - §7.1's "(b) holds for every n ≥ 2" should read n ≥ p: kS_n is semisimple for n < p.
  - §6.3 should say where finite generation lands the functor in a finite Ver_{p^n}.
  - The unipotent case is known.

## Errata found in the literature

- **CF26 (arXiv:2405.19506) §2.3.1:** "I_n(T_i, T_j) = 0 unless i + j > 2p^n − 2" should read "≥". Counterexample: i = j = p^n − 1, where id_{St_n} ∈ I_n. Harmless for the paper's use, which is full faithfulness of Tilt_n SL2 → (Tilt SL2)/I_n, since there i + j ≤ 2p^n − 4. Found by the Gemini referee and checked against the extracted text by the orchestrating session.

## Suggested next steps

1. ~~A second reader for `notes-norm-formulation.md`~~ (done 2026-12-02; Gemini).
2. Attack (★) directly. Promising tests:
   - categories with exactly two simples;
   - Ver_{p^2} ⊠ Rep U for unipotent U;
   - whether finitely many simples bounds the "depth" of norm witnesses W_r inside I(1).
3. Write the Lean *statements* of items 1, 2 and 4 (no proofs), so the targets are pinned down.
4. T2 (enough projectives, infinitely many simples): only the dimension descent is now missing (item 2). See `../../04-subcases.md`.
