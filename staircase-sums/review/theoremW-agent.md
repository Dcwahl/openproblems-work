*Condensed by the main session from the final report of the Claude Opus agent that found Theorem W, Proposition CB, Theorem H and Theorem C, 2026-12-14. The statements and proofs, with the referee's fixes, are in PROOF_rational.md §3f. The scripts are in scripts/experiments/qone/.*

# Conjecture W and the q = 1 residual family: agent report, 2026-12-14

The main session checked Lemmas 1–2, Theorem W and Proposition CB by hand: OK.

## Notation
- P_l(k) = (k+1)(2l+2−pk)/2.
- H_p = ehr_p − D + δ (§3c).

## Results
**Lemma 1. PROVED.** Let M = ⌊L/2p⌋ and l = ⌊L/2⌋. Then H_p(L) = max_{k∈Z} [P_l(k) − [L even]⌈k/2⌉], attained at k = M. H_p is non-decreasing, and H_p(0) = 1.

**Lemma 2. PROVED.** For W(p,j) = (p+j+2; p+j, 2^j, 1^4), with no sign condition on the variables: F_unc(L) = 1 + max_k Φ_L(k), where Φ_L(k) = [(k+1)(L−pk) + k]/2 − ε, and ε = 0 iff k and L are both even (otherwise ε = 1/2).
- Proof: substitute k = D − e0; the f-terms then turn p+j into p, and the g-terms give ⌊k²/4⌋/2 with a parity rule.

**Theorem W. PROVED.** cap_{W(p,j)} ≡ H_p for all p ≥ 2, j ≥ 0, via Proposition G1.
- Orthant points of negative level have Q ≤ 0.
- An explicit orthant point at level t attains H_p(t).
- Corollary: cap(0) = 1, c_1 = 2, c_{3p+1} = 4p.

**Proposition CB (conic bundles). PROVED.** Let Y be F_a blown up in fibres, and w = 2S + kF − Σβ_i E_i with β_i ∈ {0,1,2}, w² = 4p and −K·w = 2p+2. Then n_1 = 4, and max{χ(A) : A·w = L} = H_p(L) for L ≥ 0.

**Theorem H (width-2 polygons). PROVED.** For lattice polygons Ω with lattice width 2, B = 2p+2 and 2A = 4p:
- |Λ∩Z²| ≤ H_p(ℓ_Ω(Λ)) for every convex lattice polygon Λ. This is (L) via the lattice-path formula, monotone or not.
- (R): take Λ = Ω.
- (Lt), m = 1: take Λ = a segment orthogonal to the width direction, which gives c_1 ≤ 2.
- Proof: use a toric P¹-fibration on a common refinement. Pick's theorem gives χ(D_Λ) = |Λ∩Z²|, and D_Λ·D_Ω = ℓ_Ω(Λ).

**Theorem C (classification). PROVED, computer-assisted.** A lattice polygon with I = p ≥ 2 and B = 2p+2 either has lattice width 2 (interior points collinear) or is one of 18 polygons with p ∈ {3,4,5,6}. Their weight vectors are (4;1^4) ×7, (5;2,2,1) ×6, (5;2,1) ×2, (7;4,3) ×2, (5;1) ×1.
- Lemma S: collinear interior points imply a strip of width 2.
- Lemma M: P ⊆ Q(−1).
- Lemma G: growth by one point.
- Lemma WB: width ≥ 3 implies I ≤ 17 (elementary). Haase–Schicho would give I ≤ 7.
- The enumeration covers non-hyperelliptic polygons with I ≤ 17. Polygon counts for i = 2..9 match Castryck's table.
- The 18 polygons all satisfy (L), (R) and (Lt), weight-free: toric F_unc ≤ H_p on one period [0, 4p), plus the shift A → A + w. A lattice-path DP gives (R) and (Lt).

**Main Theorem. PROVED, given the inputs.** No rational convex toric domain in the residual family with q = 1, monotone or not, has an infinite staircase. Moreover c_X = (z+p)/(4p) on [p, p+1].

## Verified numerically
- Width-2 classes number 5p+1 (p ≤ 13).
- Monotone weight vectors are exactly W(p,j), 0 ≤ j ≤ max(0, p−4).
- Toric F_unc = H_p for all 462 width-2 classes.

## Conjectures
- cap ≥ H_p for every width-2 domain.
- Every width-2 domain has a weight expansion W(p,j).

## Scripts (stair5/familyW/)
- wclosed.py: Lemma 2 = H_p for p ≤ 40; exhaustive F = H_p, 966 cases; explicit point, 81,664 cases; negative-level points, 9.2M.
- conic.py: Proposition CB, 1536 cases.
- polylib.py.
- polyenum.py: hyperelliptic polygons and Castryck counts.
- enum2.py: I ≤ 17, 18 polygons.
- filtercheck.py.
- classify.py.
- hyper_extra.py.
- toric.py, toric_check.py.
- lt_check.py.
