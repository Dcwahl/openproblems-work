*Condensed by the main session from the referee's final message (a separate Claude Opus instance), 2026-12-14. The referee's own scripts are in scripts/experiments/residual/refQ/.*

# Referee report (Opus), 2026-12-14: Theorem Q, (11;7,2,2,2,2) and the per <= 26 census

**Verdict: MINOR.** No errors found in Lemmas 1–4, Theorem Q, Corollary Q', the (11;7,2,2,2,2) certificate or any census decision.

**Corollary Q' via Theorem G works for q >= 2.** It needs only H − S non-decreasing along t → t + vol (Lemma 3's increments are 0 or 1). Theorem G's t1 is 117, 187, 273, 273 and 497 for the five classes. The checked ranges cover t1 + vol for all five, and the family p = 7..23 also passes (thmG_check.log, thmG_family.log).

**Fixes.**
1. Give the full Lemma 2 proof: (★); gain rows have x0 > 0; pair sums (t − pN)/q ∈ Z; β ≥ α; the e and g bounds in both fractional cases; x_z < 0 only shrinks e.
2. Lemma 2 needs integer t ≥ 0.
3. Case (iv): every loss row is empty. For n* < n < t/2p, s(n − n*) < s·tqm'/(pc) < s·q(q−1)m'/δ ≤ 1/(2q), and x0 ∈ (1/2q)Z.
4. Unpaired rows have x0 < 0 (strict).
5. Lemma 3 needs δ ≥ 0, stated in the lemma; the increment −1 occurs for δ < 0.
   - E0 increment: 2⌊t/2⌋ + 2pq + p + q + 1.
   - Even t: the L0 interval gains 2 at the top and loses 1 or 2 at the bottom, because 4pqn'/c ∈ [q, 2q] iff δ ≥ 0.
6. census.py should gate thmQ on δ ≥ 1, and range_scan should assert it. No result changes.
7. (L) rests on lp.dp being exhaustive. ech_convex gives upper bounds on c_k, so it can't certify (L). Independent confirmations: refQ/caps.py (own DP) equals lp.dp and (2.7).
8. Left side: c1 = 2q in all five classes, so c_X ≡ 1/(2q) on [1, a0].
9. Define k = #{(m,n) : m + nz < m' + n'z} for z ∈ (a0, a0 + ε1), and ε1 as the first crossing.
10. Corollary Q': Theorem G is the primary route; Wormleighton (doubled reading) is corroboration.
11. Family sources: family2.log for p ≥ 15 (family.log has a traceback at p = 19).
12. Remark: (17;13,4,2,2,2,2) is Cremona-equivalent to (15;11,2,2,2,2), with identical capacities.
13. Census dependencies: completeness of classes26.json, Theorem P, and §1–2.

**Checked.**
- Own brute force of Lemmas 1–3 with exact Fractions: 76 parameter sets, about 100k checks, 0 failures. The hypotheses are necessary (failures beyond s0, and at δ = 0).
- Own DP (caps.py) equals lp.dp and (2.7) on all five classes.
- Independent Theorem Q certificates for all five classes.
- certq and range_scan reruns are identical.
- Sweep sensitivity test.
- All 297 q ≥ 2 census records rechecked with the own DP, plus a deep spot-check of 5 random classes.
- Ω-perimeter = vol = 4pq.

Files: refQ/*.py and *.log.
