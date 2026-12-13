# Referee report on PROOF.md (Opus subagent, 2026-12-13; saved by the main session from its final message)

## Verdict: the proof is correct, with minor gaps that are easy to fix

No fatal or major mathematical error was found. The three parts of the argument hold:
- Lemma 6: on a primitive graph, μ = λ₊ forces a coboundary.
- Beck's mean formula with the shift E(1/a) = −E(a) gives μ = 0.
- Duke's theorem then rules out λ₊ = 0.

Every step was checked by hand and with independent code.

## Checks

1. **Step 0 (spot-check): correct.** At 60 digits, S(qm) = Σ_{t<m} F(tδ) holds exactly for 7/2, 11/5, 13/2 and 61/9, with m ≤ 3000/q. max|S(n) − S(q⌊n/q⌋)| < q in each case.
2. **Lemma 1: correct.**
   - ℓ_{n+1} = |mδ − k| with m ≤ 2C/ℓ_{n+1}.
   - A boundary u = x − iδ + k has |ū| ≤ C′/ℓ_n.
   - N(ℓ_n) is bounded and nonzero.
   - ℓO(Λ) has index ≍ |N(ℓ)| in Λ, so there are finitely many classes.
   - There are at most |X| + 1 boundaries.
3. **Lemmas 2 and 3: correct.** Lemma 2 uses minimality and compactness. Lemma 3's Denjoy–Koksma bound needs each return time to be a sum of boundedly many semiconvergent denominators (see issue 1).
4. **Step 3: correct.**
   - c* is the leftmost cell, and w_{c*} starts with c*.
   - The decomposition is exact.
   - Since 0 ∈ X, no floor wraps around 0, so F is constant on half-open floors.
5. **Lemmas 4–6: correct, and Lemma 6 is airtight.**
   - Max-plus eigenvector of B_cd = max over edges c→d of φ.
   - #{N : e_k = e} = (A^{k−1})_{c*c}(A^{j−k}h)_d, which tends to the Parry measure.
   - μ = λ₊ − Σπσ with π > 0.
6. **Step 5: correct.**
   - Matches Borda's display before Theorem 3, with a₀ ignored.
   - The shift is right: q_k(1/a) = p_{k−1}(a), and the alternating sum becomes −a₀ − Σ_{m<k}(−1)^m a_m.
   - Only o(log M) along M = qH_j is needed.
7. **Step 6: correct.**
   - Duke's Theorem 1 was checked in his preprint (referee/duke_dl/duke.pdf): "Suppose that α is irrational and that α+β is rational. Then |S(α,n)+S(β,n)| is unbounded unless α+β ∈ Z."
   - The rate interpolation is fine.

## Issues (all minor)

1. **Lemma 3.** The form "h = q_m + b·q_{m+1}" is unproved and not needed. Fix: by Slater's theorem, return times to I_n are n₁, n₂ or n₁ + n₂ with n₁, n₂ semiconvergent denominators, so |s| ≤ (2 + max a_m)·Var F.
2. **Step 1.** The exchange point must be a cell boundary; otherwise a cell has no single return time. Also explain why 0 ∈ X: no floor wraps around 0.
3. **Theorem.** "ρ is a unit" needs a proof.
   - The length vector is a positive eigenvector of Aᵀ with eigenvalue ℓ_{n₀}/ℓ_{n₀+L} ∈ K, so that eigenvalue is the Perron root.
   - It is a unit because A is a product of unimodular 2×2 Rauzy matrices.
4. **Lemma 1, step 4.** Add the index line: ℓO(Λ) ⊂ Λ has index ≍ |N(ℓ)|.
5. **Beck citation.** It is second-hand through Borda. Give the exact location in Beck, and say that only o(log M) is used.
6. **Duke citation.** Duke's preprint calls it "[3, Conj. 6.17]", a different arXiv numbering. Mention this.
7. **Scope.**
   - The paper allows a₀ < 0 (r < −2). Since C_{−x} = −C_x, S_{−r} = −S_r.
   - The paper's "bounded iff a₀ + 1/a₀ ∈ N" should read Z.
   - With its k = 0 convention, "identically zero" is really ≡ −1.
8. **Corollary wording.** CGHMP present §6 as evidence towards Conjecture 1.23. In (6.4) they assert the quadratic and linear terms ("it is possible to argue") and cite Wormleighton for the periodic constant term. Suggested wording: "Combined with the reduction in CGHMP §6 (Thm 1.13, Prop. 2.8, Wormleighton Thm 8, CLS Lemma 2.1) …; the §6 route leaves open only integer r and r² − 4 a nonzero square."
9. **Galois remark.** It is correctly marked unproved. The case of reduced α with even period works; the non-reduced case needs bookkeeping.

## Independent numerics (files in referee/)

- **indep_walk.py.** Exact integer walk. Cesàro means at every record time of min{hδ}:
  - 7/2, n ≤ 10⁸: exactly periodic, −0.08577 at H = 289617 and 13316083.
  - 11/5, n ≤ 4·10⁸: cycles 0.11165, −0.07165, 0.
  - 13/2, n ≤ 1.7·10⁸: −0.14917 then −0.14925.

  So μ = 0, and the max/min rates match the table: 0.1306, 0.2127, 0.2387. E(a) ≠ 0 in each case, so the cancellation does real work.
- **indep_contrast.py.** Golden α, t = ½, n ≤ 4·10⁸: min S = 0 throughout, and the mean rises by exactly +0.5 per period ρ = 9 + 4√5. Beck predicts a slope of E(α) − E(β) = 0.17327, against 0.5/log ρ = 0.17317.
- **beck_indep.py.** Single C_x up to M = 2·10⁷.
  - √3 (E = 0.0633): the mean tracks E log M.
  - 11/5: fitted slopes ∓0.106 match E(a) = −0.1061 and E(1/a) = +0.1060.
  - 73/8 and 57/8 (|E| ≈ 0.54 and 0.64): the error is bounded at about ±3, and the mean of S stays in [−5.2, 1.8] while E log M ≈ 9.
