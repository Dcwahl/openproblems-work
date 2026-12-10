# Referee report

[`carbon.md`](carbon.md) is a review by Gemini 4 Carbon (High), an AI model. It was given a summary of the claims: Proposition 1, Proposition 2, Corollary 3 step by step, and the certificate. It found no errors and called every claim correct. It re-derived the Corollary 3 algebra, (b − r)((3 + 8r)b − 5r), and the threshold r ≤ 1/4.

What we changed in response:
1. Finding 1 (ordering of a, b) concerned a slip in the summary we sent, not the README, which already had b ≤ w ≤ h ≤ a.
2. Finding 2: the Scope paragraph now says why H is self-adjoint for m > 0 (Kato–Rellich). Step 1 of the proof of Proposition 1 now spells out the density argument: a logarithmic corner cutoff in a disc r < r₀ < 1, localisation to the sides, and continuity of the trace.
3. Finding 3: step 5 of Proposition 1 now gives the compactness argument for μ_R(m) → λ_D.
4. Finding 4: g = sin(πt/h) was already defined in the README.
5. Finding 5: step 3 of Corollary 3 now restricts to m > 0, t > 0, notes that ψ blows up at t = 0, and extends by continuity of Δ at m = 0.
6. Finding 6: step 4 of Corollary 3 now states the range of b and both directions of the "exactly when r ≤ 1/4".
7. Finding 7: the certificate section now says the trial spinor is continuous, nonzero and may change with m, and explains why the boundary condition holds on whole edges. It also says that a fully rigorous version needs interval arithmetic, and that the test cannot succeed on rectangles.

Literature answers in the report (status of the Antunes–Freitas conjecture; whether the rectangle maximises λ₁(m) at fixed area and perimeter) agree with what we found. Its side remark about convex sets of given area and perimeter (Ftouhi–Lamboley) was not checked by us and is not used.
