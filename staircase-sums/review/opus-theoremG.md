*Condensed by the main session from the referee's final message (a separate Claude Opus instance), 2026-12-14. Paths are relative to the working folders the agents used; the scripts named are in scripts/experiments/residual/ (and refQ/ for the Theorem Q referee's own code).*

# Referee report (Opus), 2026-12-14: Prop 1, Theorem G, Theorem 68, Corollary G'

**Verdict: MINOR.** All the mathematics is correct. Fixes:

1. **Lemma 3 lower bound.** Use Babai *nearest-plane* (Gram–Schmidt with respect to g on A^perp), not coordinate rounding.
   - Coordinate rounding fails the bound for 9/11 vectors. Examples: (3;1,1) gives 9/4 > 2; (6,8) gives 10 > 9.
   - The u_i span A^perp over R; for (6,8) they generate a sublattice of index 256. The bound g(w − v*) ≤ ¼Σg(u_i*) ≤ ¼Σ(b² − b_i²) stands.
2. **Prop 4's L0.** State it as the least L satisfying both conditions. The closed form is only an upper bound: 49 vs 57 for (6,8). Both give t1 = 70.
3. **cap(0) = 1 (c_1 > 0) is an input.** It is automatic for genuine domains, so Theorem G, Theorem 68 and Corollary G' are fine.
   - It fails for some non-realised weight vectors: (3;2,2), (4;3,2) and (5;4,2) have c_1 = 0.
   - Conjecture W instances: either restrict to realised vectors, or argue via Cremona reduction to (p+2; p, 1^4). That vector is reduced and non-negative, so ball packings give c_1 > 0.
4. **§3c Theorem P setting.** Make it "monotone or not" (the referee agrees Lemmas A–D and Theorem P (i)–(iii) don't use monotonicity). Corollary P' cites G'. Move (6,8) to settled.
5. **Robustness remark for (6,8).**
   - The standard-position expansion is (6;4,2,2,1^4) = W(2,2), Cremona-equivalent to (4;2,1^4), with the same cap.
   - A general lattice-path DP over all convex lattice polygons in the quadrant (no weight expansion), on Ω = conv{(0,0),(2,0),(4,2),(0,1)}, equals H_2 for t ≤ 96.
   - CGHMP's convex toric domains (§1, after [CG1, Def 1.1]) are not required to be monotone. Their footnote 9 applies (2.7) to a non-monotone quadrilateral.
6. **Bookkeeping.**
   - identity_check covers 18 distinct domains (12 monotone and 6 non-monotone), not 23.
   - general_check's non-monotone rows are 30 random polygons, 5 named domains and (6,8).

**Checked.**
- Prop 1 line by line; own (2.7) vs brute force Prop 1 agree on 25 random vectors.
- Lemma 2 symbolically for n = 1..5.
- Exact max(C − φ) on 8 vectors; for (6,8) it is 3/4.
- Theorem G with own code on 11 domains.
- Reruns of onset68.py and certify_q1_G.py (52/52) are identical to the logs.
- c_7 = 8 and c_1 = 2 from the general DP.

Files: refG/lemma_checks.py, lp_general.py (+ lp_general96.log), thmG_indep.py, thmG_rest.py, and rerun logs.
