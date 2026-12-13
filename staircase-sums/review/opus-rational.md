# Referee report: PROOF_rational.md (Theorem 4) (Opus subagent, 2026-12-13)

Saved by the main session from the agent's final message, lightly condensed. The fixes are applied in PROOF_rational.md, PROOF_integer.md and README.

**Verdict: correct, with fixable gaps.** Lemma R, Corollary R, the residual-case arithmetic and the case split are correct, and the referee checked them numerically.
- One major gap: Wormleighton's Theorem 5.11 does not cover every CGHMP rational convex toric domain.
- The fix, Lemma E, is short and self-contained.
- With it, "Conjecture 1.23 holds outside the residual family" is proved, conditional on PROOF.md and PROOF_integer.md.
- The residual family is genuinely out of reach of the §6 method.

1. **MAJOR (fixed by Lemma E).**
   - CGHMP's convex toric domains are any closed convex Ω ⊂ R²≥0 containing the origin, so edges of positive slope are allowed. Wormleighton's Def. 5.1 requires the boundary off the axes to be the graph of a concave **non-increasing** function. His Theorems 5.6 and 5.11 are proved only for that class.
   - Brute-force enumeration finds (per, vol) realised only by non-monotone polygons: (4,4) (the reflexive quadrilateral (3;1,1,1,1,1)), (6,8) (residual, e.g. (0,0),(2,0),(4,2),(0,1), weights (4;2,1,1,1,1)), (8,16) and (12,36) (a0 = 1, Corollary R needed).
   - Lemma E: for integral weights with gcd 1, cap_X(T) >= S(T) - C for all large T. It follows from CGHMP (2.7) alone, by choosing D = db + delta and e_i = d b_i + eps_i with b delta - sum b_i eps_i = t.
   - Numerically, the bound is <= the exact cap, and LB - S(T) is periodic. Checked on E(3,4), (6,8), (8,16), (12,36) and per = vol = 4.
2. **MINOR: Wormleighton's first display is a misprint.** "cap(i + lambda x) = ehr(x) + gamma_i" is false for i != 0; it should be #((P_i + xOmega) cap Z^2) as in his Prop 4.21. The display (clubsuit) is correct.
   - Normalisations confirmed: 4 vol_W = 2 vol_CGHMP; l(dOmega) = per including the axis edges; the period equals vol_CGHMP. Checked on B(1), P(1,1), E(1,2), E(3,4), (3;1), (3;1,1), (4;1) and (3;1,1,1,1,1).
   - CGHMP footnote 9's Gamma is reproduced. The linear coefficient is the same in every residue class.
   - Primitivity is essential: the control 2E(1,2) has a -T/8 deficit on odd T.
   - Integral weights imply that Omega is a lattice polygon (needed for Pick).
3. **MINOR: the m | 2 step missed the case 4 | m.** That case is impossible too. m = 2 is killed more simply by vol ≡ per (mod 2).
4. **MINOR to moderate: the residual case cannot be closed by Gamma.** The exact ECH inequality c_k(E(2q,2p)) <= c_k(X) was checked for k < 2000-3000 on every residual weight class with per <= 16 (monotone), plus (6,8).
   - 22 of 30 classes satisfy (6.3). These include every class with integer a0 (3,4,5,6,7), a0 = 3/2, (6,8), and some classes with a0 = 5/2 and 4/3.
   - 8 classes fail at k <= 2.
   - E(3,4) = (4;1,1,1,1) is itself residual (per 8, vol 12, a0 = 3). (6.3) holds for it, and it has no staircase by Cristofaro-Gardiner's ellipsoid classification.
   - The family contains infinitely many ellipsoids, e.g. E(2k+1, 4k), E(7,12), E(16,21).
   - Closing the residual case needs a local analysis of c_X near a0.
5. **MINOR (overstatement).** "Uses only published results" was wrong: the result is conditional on PROOF.md and PROOF_integer.md.
6. **MINOR.** The Check table mixed realisable and non-realisable rows: (15, 3/2) has the wrong parity; rational.py's (7, 3) has non-integer vol; (6, 2) is realised only by non-monotone domains.

**Verified correct.**
- (6.3) for rational a0: CGHMP's proof of Theorem 1.13 never uses irrationality, and Prop 2.8 holds for every real a.
- The convention for a0 (r < 2: no real root; r = 2: double root 1; r > 2: one root > 1).
- Lemma R: the Popoviciu bookkeeping.
- Corollary R: d <= -LT/(6pq) + O(1).
- The residual arithmetic, and that r = 2 gives a reflexive polygon.
- The residual family is never a scaling of a reflexive polygon.
- The case split is complete.

**Literature (recollection, no web check).**
- Cristofaro-Gardiner, *Special eccentricities of four-dimensional ellipsoids* (2022): Conjecture 1.23 for ellipsoids.
- Magill-Pires-Weiler (arXiv:2308.08065): one-point blowups of CP^2.
- The referee knows of no general proof of Conjecture 1.23, and no general exclusion of rational accumulation points. It cannot rule out preprints from 2025-26.

**Scripts** (scripts/experiments/conj123/): ech.py, check_cap.py, genweights.py, nonmono_checks.py, residual.py, general_polys.py, corR_check.py, lemmaR.py, worm_display.py.
