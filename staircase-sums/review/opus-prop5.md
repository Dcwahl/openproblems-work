# Referee report (Opus, 2026-12-13): PROOF_rational.md §3b, Proposition 5

**Verdict: MINOR.** Proposition 5(a) and 5(b) are correct. The exact check reproduces with independent lattice-path capacities.
- verify_rows.py, all_dp.py: all 72 classes and 447 domains.
- Tally 28 fail, 16 both, 28 left-only.

## Issues
1. **Standing assumption.** State c(a0) = 1/(2q) in the proposition. It holds under a staircase (Thm 1.13), or if (6.3) holds for all k (by sharpness).
2. **Weaken to "≤".** Write c_k(X) ≤ 2qm and c_k(X) ≤ 2pn; equality is then automatic. ech_convex truncates l < 12K, so it gives a rigorous upper bound for c_k(X), and every certificate becomes rigorous.
3. **Generalise (b).** Use the last index k with N_k(a0) = n·a0, for any n ≥ 1. The representations of n·a0 are (jp, n−jq), and the largest value just right of a0 is (0,n) with value na.
   - Unified statement: a tight last index at value v gives left rigidity iff v ∈ Z, and right rigidity iff v ∈ a0·N.
   - This closes nothing new: in the open classes c_k − 2pn = 1 (or alternating 1, 2) for every n tested (gen_right2000.log).
4. **Local finiteness.** Add "only finitely many pairs have m' + n'a0 ≤ m+1" to justify "still exceed".
5. **Wording.** Say "(6.3) holds for k < 2000 (1500 for (6,8))". The cutoff does not affect any conclusion.
6. **"What is not proved".**
   - (11;7,2,2,2,2) at a0 = 7/2 is also open on the descending side.
   - The ball comparison is wrong: (a+1)/3 crosses the volume curve, it is not tangent.
   - The tangent claim is true for q = 1 only. There, the best right-side obstruction for k < 2000 is (a+p)/(4p) at a = p + 2^-j.
   - (11;7,2,2,2,2) gives (a+3)/26, and 31·H_{11/31} gives (1+a)/82.
7. **Literature.**
   - (5;1) = 5·H_{1/5}: no staircase, by BHMMMPW (arXiv 2010.08567) Thm 6 / Thm 94. There c = 1/2 on (6−ε, 6] and (z+6)/24 on [6, 6+ε). Their left side is Prop 5(a) with m = 5.
   - The (4;1,1,1,1) class contains E(3,4) and is settled by Cristofaro-Gardiner (concave into convex, §2.5). c_X depends only on the weights.
   - The special rational Hirzebruch b_i lie in the residual family: (31;11), (179;59), (1045;349), and so on. MPW (arXiv 2308.08065) Thm 1.2.1 excludes their staircases. The referee checked (31;11): (a) holds at m = 29, (b) fails, and the right-side line is (1+a)/82.
   - So 27 classes stay open at per ≤ 20, not 29.
8. **A route for q = 1** (BHM §4.3 pivot).
   - Let d~(t) = cap_{E(2,2p)}(t) − cap_X(t), and d(t) = ceil(t/(4p)) for even t, 0 for odd t.
   - BHM need d~ ≥ d, except d~ = d−1 on residues where their refined bound U ≤ D−1 applies.
   - For (5;1) this reproduces Claim 97: the exception is t ≡ 10 (mod 24).
   - In all 27 q = 1 classes, d~ − d ≥ −1, and −1 occurs only on even t with 0 < t mod 4p < 2p. These are exactly the residues where the transcribed pairing leaves the middle point unpaired.
   - d~ − d is eventually periodic mod 4p, so this is a finite check per class once periodicity has an explicit onset. The general-p transcription of U ≤ D is not yet verified line by line.

Scripts and logs: scripts/experiments/residual/ (lp.py, verify_rows.py, all_dp.py, gen_right2000.log, right_slopes.log, pivot.log, hirz.log, bhm_txt/bhm.txt).
