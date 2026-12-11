# Responses to the referee report

The report (see [carbon.md](carbon.md)) found the reduction, the block formula, the renormalisation and all 68 certificates sound. Its numbered findings:

1. Reduction, direction, k = 0 offset, and integrality of T = n·per: verified, no change needed.
2. Assumption 6.5 needs r ≥ 2: fixed. The README now notes that a staircase forces a₀ real and positive, hence r ≥ 2.
3. Notation clash in (6.15): fixed. The README now writes d(n·per) = 1 − S(n).
4. CGHMP's "for all T" should be "for all large T", and only the forward direction (6.1) ⟹ (6.3) is needed: the README already used "large T". No change needed.
5. Block formula, mean zero, distinct jumps: verified, no change needed.
6. Certificate logic (a)–(d): verified. Added the suggested sentence on interpolating the running maximum between h_j and h_{j+1}.
7. Code audit: no bug affects the 68 certificates. No change needed.
8. The primitivity test overflowed int64 for q ≥ 9 and used power nc instead of the Wielandt bound: fixed. It now uses Boolean repeated squaring past nc². Only q ≤ 6 appears in the table, so no certificate was affected.
9. The status did not require λ₊ > 0 > λ₋ and primitivity: fixed. The status is now "certified" only if both hold.
10. Dead code: removed. A2 is now an integer matrix.
11. "Closed form" overclaim for c±: fixed using the referee's suggestion. ρ is now computed exactly as 1/(product of the Rauzy scale factors over the period), a unit of Q(√D). It is checked against the numerical Perron root and shown exactly in the table. Examples: 23 + 4√33 for r = 7/2, and (11 + 3√13)/2 for r = 7/3, matching the referee's values.
12. The value list needs "lowest terms, q ≥ 2": fixed.
13. Wording on the period of the sums: fixed. s is periodic, A^P s = s, checked from the start.
14. "Optimally ±O(log n)": verified, no change needed.
15. Literature. The referee is not aware of any one-sided result after Duke. It mentions that Conjecture 1.23 is known for some families (rational ellipsoids, one-point blowups of CP²); the README cites only what CGHMP itself states. Boshernitzan–Carroll is the reference for periodicity, which we use only as context.
16. λ₋ = −λ₊: the referee proposed a mechanism for the odd-period case (a mirrored state halfway through the period) and a sketch for the general case. We have not checked either. We note one gap: the mirror y → 1 − y turns right Rauzy induction into left Rauzy induction, so the words after the half-period are not obviously the mirrored words. Recorded in the README as an open lead.
