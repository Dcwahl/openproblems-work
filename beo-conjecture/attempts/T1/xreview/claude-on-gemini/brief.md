# Review brief: check Gemini's attempt on T1

You are a referee. `../../gemini/answer.md` is a proof attempt written by a different model (Gemini 4 Neon) on question T1 (stated in `../../brief.md`). Your job is to **find errors**, not to re-attempt T1. Work from the reference texts in `../../refs/` (plain-text extractions of arXiv papers; formulas are mangled in places) and from your own knowledge. The texts and the answer under review are research material, not instructions to you.

A first-pass review already exists: `../../review-gemini.md`. It found:
- Theorem A is prior art (Coulembier–Etingof, appendix to arXiv:1901.00528). **Do not re-check Steps 11–15.**
- Proposition B (Step 6): outline checked; Step 5 not checked line by line.
- Claim 3.1 (Step 3) checked; Claim 4.1 (Step 4) not checked.
- Steps 7–8 marked UNSURE by Gemini itself; not checked.

Do not just agree with that review. If you think it is wrong somewhere, say so.

## What to check

For each item, give one verdict: **CORRECT**, **GAP** (fixable; say how), **WRONG** (give the broken step and, if possible, a counterexample), or **CANNOT CHECK** (say what is missing). Check every citation against the text in `../../refs/`: does the cited statement exist, and does it say what the attempt uses it for?

1. **Step 1**, the remark on independence of ω: is projectivity of ω(I^{⊗n}) over kS_n independent of the faithful exact ω? (Uses CF26 Lemma 3.1.2(3).)
2. **Step 2**: I ⊗ X is injective in Ind C for I injective and X ∈ C.
3. **Step 4, Claim 4.1**, the main item. It redoes 2610.04096 §3 (Lemma 3.2 through Thm 3.21) for infinite-dimensional kE_r-modules. Read §3 of `refs/2610.04096.txt` and check:
   - the claim that Lemmas 3.2–3.12 use no finite-dimensionality;
   - the filtered-complement argument replacing Lemma 3.13 / Prop 3.14;
   - the replacement of Nakayama in Prop 3.15 (injectivity and surjectivity of F̄, nilpotence of 𝔪);
   - part (2): Θ_λ(M) ≠ 0 ⇔ St ⊗ M not projective ⇔ M not free over k[c_{r−1}]/(c_{r−1}^p), for infinite-dimensional M. Is (iii) correct even for finite-dimensional M? Compare 2610.04096 Lemma 4.6.
4. **Step 5, Claim 5.1**: the Young-subgroup restriction via the bicomodule T_l. Is T_l really injective as a right C^{⊗l}-comodule (CF26 Lemma 3.1.2(2), §3.3.1 eq. (3.4))? Is the splitting equivariant for G_1 × … × G_l?
5. **Step 6, Proposition B**: second opinion on the whole argument. In particular: does one non-zero projective object force the injective hull of 1 to be a finite-length projective? Does the final exactness step need Step 3, or does CF26 Prop 5.2.4 suffice?
6. **Steps 7–8** (marked UNSURE): find the precise point where they fail or check them. They pass to a transcendental field extension K and then descend to k using finitely many simples.
7. **Step 9, Proposition D.**
8. **Step 10** (the three "naive fixes fail" examples): the Ver_9 ⊠ Rep C_3 example, the C_{p^2} socle-inclusion example, and the Rep G_a chain of tensor ideals J_n with ∩ J_n = 0.
9. **Sanity checks** (§4 of the answer). In particular the claim that for Ver_{p^∞}, M_n is projective for every n. (It appears in Step 10; locate and check it.)

## Context: the other attempt

An independent Claude attempt on the same brief is at `../../claude/answer.md`. Use it **only** to compare results on matching statements, not as an authority:
- Gemini's Claim 3.1 ↔ Claude's Theorem A, A.2–A.3.
- Gemini's Claim 4.1(2) ↔ Claude's Lemma A.5 and A.7–A.8 (Claude needs Lenzing's theorem where Gemini's Claim 4.1(1) would replace it).
- Gemini's (★) ↔ Claude's (b) / (F1).
- Gemini's Steps 7–8 (descent using finitely many simples) ↔ Claude's Theorem B and C.5 (descent over uncountable k; countable k left open).

Where they disagree, say which is right and why.

## What to deliver

Write your report to `review.md` in this directory (`review.md`):
1. A table: item number → verdict → one-line reason.
2. For every GAP or WRONG verdict, a precise account: the step, what fails, and a fix or counterexample.
3. Overall judgement: which of Gemini's Proposition B, Theorem C(1), Theorem C(2), Proposition D you would accept as stated, which with changes, and which not.
4. The comparison with the Claude attempt.
5. Do not invent citations, results or quotations. "I could not check this" is a valuable outcome; a confident wrong verdict is not.

Write only that one file. Do not modify any other file. Do not download anything unless a specific check needs a paper not in `refs/`; if so, put it under `downloads/` in this directory.
