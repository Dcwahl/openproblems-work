*Condensed by the main session from the referee's final message (a separate Claude Opus instance), 2026-12-14. The referee's scripts are in scripts/experiments/qone/refW/; logs are results/qone/refW_*.log.*

# Referee report (Opus), 2026-12-14: Theorem W, Proposition CB, Theorem H, Theorem C and the q = 1 Main Theorem

**Verdict: MINOR.** No mathematical error found. Every computational claim reproduces with the referee's own code.

## Fixes (all applied in PROOF_rational.md §3f and §1)
1. **The lattice-path convention.** In [CG1] (arXiv 1409.4378):
   - Def. 1.1 allows non-monotone domains.
   - Def. A.6 paths run from (0, y) to (x, 0) with x, y ≥ 0, possibly 0, and angles in (0, 3π/2).
   - The formula is Cor. A.12 (CGHMP's "A.5").
   So the regions are the Λ with 0 ∈ Λ ⊂ R²≥0, which is what lp_general computes. Add a fill lemma: c_k = min over all convex lattice Λ, translated, with Λ' = conv(Λ ∪ {0}); third-quadrant normals and axis edges cost 0.
   - Why it matters: for Ω = conv{(0,0),(1,0),(5,4),(4,4),(0,1)}, a formula requiring a non-degenerate axis segment would give c_1 = 4, but (2.7), G1 and the DP all give c_1 = 2.
2. **Lemma WB has no written proof.** Use Haase–Schicho (Amer. Math. Monthly 2009), Lemma 11: b ≤ b(1) + 9 ≤ i + 9 when P(1) is 2-dimensional, with equality iff P is a multiple of Δ. Then B = 2I + 2 gives I ≤ 7, and I = 7 would force P = kΔ, which is impossible. So I ≤ 6. Lemma M is their Lemma 8.
3. **Write out Lemma S.** If a vertex had |y| ≥ 2, the triangle conv((1,0),(2,0),v) would have area ≥ 1 and hence a 4th lattice point. That point would be interior and off the line.
4. **Theorem W, negative levels:** give a proof (k < 0 gives Q ≤ 0; k ≥ 0 gives Q < 1 + k/2 − pk(k+1)/2). Note that Theorem W is not needed for the Main Theorem, because Theorem H covers every width-2 domain.
5. **§1 needs one sentence on why integral weights give a lattice Ω:** 0 is a smooth vertex, so the translations are integral, and integral corner cuts keep vertices integral.
6. **The toric F_unc uses a float Fincke–Pohst bound.** Make it exact, or note the double coverage by classify.log (the exact (2.7) + Theorem G route).
7. **Proposition CB write-up.** Add the reduction lemma (a smooth fan with ±(0,1) gives F_a blown up at fixed points), and state a ≥ 0 and that the E_i are total transforms.

## Checked
- Lemmas W1–W2 and Theorem W by hand.
- The referee's own G1 knapsack: cap = H_p for p = 13..16, j = 0..3, t ≤ 12p+3 (2848 values, 0 mismatches).
- Lemma 1 for p ≤ 40.
- Negative-level points: 0 of 2.1M have Q > 0.
- Proposition CB by hand, plus 21,000 brute-force cases (a ≤ 6, n2 ≤ 4, n0 ≤ 2, p ≤ 9).
- Toric F_unc = H_p for all width-2 classes with p ≤ 5.
- enum2 read critically: complete.
- An independent strip enumeration (no Lemma M, no growth) reproduces Castryck's counts for I = 1..9. For B = 2I+2 it finds 7, 6, 2, 3 non-collinear classes at p = 3..6, 0 at p = 7..10, and 5I+1 width-2 classes. These are identical class by class to the agent's.
- The 18 exceptions: the shift identity, refinement invariance, F_unc ≤ H_p, and explicit (Lt) witnesses with m = p−1.
- The Main Theorem's logic.

Files: refW/thmW.py, cb.py, width2.py, strip_enum.py, exc.py, diag.py and common.py, with their logs.
