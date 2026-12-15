# End-to-end audit of the proof of CGHMP Conjecture 1.23 (rational convex toric domains)

> Repo note: the auditor's clarifications are applied in PROOF_rational.md §3i. Its script expcmp.py is in scripts/experiments/conj123/audit/. The paths lit/ and repo/ below refer to the auditor's working copies of the papers and of this repository.

Auditor: independent Claude (Opus) instance, 2026-12-15. I read CGHMP §1, §2.1–2.3, §4 (proof of Thm 1.13), §5.21 and §6 in lit/cghmp.txt; CG1 Def. 1.1, §2.2, Thm 1.2, Thm 2.1, App. A (Thm A.1 with its proof, Cor. A.3, Thm A.5, Cor. A.12) in lit/cg1.txt; Karshon–Kessler Lemmas 2.12–2.17 and §6 in lit/kk.txt; McDuff–Schlenk Thm 1.2.2 in lit/ms.txt; PROOF_rational.md (all of it), PROOF_T.md §1–2 and the T(2)/Remark 1 parts, and the statement and setting parts of PROOF.md and PROOF_integer.md, plus the main referee reports. I did not re-check lemma-internal algebra that already has a referee report, except where an interface depends on it. My one script is `scripts/expcmp.py`.

## (a) Verdict

As a chain of implications, the argument does prove CGHMP Conjecture 1.23 as CGHMP state it (lines 524–525: "If the ellipsoid embedding function of a rational convex toric domain has an infinite staircase, then its moment polygon is a scaling of a reflexive polygon"), for every rational convex toric domain in CGHMP's sense, monotone or not. It is conditional on PROOF.md and PROOF_integer.md. Three further qualifications are left out of the headline:
- It is also computer-assisted, through Theorem C and the 18 exceptional polygons.
- It relies on one literature lemma I could not check (Haase–Schicho).
- It relies on the AI-written §3f–3h, which no person has checked.

I found no MAJOR gap at any join. The case split is exhaustive. Every published result is used within its hypotheses, with one systematic exception that is fixable in a few lines:
- The chain takes its weight vectors from CGHMP's weight expansion (smallest AGL(2,Z) triangle).
- But the published theorems behind CGHMP (2.7) and (2.18), namely [CG1] Thm A.1 and Thm 2.1, are proved for [CG1]'s standard-position expansion.
- The two expansions differ for some domains, including non-monotone ones.
- Nothing in the chain needs the CGHMP expansion, so the fix is to use [CG1]'s.

All other issues are MINOR presentation gaps: steps argued by "as in …", a stronger form of CGHMP Thm 1.13 used without being stated, and a dependency statement that is incomplete.

**Critical path** (everything else in PROOF_rational.md is off it):
- §1: Thm 1.13, (6.3), Lemma E.
- §2: Lemma R, Corollary R, integrality.
- Thm 4: with PROOF.md and PROOF_integer.md.
- q = 1: Thm 6 = Lemma F (lattice paths) + Lemma S + Thm C + Thm H (with Prop CB and the reduction lemma) + the 18 certificates (Prop G1, Thm G, Cor G′) + Thm P(i)–(iii) (Lemmas A, C, D; Prop 5(a)).
- q ≥ 2: Thm 8 = Lemma F (fibre) + Lemmas H, O + Thm F(i)–(iv) + Thm T (Lemmas T1, T2, test classes D, D_L).
- The census, Thm 7, Thm Q, Prop FAM, Thm W, Prop 5(b), Wormleighton and Cor P′ are not needed.

## (b) The joins

| # | Join | Status | Where it is established |
|---|---|---|---|
| J1 | What is proved = Conj. 1.23 (same definitions) | OK | §3h Thm 8: "if a rational convex toric domain has an infinite staircase, its moment polygon is a scaling of a reflexive polygon". CGHMP's definitions: convex toric domain = Ω closed, convex, containing 0 in its relative interior (l. ~150; non-monotone allowed); rational = finite type with rational b, b_i (Def. 1.9); staircase = infinitely many non-smooth points (Def. 1.2); reflexive = one interior lattice point (l. 517). 1.23 has no converse. CGHMP's informal §6 version ("AGL-equivalent to one in Figure 1.10") is stronger and would also need their Remark 5.21 sketch; the repo correctly does not claim it. |
| J2 | Rescaling; integral weights ⇒ lattice polygon; per, vol ∈ N; vol ≡ per (mod 2) | OK (MINOR wording, issue 6) | §1 "With integral weights, Ω is a lattice polygon …" |
| J3 | Staircase ⇒ real root a0 ≥ 1, c_X(a0) on the volume curve, also for rational a0 | OK | §1 "CGHMP's proof of Theorem 1.13 does not use irrationality of a₀". Verified against CGHMP §4: Steps 0–4 nowhere use it; Step 3's "q_i must limit to infinity" holds for distinct rationals converging to any point. |
| J4 | (6.3) from c_X(a0) = √(a0/vol) | OK | §1 "Letting the scaling decrease to the volume bound". Only ECH monotonicity is needed, not the hard direction of Prop. 2.8. |
| J5 | Lemma E for every domain (replaces Wormleighton) | OK; uses only Step 1 of [CG1] Thm A.1's proof. Expansion caveat: issue 1 | §1 Lemma E, steps 1–7 (algebra re-derived) |
| J6 | Case split by r is exhaustive | OK | Thm 4 proof: r < 2 / r = 2 / r ∈ Z, r ≥ 3 (β ∈ N or not) / r ∉ Z with r² − 4 non-square / r ∉ Z with r² − 4 a square. r is rational because per, vol ∈ N; r ∉ Z with a real root forces r > 2. Also checked: β ∈ N ⟺ Ω is a scaling of a reflexive polygon, because 0 is a vertex of the primitive Ω. |
| J7 | Hypotheses of PROOF.md and PROOF_integer.md match the branches | OK | PROOF.md Notation: "r = p/q … q ≥ 2 and r > 2 … D = p² − 4q² … not a perfect square". PROOF_integer Thm 3: "per ∈ N … r ∈ Z, r ≥ 3 … β ∉ Z". d(n·per) = 1 − S(n) matches CGHMP (6.15) with the k = 0 offset. |
| J8 | Rational a0 ⇒ Corollary R, or the residual family at primitive scale | OK | §2 Lemma R, Cor. R, and "Only m = 1 survives" (arithmetic re-checked) |
| J9 | Residual q = 1 ⇒ no staircase (Thm 6) | OK, computer-assisted | §3f: Pick gives I = p; p ≥ 2; Thm C; Thm H; the 18 polygons; Thm P(iii) |
| J10 | Lattice-path formula for non-monotone Ω, and AGL invariance | OK | §3f Lemma F. [CG1] Def. A.6 allows angles in (0, 3π/2), and [CG1] Thm A.1 Step 4 truncates in the same way. |
| J11 | "Every limit point of singular points is a0" (used in P(iii), Q(4), F(iv)) | OK, but only by reference (MINOR, issue 3) | CGHMP §4 Step 0 and Step 4 |
| J12 | (6.3) ⟺ W ∈ C̄ ⟺ W ~ F | OK, modulo issue 1 (which expansion [CG1] Thm 2.1 applies to) and issue 5 | §3g Lemma F |
| J13 | Thm F(i)–(iv) hold for every domain, monotone or not | OK. Right side written out; left side is "the same" (issue 4, can be bypassed) | §3g Thm F |
| J14 | Thm T delivers F(iii)'s hypotheses on both sides | OK | §3h: (★), and "some summand is ≤ −2". I checked that the sum is non-empty (otherwise D = D_0F, and G·D = 2D_0 ≠ 1) and the arithmetic of the 1/(4p(2pq−1)) gap. |
| J15 | T(2) and F(ii): no circularity | OK | F(ii) uses only F(i), c_X(a0) = 1/2q (from (6.3) by [CG1] Thm 1.2) and monotonicity (CGHMP Prop. 2.1(1), valid for any X). T(1) and Remark 1 do not use F(ii). |
| J16 | q ≥ 2 and (6.3) fails ⇒ no staircase | OK | PROOF_T Cor. 1 proof |
| J17 | Dependency statement of the final theorem | GAP (MINOR, issue 2) | Header: "assuming PROOF.md and PROOF_integer.md" |

## (c) Issues and fixes

**1. Which weight expansion (MINOR; the only interface issue with literature content).**
- *The two definitions.*
  - CGHMP (l. 247–257 and footnote 3) define the negative weight expansion using the smallest AGL(2,Z) b-triangle, with real translations.
  - [CG1] §2.2 uses the standard triangle at the origin and the concave expansions of the two corner regions.
- *What [CG1] proves, and for which expansion.*
  - [CG1] Thm A.1, which is CGHMP (2.7), and [CG1] Thm 2.1, which is CGHMP (2.18), are proved for [CG1]'s expansion.
  - Step 1 of the proof of Thm A.1 reads: "By the definition of the weight expansion, there is a symplectic embedding X_Ω ⊔ (⊔ int B(b_i)) → B(b)." That is the Traynor embedding for the standard-position triangle.
- *Where the two differ.*
  - **Quadrilateral.** For Ω = conv{(0,0),(1,0),(2,1),(0,1)}, CGHMP's minimal triangle is conv{(0,−1),(0,1),(2,1)}, which pokes below the x-axis, so CGHMP's expansion is (2;1). [CG1]'s expansion is (3;2,1,1).
  - **Hexagon.** For the hexagon placed at a vertex, conv{(0,0),(1,0),(2,1),(2,2),(1,2),(0,1)}, CGHMP's expansion is (3;1,1,1) and [CG1]'s is (4;2,2,1,1). Every smooth-vertex placement of the hexagon is non-monotone. In the hexagon case no placement makes CGHMP's triangle the standard one, so CGHMP's (2.7) for (3;1,1,1) is not literally [CG1] Thm A.1.
- *What the repo does.* It says "weights from CGHMP's expansion" (§3c Setting; §3d Notation; PROOF_T §1 "primitive integral negative weight expansion A"). Lemma F (fibre) (a)⇒(b) then applies [CG1] Thm 2.1 to those weights.
- *Numerical check.* `scripts/expcmp.py` computes cap_X(t) by Proposition G1. The two expansions give identical cap for both examples for t ≤ 10, and are consistent with a partial lattice-polygon enumeration. The repo's referee checked (6,8) and six other non-monotone domains. So I have no counterexample, but there is also no proof in the chain or in CGHMP.
- *Fix.*
  - Define A as [CG1]'s §2.2 expansion of Ω in its given placement. Then:
    - per = 3b − Σb_i is still the lattice perimeter and vol = b² − Σb_i² is still twice the area;
    - gcd = 1 ⟺ Ω is primitive (see issue 6);
    - A ∈ C̄ by [CG1]'s Traynor embedding.
  - Lemma E, Proposition G1 and Theorem G, Lemma F (fibre), Theorem F and Theorem T never use minimality of the expansion. Theorem T's hypotheses are only "integral, b_i ≥ 0, A² = 4pq, c_1(A) = 2(p+q), W ~ F". So all of them apply verbatim.
  - Theorem 6's width-2 part is weight-free (Lemma F, Theorem H). For the 18 polygons, the exact route ("Proposition G1 and Theorem G … for the weights of every smooth-vertex placement") should state that it uses standard-position weights.
  - Alternatively, prove that the two expansions are Cremona-equivalent and give equal (2.7) sequences. But that is not needed.

**2. The final theorem's dependency list is incomplete (MINOR).** Theorem 8 and the README say "assuming PROOF.md and PROOF_integer.md", and the header says "Every other input is published". The proof also depends on:
- *Computer verification.*
  - Theorem C's exhaustive enumeration: two exact enumerations, needed for "exactly 18".
  - The certificates for the 18 polygons. Only the weight route is exact; the weight-free route "uses a floating-point Fincke–Pohst bound with a safety margin".
- *Haase–Schicho, Amer. Math. Monthly 2009, Lemma 11 (B(P) ≤ B(P^(1)) + 9).* It is not in lit/ and I could not check it. It is what makes Theorem C a finite problem (I ≤ 6).
- *Further literature:* Buse–Hind–Opshtein strong packing stability (inside CGHMP Prop. 2.1(4)); Li–Li and Li–Liu via KK §6 (1)–(2); McDuff's sharpness for packings of a ball.

Fix: list these in the Theorem 8 statement. Also mark Theorems C and 6 as computer-assisted in the headline.

**3. A stronger form of Theorem 1.13 is used but never stated (MINOR).**
- *The problem.*
  - Theorem P(iii), Theorem Q(4) and Theorem F(iv) all need "every limit point of singular points of c_X equals a0".
  - CGHMP's Theorem 1.13 says only "it accumulates at a0".
  - The repo cites "the proof of CGHMP Thm 1.13 (§4, Steps 3–4 …)".
- *Why the claim is true.*
  - Step 0: "if z∞ is a limit of singular points z_i, then c_X(z∞) lies on the volume curve".
  - Step 4: for an arbitrary such z∞, "we must have a0 = z∞".
  - CGHMP omit the right-hand limit as "completely analogous".
- *Fix.* State it as a lemma: "Lemma Z (CGHMP §4, Steps 0–4). If z∞ ∈ [1, ∞) is a limit of singular points of c_X, then z∞ = a0 and c_X(z∞) = √(a0/vol)."
  - Cite Step 0 as well as Steps 3–4.
  - Note CGHMP's omitted right-hand case.
  - Note that the argument is unchanged for rational a0.
  - Then replace the three "as in Theorem P(iii)" arguments by "Prop. 2.1(4) + Lemma Z".

**4. The left side of Theorem F(iii) is argued only by analogy, and it can be bypassed (MINOR).**
- *The problem.* The left-side proof is one line: "Left side: the same, with φ = 2qs(1 + 2pκ) …". The flip construction is the most intricate constructive step in the q ≥ 2 case.
- *A shorter route.* With Theorem T(2) (κ− = 0):
  - Theorem F(i) gives c_X(a0 − s) ≥ 1/2q.
  - Monotonicity gives c_X(a0 − s) ≤ c_X(a0) = 1/2q.
  - So c_X ≡ 1/2q on a left neighbourhood, and no left-side packing construction is needed.
  - T(2) uses F(ii), which uses only F(i) and monotonicity, so this is not circular (J15).
- *Fix.* Use this route in Theorem 8, and keep Remark 1 plus the analogy only as a cross-check. Otherwise, write the left-side flip out in full.

**5. "(6.3)" is defined over T ∈ N, but Lemma F reads it as "for all k" (MINOR).**
- §1 defines (6.3) as cap_E(T) ≥ cap_X(T) for T ∈ N.
- Lemma F (fibre) writes "(a) (6.3), i.e. int E(2q,2p) ↪ int X".
- The two readings are equivalent only because every c_k(X) is an integer (lattice-path formula). That fact is stated only in Lemma C.
- Fix: one sentence in §1, saying that (6.3) for T ∈ N is equivalent to c_k(E(u,v)) ≤ c_k(X) for all k. This uses c_k(X) ∈ Z and setting T = c_k(X).

**6. The primitive-scaling paragraph is terse (MINOR).**
- *What is wrong.*
  - "CGHMP's AGL(2,Z) moves have integral translations" is asserted, not argued. CGHMP allow real translations, and the minimal triangle need not have 0 as a vertex (issue 1 example).
  - The converse direction is also needed and not stated. Lemma E step 6 and Lemma G3 use gcd = 1 to solve bδ − Σb_iε_i = t. That needs "Ω/g a lattice polygon ⇒ g divides every weight", so that gcd = 1 ⟺ Ω primitive.
- *Correct argument.*
  - Every edge of the final polygon has a primitive integral direction and an integral lattice length. Lengths are sums and differences of b and the b_i; this still holds when a cut is degenerate.
  - 0 is a vertex, so every vertex is integral.
  - Conversely, the support numbers of a lattice polygon in integral directions are integers. So the expansion of a lattice polygon is integral, whichever convention is used.

**7. Cosmetic.**
- "What this leaves" says "Theorems 4 and 6 and Proposition 5 together give". Proposition 5 enters only through Theorem P(iii).
- The status of each section mixes critical-path and census material. A one-page "proof of Theorem 8" that lists only the critical-path items above would make the dependency graph checkable.

## (d) What would worry a human referee

1. **Everything after Theorem 4 is AI-written and AI-refereed.** That includes Lemma F, Theorem H with Proposition CB, Theorem F's flip construction, and Theorem T, which was written by Gemini in one pass. The parts I would ask a specialist to read line by line:
   - Theorem F(iii) steps 3–4: the pairing and flip, and "reduced and non-negative ⇒ in C̄". The evidence besides the proof is exact checks at three values of s.
   - The reduction lemma before Theorem H. Its proof is a three-line sketch ("b_i = 1 at the end of a maximal run").
   - Lemma T2(a) and the test classes D and D_L. These rest on Karshon–Kessler positivity and the sign bookkeeping of Lemma T1.
2. **"As in" arguments on the critical path:**
   - Theorem Q(4) and Theorem F(iv) say "as in Theorem P(iii)" (issue 3).
   - Corollary G′, used for the 18 polygons: "The proof is the same as steps 2–4 of Theorem 68".
   - Theorem F(iii), left side: "the same" (issue 4).
   - Lemma F (fibre) (b)⇒(a) is reused for E(1, z) in F(iii) step 5.
   Each is plausibly correct, but each is a place where a human would demand the text.
3. **Expansion conventions (issue 1).** A referee who knows [CG1] will notice that CGHMP (2.7) is cited for an expansion that [CG1] does not treat. The repo inherits this by saying "weights from CGHMP's expansion". It is easy to avoid.
4. **Theorem C's finiteness depends on Haase–Schicho**, and "exactly 18" depends on enumeration code. The agreement with Castryck's counts (16, 45, 120, …) is good evidence, but it is still a computer proof.
5. **CGHMP-internal looseness that the chain inherits:**
   - Proposition 2.8 is stated for closed E(1, a) ↪ λX, while [CG1] Theorem 1.2 is interior to interior. The chain uses it only through the infimum (2.10) and Lemma C, where the difference disappears. That is fine, but worth one sentence.
   - CGHMP's (2.18) cites [CG1] Theorem 2.1 for its own expansion (issue 1).
   - The proof of Theorem 1.13 omits the right-hand limit (issue 3).
6. **Statement hygiene.** The README and §3h correctly claim only the implication in 1.23, not the classification "exactly the twelve polygons of Figure 1.10". Keep it that way: the classification also needs CGHMP Remark 5.21's "straightforward modification" for (3;1⁵), which has r = 2 and a0 = 1 and falls in the r = 2 branch of Theorem 4. That is only a sketch in CGHMP.

## Checks run

- `scripts/expcmp.py` computes cap_X(t) by Proposition G1, a brute-force orthant maximum, which is the dual of (2.7).
  - It compares the CGHMP and [CG1] expansions of two non-monotone polygons, the quadrilateral (2;1) vs (3;2,1,1) and the hexagon (3;1,1,1) vs (4;2,2,1,1), for t ≤ 10. They are identical: [1,2,3,5,7,9,12,15,18,22,26] and [1,1,2,3,4,5,7,8,10,12,14].
  - It also runs a partial lattice-polygon enumeration, a lower bound on cap, which agrees where it is complete.
- By hand: Lemma E steps 1–7 including the asymptotics; the §2 integrality argument (m = 1); the Theorem 4 case split; β ∈ N ⟺ Ω is a scaling of a reflexive polygon; Pick's formula in Theorem 6 (I = p); Lemma S; W² = 0 and c_1(W) = 2; the residual invariants of (5;1), (4;1⁴) and (11;7,2⁴); Theorem T's closing inequality and the non-emptiness of (★).
