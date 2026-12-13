# Referee 2: Step 5 (the arithmetic input) and the extension to Galois pairs

*Opus subagent, 2026-12-13. The main session saved this from the agent's final message, because the agent's own file write was blocked.*

## Verdict

- **Step 5 is correct.** It only needs o(log M) along M = qH_j, and the argument below gives O(1).
- **Step 5 no longer needs Beck.** Below is a self-contained, roughly one-page proof of Beck's mean formula, for every M and every bounded-type α.
- **Lemmas 7 and 8 (the extension to all Galois pairs) are correct.** Lemma 8 should add one line, the transpose argument.

## 1. The Beck reference

What I found:
- **Primary source:** J. Beck, *Probabilistic Diophantine Approximation: Randomness in Lattice Point Counting*, Springer Monographs in Mathematics, 2014, DOI 10.1007/978-3-319-10741-7.
- **Chapter:** per the catalogue table of contents, Chapter 2 is "Expectation, and its connection with quadratic fields". I did not read the book itself.
- **Other chapters Borda cites:** Chapter 3 covers the variance; Chapter 4 is "Proving randomness".
- **The CLT:** Period. Math. Hungar. 60 (2010) 137–242 and 62 (2011) 127–246.

The statement as used is Borda (arXiv:2104.06716v2, p. 3, the display before Theorem 3):

(1/M) Σ_{N=1}^M S_N(α) = E(α) log M + O(1), for every M.

The shift bookkeeping is right: a_l(1/a) = a_{l−1}(a), and q_k(1/a) = p_{k−1}(a).

## 2. Self-contained proof

Notation: A_x(M) = (1/M) Σ_{N≤M} C_x(N).

**Lemma A (exact reciprocity). PROVED.** For irrational x > 0, n ≥ 1 and φ = {nx}:

C_x(n) + C_{1/x}(⌊nx⌋) = φ/2 + (φ² − φ)/(2x).

Proof: count lattice points in [1,n] × [1,⌊nx⌋] on each side of the line y = xt.

**Lemma B (mean reciprocity). PROVED; VERIFIED-NUMERICALLY.** Let x > 1, y = 1/x, m_n = ⌊nx⌋ and φ_n = {nx}. Then

Σ_{m=1}^{m_{N+1}−1} C_y(m) = −x Σ_{n≤N} C_x(n) + Σ_{n≤N} F(φ_n) + φ_{N+1} C_x(N) + P(⌊x⌋, 0),

with
- F(φ) = −φ(φ − ½) + g ψ(φ) + P(g, φ), where g = ⌊x + φ⌋;
- ψ(φ) = φ/2 + (φ² − φ)/(2x);
- P(g, φ) = (g−1)g(g+1)/(6x) − (φ/x + ½) g(g−1)/2;
- ∫F = x·κ(x), with κ(x) = ¼ − (x + 1/x)/12.

Proof: split into the blocks [m_n, m_{n+1}), apply Lemma A at m_n, and sum by parts.

Consequence, by Koksma's inequality: |A_x(N) + A_{1/x}(M) − κ(x)| ≤ C_K (1 + log N)/N whenever |M − xN| ≤ x + 2.

Checks:
- The identity holds to 10⁻⁵³ at 60 digits for x = √2, a(43/7), π, e.
- ∫F = xκ holds to 10⁻⁶¹.
- The main session re-checked both independently: to 10⁻⁵⁵ and 10⁻⁴⁰.

**Theorem B (Beck's mean formula, every M, every bounded type). PROVED.** If y ∈ (0,1) has partial quotients a_l ≤ K, then

A_y(M) = (1/12) Σ_{l≤k(M)} (−1)^l a_l + O_K(1), where k(M) = max{k : q_k ≤ M}.

Proof:
1. Use the Gauss-map chain y_{i+1} = {1/y_i}, M_{i+1} = ⌊y_i M_i⌋.
2. Each step gives A_{y_i}(M_i) = κ(1/y_i) − A_{y_{i+1}}(M_{i+1}) + e_i.
3. κ(1/y_i) = −a_{i+1}/12 + w_i + w_{i+1}, with w_i = 1/8 − y_i/12. The constants telescope.
4. Σ|e_i| = O(1), because M_i > 2M_{i+2}.
5. The stopping index is k(M) + O(1).

Checks: the chain was compared with direct computation for M ≤ 10⁷, for √3, (1+√13)/6, a(43/7) and a(48/5).

**Corollary 2. PROVED; VERIFIED-NUMERICALLY.** A_a(M) + A_{1/a}(M) = O(1) for every M. Apply Theorem B to {a} and 1/a = [0; a₀, a₁, …]; the alternating sums cancel up to O(K).

Checks with exact integer floors up to 10⁷, for r = 43/7, 48/5, 57/7 and 11/5:
- A_S stays in a fixed window in every decade.
- E log M moves by about ±1.1 per decade.
- The individual means reach A_a ≈ +8.2 and A_{1/a} ≈ −7.7.

## 3. The extension to Galois pairs

**Lemma 7: correct.**
- The maps x ↦ x+1, −x and 1/x generate GL₂(Z), with determinants +1, −1, −1.
- The bookkeeping for 1/x is right.
- Suggestion: define E(x) := lim A_x(M)/log M, which exists by Theorem B.

**Lemma 8: correct.**
- **Reduction.** g has integer entries, so gᾱ₀ is the conjugate of gα₀.
- **Odd L.** The alternating sum cancels over two periods.
- **Even L.** Reversal gives the negated alternating sum, and x ↦ −1/x has determinant +1.
- **Line to add:** the growth of q_k per period is the spectral radius of a product of symmetric matrices. The reversed product is the transpose, so the spectral radius is the same.

**Numerical check, from direct Cesàro means (no Beck), up to 10⁷:**

| α | trace | norm | E | A_α | A_ᾱ |
|---|---|---|---|---|---|
| (9+√6)/10 | 9/5 | 3/4 | −0.254 | −3.99 | +4.00 |
| (9+√15)/11 | 18/11 | 6/11 | −0.202 | −3.22 | +3.20 |
| (11+√23)/7 | 22/7 | 2 | −0.194 | −3.09 | +3.13 |
