# Referee report (separate Claude Opus instance, 2026-12-13): PROOF_rational.md §3c, Theorem P

**Verdict: MINOR.** The mathematics is correct: Lemmas A–D, Theorem P (i)–(iii), the converse remark and Corollary P′. All fixes below have been applied.

## Issues and fixes

1. **Lemma A wording.** Mention the row n = t/(4p) (it is unchanged). Say that φ maps onto the *integers* of [0, T − ⌊t/4p⌋ − 1], a range that may be empty.
2. **Lemma D.** At z = p the value 2p has multiplicity 3, at indices 3p, 3p+1 and 3p+2. The argument works on [p, p+1], so Theorem P(ii) and Proposition Q are strengthened to [p, p+1].
3. **Theorem P(iii).** Spell out the use of CGHMP:
   - packing stability (Prop. 2.1(4)) gives a limit point of singular points;
   - the proof of Thm 1.13 (§4, Steps 3–4, no irrationality used) forces every such limit point to equal a0.
4. **Lemma C.**
   - Cite the exact form: CGHMP Prop. 2.8 / (2.10), resting on [CG1] Thm 1.2. [CG1] Def. 1.1 is the general convex notion, monotone or not.
   - Integrality comes from CGHMP Thm 2.15 = [CG1] Cor. A.5.
   - Evaluate at t = c_k(X).
   - Lemmas A–D and Theorem P (i)–(iii) do not use monotonicity.
5. **(6,8).** Sharpness and the lattice-path formula already hold for general convex domains, so Theorem P (i)–(iii) apply. Only a computable periodicity onset is missing.
6. **Corollary P′.**
   - ℓ_{Z²}(∂Ω) = per = 2p + 2, including the axis edges.
   - vol(Ω) = Area = 2p, forced by (♣) and Wormleighton's Thm 5.13.
   - The period is ℓ_Ω(∂Ω) = 4p.
   - The doubled reading is conservative, and (L) is checked up to x0 + 8p − 1.
7. **Proposition Q.** Say why the DP is exact. For monotone Ω, monotone paths suffice: down-closure preserves ℓ_Ω and does not decrease the lattice count (Hutchings, Ex. 4.16(a)).
8. **Opening sentence.** Say that the argument reduces each class to a finite check. It does not prove the conclusion for every p.
9. **Cosmetic.**
   - Rename d(t) to D(t).
   - "Continuity" should be "monotonicity".
   - The converse remark should say "for t odd no row loses".
   - Conjecture P wording.

## Checks run by the referee

- **Lemma A, line by line,** including t = 0, 4p | t, 2p | t, and rows with x_p < 0.
- **Exact brute force:**
  - Lemma A for p = 2…7, t ≤ 24p + 2, 11 values of s from 1e-6 to 100: 7326 cases, 0 failures;
  - Lemma B and the closed form of ehr_p;
  - the converse remark at z − p = 1e-9;
  - Lemma D for p = 2…8 on [p, p+1].
- **Literature:**
  - CGHMP §1, Prop. 2.8, (2.10), Thm 2.15, Thm 1.13 and its proof (§4);
  - Wormleighton Thm 5.11, Def. 5.1, Lemma 5.9. The first display of Thm 5.11 is confirmed as a misprint.
- **Scripts:** certify_q1.py and certify_ext.py implement H_p, the onset rule (doubled reading), (L) on all of [0, TD] with TD ≥ x0 + 8p − 1, (R) and (Lt) as stated. All 51 logged classes pass, with x0 = 6p − 1.
