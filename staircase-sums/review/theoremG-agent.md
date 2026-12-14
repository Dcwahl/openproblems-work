*Condensed by the main session from the final report of the Claude Opus agent that found Proposition 1 and Theorem G, 2026-12-14. The full statements and proofs, with the referee's fixes, are in PROOF_rational.md §3d.*

# (6,8) and Theorem G: agent report, 2026-12-14

The main session checked Prop 1's derivation: OK.

## Notation
- Weights (b; b_1..b_n): positive integers with gcd 1.
- per = 3b − Σb_i, vol = b² − Σb_i², S(t) = (t² + per t)/(2 vol).
- Tri(D) = (D+1)(D+2)/2, τ(e) = e(e+1)/2.
- Q(D,e) = Tri(D) − Σ τ(e_i). The level is ⟨(D,e)⟩ = bD − Σ b_i e_i.
- Q is the Riemann–Roch χ on CP²#n(−CP²), and the level is A·w.

## Results
**Prop 1 (dual of CGHMP (2.7)). PROVED.**
- Statement: cap_X(t) = max{ Q(D,e) : (D,e) ∈ Z^{1+n}_{≥0}, ⟨(D,e)⟩ ≤ t }. So Lemma E is sharp.
- Proof:
  1. (2.7) and the disjoint-union formula give c_k ≤ t iff some (l_i) has c_{k+Σl_i}(B(b)) ≤ t + Σ c_{l_i}(B(b_i)).
  2. Replace l_i by τ(e_i), where e_i is the level of l_i. The capacity is unchanged and the index is smaller.
  3. c_j(B(b)) ≤ u iff j ≤ Tri(⌊u/b⌋) − 1.
  4. The set {k : c_k ≤ t} is downward closed, so cap_X(t) is the maximum.

**Lemma 2. PROVED.** For w on level L, with M = L + per/2 and v*(L) = (Mb/vol − 3/2; Mb_i/vol − 1/2):
- Q(w) = S(L) + C − g(w − v*)/2, where g = Σx_i² − x_0² is positive definite on ν^⊥.
- C = per²/(8vol) + (n−1)/8.

**Lemma 3. PROVED.**
- φ(L) = max_{level L} Q − S(L) is vol-periodic, by w → w + ν.
- C − gap0 ≤ φ ≤ C, with gap0 = Σ(b² − b_i²)/8. The lower bound uses Babai rounding in the basis u_i = b_i ε_0 + b ε_i.

**Prop 4. PROVED.** There is an explicit L0 beyond which the unconstrained maximisers lie in the orthant.

**Theorem G. PROVED from (2.7).** For any convex toric domain with primitive integral weights, monotone or not:
- cap_X(t) = S(t) + φ(t mod vol) for t ≥ t1, with t1 explicit.
- A priori closed form: L0 = ⌈vol(3/2 + R0)/b_min − per/2⌉, with R0 = (b/2)√(Σ(b² − b_i²)/vol).
- t1 = the least t ≥ max(L0, 1) with 2t − 1 + per ≥ vol·Σ(b² − b_i²)/4 and S(t) ≥ 1 + gap0 − C.

**Theorem 68. PROVED, computer-assisted.** For (6,8), weights (4;2,1,1,1,1), cap_X ≡ H_2 on Z≥0.
- The a priori onset is t1 = 70. The finite check on [0,77] was run to 400.
- Two exact methods agree: (2.7) with a certified window (exact for t ≤ 249), and Prop 1 by knapsack with a certified window.
- φ(r), r = 0..7: 1, 9/16, 1, 5/16, 1/2, 9/16, 1/2, 5/16. This equals H_2 − S.

**Conclusion. PROVED via Theorem P.**
- (L) holds; (R) holds, since c_7 = 8; (Lt) holds at v = 1, since c_1 = 2.
- So c_X(z) = (z+2)/8 on [2,3], c_X ≡ 1/2 on (2 − δ, 2], and (6,8) has no infinite staircase.

**Corollary G′. PROVED, computer-assisted.**
- Corollary P′ holds without monotonicity and without [W], using t1 from Theorem G.
- All 51 monotone q = 1 classes with per ≤ 26, plus (6,8), re-certified: 52/52 (certify_q1_G.py).

**Conjecture W.** cap ≡ H_p for W(p,j) = (p+j+2; p+j, 2^j, 1^4), for all p ≥ 2 and j ≥ 0.
- PROVED for 2 ≤ p ≤ 12 and 0 ≤ j ≤ 8 (99 vectors, family_check.py).
- 47 of the 52 classes satisfy cap ≡ H_p. The 5 with strict (L) somewhere: (4;1,1,1,1), (5;2,2,1), (5;2,1), (7;4,3), (5;1).
- Hint for a proof: W(p,j) → W(p,j−2) by the Cremona move on (p+j,2,2), and W(p,1) → W(p,0) by the move on (p+1,2,1). χ and A·w are Cremona-invariant, but the orthant is not.

## Inputs
- CGHMP (2.7) for convex domains, and the disjoint-union / ball capacities.
- Sharpness (CGHMP Prop 2.8).
- Packing stability and the proof of CGHMP Thm 1.13.
- Theorem P and Lemma B (§3c).
- c_k ∈ Z now follows from (2.7) directly.

## Scripts (stair5/onset68/)
capformula.py (library), identity_check.py, onset68.py, general_check.py, certify_q1_G.py, family_check.py, each with its .log.
- identity_check: Prop 1 = (2.7) on 23 domains (6 non-monotone), and = the DP on 12.
- general_check: Theorem G predictions on 99 domains (30 non-monotone). All OK.
