# One-sided unboundedness of C_a(n) + C_{1/a}(n) for every non-integer r

*Written by Claude, an AI model. Two separate Claude instances refereed it (`review/opus-proof.md`, `review/opus-arith.md`). Not checked by a person.*

**Notation.**
- C_x(n) = Σ_{k=1}^n ({kx} − 1/2).
- r = p/q in lowest terms, with q ≥ 2 and r > 2.
- D = p² − 4q², assumed not a perfect square.
- a = (p + √D)/(2q), so a + 1/a = r and 1/a = ā is the Galois conjugate of a.
- S(n) = C_a(n) + C_{1/a}(n).

**Theorem.** There are rationals λ₊ > 0 > λ₋ and a unit ρ > 1 of Q(√D) such that

  max_{n≤N} S(n) = (λ₊/log ρ) log N + O(1),  min_{n≤N} S(n) = (λ₋/log ρ) log N + O(1).

In particular S is unbounded above and below, at the optimal ±O(log n) rate. This is Conjecture 6.16 of Cristofaro-Gardiner–Holm–Mandini–Pires (arXiv:2004.13062) for every non-integer r with r² − 4 not a rational square. That conjecture also allows a₀ < 0 (r < −2), which follows from the case r > 2 because C_{−x} = −C_x gives S_{−r} = −S_r. Duke's preprint cites the conjecture as Conjecture 6.17, an earlier arXiv numbering.

**Corollary.** Combine the theorem with the reduction in CGHMP §6: Theorem 1.13, Proposition 2.8, (6.3), d(n·per) = 1 − S(n), and a lower bound cap_X(T) ≥ (T² + per·T)/(2vol) − C. Then no rational convex toric domain with per²/vol − 2 = r has an infinite staircase, for such r. The lower bound is Lemma E of [PROOF_rational.md](PROOF_rational.md), derived from CGHMP's sequence-subtraction formula (2.7). It holds for every rational convex toric domain; Wormleighton's (6.4) gives it for domains with a non-increasing boundary. The remaining cases of the §6 route are treated in [PROOF_integer.md](PROOF_integer.md) (integer r) and [PROOF_rational.md](PROOF_rational.md) (rational a₀). Together they prove Conjecture 1.23 outside one residual family with rational a₀.

The proof combines three inputs:
- Duke's two-sided theorem.
- Beck's formula for the Cesàro mean of C_α (proved here in the form needed).
- An elementary rigidity lemma for max-plus and mean growth on a finite primitive graph, which comes from the renormalisation of the rotation.

The proof of Beck's mean formula needed here is elementary and included (Step 5).

We do not need the symmetry λ₋ = −λ₊. It is observed in every computed case and remains open.

---

## Step 0. Blocks

Let δ = {qa} = {(p + √D)/2}. Then S(qm) = Σ_{t=0}^{m−1} F(tδ), where F is a step function on R/Z with the following properties:
- it has mean 0 and values in ½Z;
- it has jumps −1 at {−ja} and +1 at {j/a}, for 1 ≤ j ≤ q − 1;
- all its jump points lie in K = Q(√D).

Also |S(n) − S(q⌊n/q⌋)| ≤ q. This is checked in the repository (README §3, verify.py §1).

## Step 1. Renormalisation, and finitely many normalised states

Let X = {0} ∪ {jump points of F}, a finite subset of K ∩ [0, 1). δ is a quadratic irrational, so it has bounded partial quotients.

**The induction.** Apply right Rauzy induction to the rotation x ↦ x + δ:
- the intervals are I_n = [0, ℓ_n), with ℓ_0 = 1;
- the induced map on I_n is a two-interval exchange;
- I_n is cut into *cells*: maximal intervals that lie inside one of the two pieces of the exchange and whose points have first-return excursions crossing no point of X in the interior of a floor. So the exchange point is a cell boundary, and each cell has a single return time. Because 0 ∈ X, no floor wraps around 0. F is right-continuous, so it is constant on each half-open floor.

The *normalised state* at level n is ℓ_n⁻¹·(the exchange point and the cell boundaries).

**Lemma 1.** There are only finitely many normalised states. Hence the state sequence is eventually periodic: the states at levels n₀ and n₀ + L coincide.

*Proof* (a Lagrange-type argument, as in Boshernitzan–Carroll, J. Anal. Math. 72 (1997)).

Let Λ = Z + Zδ + Σ_{x∈X} Zx. It is a finitely generated subgroup of the 2-dimensional Q-space K, hence a lattice of rank 2. Embed u ↦ (u, ū).

1. ℓ_n = |m_n δ − k_n| for integers with 1 ≤ m_n ≤ C/ℓ_n. Here m_n is a return time, and return times to an interval of length ℓ are ≤ C/ℓ for bounded type.
2. Since N(ℓ_n) = ℓ_n·ℓ̄_n is a nonzero value of a rational binary quadratic form, |ℓ̄_n| ≥ c/ℓ_n.
3. Every boundary point u of a cell, and the exchange point, has the form u = x + mδ − k with x ∈ X and |m| ≤ C/ℓ_n. Hence |ū| ≤ C′/ℓ_n, and the normalised point v = u/ℓ_n satisfies |v| ≤ 1 and |v̄| ≤ C″.
4. The ℓ_n have |N(ℓ_n)| ≤ C. For ℓ ∈ Λ, ℓ·O(Λ) is a sublattice of Λ of index ≍ |N(ℓ)|. So there are finitely many such sublattices, and ℓO = ℓ′O iff ℓ/ℓ′ is a unit of O = O(Λ), the multiplier ring (an order, unit group ±ε^Z). Hence the ℓ_n fall into finitely many classes modulo units η of O, and ηΛ = Λ for such η. So ℓ_n⁻¹Λ runs over finitely many lattices.
5. Each normalised point lies in a bounded box of one of finitely many lattices, so there are finitely many states. The dynamics on normalised states is deterministic, so the sequence is eventually periodic. ∎

(Checked directly in all 349 computed cases.)

## Step 2. A substitution, its primitivity, and periodic sums

For n ≥ n₀, each cell c at level n + L is a concatenation (word) w_c of cells at level n. The rule c ↦ w_c depends only on the normalised state, so it is the same for every period. Let A_{cd} be the number of d in w_c.

**Lemma 2.** A is primitive.

*Proof.* Read in level-n₀ letters, the excursion of a level-(n₀ + kL) cell is an orbit segment of the induced rotation on I_{n₀}, of length Σ_d (A^k)_{cd} → ∞. That rotation is minimal, and each level-n₀ cell is an interval of positive length. So there is K₀ such that every orbit segment of length ≥ K₀ visits every cell. ∎

**Lemma 3.** Let s^{(k)} be the vector of F-sums over the excursions of the cells at level n₀ + kL. Then s^{(k+1)} = A s^{(k)}, and the s^{(k)} are bounded and lie in ½Z^{cells}. Hence s^{(k)} is eventually periodic. After replacing n₀ by a later level and L by a multiple, A s = s with s = s^{(k)} for all k.

*Proof of boundedness.*
- Every excursion is an orbit segment whose length is a return time h of the rotation to I_n.
- By Slater's theorem, the return times to an interval are n₁, n₂ or n₁ + n₂, where n₁ and n₂ are semiconvergent denominators of δ. Each semiconvergent denominator is q_{m−1} + b·q_m with 0 ≤ b ≤ a_{m+1}.
- Denjoy–Koksma gives |Σ_{i<q_m} F(x + iδ)| ≤ Var(F) for all x.
- So |s| ≤ 2(1 + max_m a_m)·Var(F). ∎

## Step 3. Path representation (Dumont–Thomas)

**The graph G.**
- Vertices are the cells.
- For each c and each position i in w_c there is an edge e = (c, i) from c to d = w_c[i].
- Its weight is φ(e) = Σ_{i′<i} s(w_c[i′]), the prefix sum before position i.

Let c* be the leftmost cell, the one containing 0. Its excursion at level n₀ + jL is the orbit of 0 for H_j = (A^j h^{(0)})_{c*} steps, where h^{(0)} is the vector of level-n₀ excursion lengths.

Every 0 ≤ N < H_j corresponds uniquely to a path e₁…e_j of length j from c*, ending at some d, together with an offset 0 ≤ t < h^{(0)}_d. Moreover

  S(qN) = Σ_{k=1}^{j} φ(e_k) + W_d(t),  with |W_d(t)| ≤ B,

where B bounds the walks inside the level-n₀ excursions. The reason this works: F is constant on each floor of each tower, so the sum over an excursion depends only on the cell. And by Lemma 3, the cell sums at every level equal s.

## Step 4. Max-plus growth, mean growth, rigidity

Let λ₊ and λ₋ be the maximal and minimal cycle means of φ on G. Let u and v be the left and right Perron vectors of A for ρ, and let π(e) = u_c v_d/(ρ u·v) for e: c → d (the Parry edge measure). Set μ = Σ_e π(e) φ(e).

**Lemma 4.** max_{N<H_j} S(qN) = λ₊ j + O(1) and min_{N<H_j} S(qN) = λ₋ j + O(1).

*Proof.* G is strongly connected, so there is a max-plus eigenvector g:

  λ₊ + g(c) = max_{e: c→d} (φ(e) + g(d)).

So φ(e) ≤ λ₊ + g(c) − g(d) for every edge. Any path from c* therefore has weight ≤ λ₊j + 2‖g‖. Conversely, following argmax edges gives weight ≥ λ₊j − 2‖g‖. The min case is the same. ∎

**Lemma 5.** (1/H_j) Σ_{N<H_j} S(qN) = μ j + O(1).

*Proof.* Under uniform N the path is distributed as follows: P(e_k = e) = (A^{k−1})_{c*c}·(A^{j−k} h^{(0)})_d / H_j. By the Perron–Frobenius spectral gap, this is π(e)(1 + O(θ^{min(k, j−k)})) with θ < 1. Sum over k. ∎

**Lemma 6 (rigidity).** λ₋ ≤ μ ≤ λ₊. If μ = λ₊, then φ(e) = λ₊ + g(c) − g(d) for every edge, so every path weight equals λ₊j + O(1). The same holds for λ₋.

*Proof.* Define the slack σ(e) = λ₊ + g(c) − g(d) − φ(e) ≥ 0. By Lemma 5, the expected path weight equals λ₊j + O(1) − Σ_k E σ(e_k), and Σ_k E σ(e_k) = (Σ_e π(e)σ(e))·j + O(1). So μ = λ₊ − Σ_e π(e)σ(e). A is primitive, so π(e) > 0 for every edge. Hence μ = λ₊ forces σ ≡ 0. ∎

## Step 5. μ = 0 (the arithmetic input)

Write A_x(M) = (1/M) Σ_{N≤M} C_x(N) for the Cesàro mean. We need A_a(M) + A_{1/a}(M) = o(log M) along M = qH_j. In fact it is O(1) for every M.

This follows from Beck's mean formula: A_x(M) = E(x) log M + O(1) for quadratic x, with E(x) = lim (12 log q_k)⁻¹ Σ_{ℓ=1}^k (−1)^ℓ a_ℓ(x). See Beck, *Probabilistic Diophantine Approximation*, Springer 2014, Chapter 2; it is stated as the display before Theorem 3 in Borda, arXiv:2104.06716. We use it together with E(1/a) = −E(a). To keep the proof self-contained, we give a short elementary proof of what is used.

**Lemma A (reciprocity).** For irrational x > 0, n ≥ 1 and φ = {nx}:

  C_x(n) + C_{1/x}(⌊nx⌋) = φ/2 + (φ² − φ)/(2x).

*Proof.* Counting lattice points in [1, n] × [1, ⌊nx⌋] on the two sides of the line y = xt gives Σ_{k≤n} ⌊kx⌋ + Σ_{j≤⌊nx⌋} ⌊j/x⌋ = n⌊nx⌋. Then write each floor as the value minus its fractional part. ∎

**Lemma B (mean reciprocity).** Let x > 1, y = 1/x, m_n = ⌊nx⌋ and φ_n = {nx}. Then

  Σ_{m=1}^{m_{N+1}−1} C_y(m) = −x Σ_{n≤N} C_x(n) + Σ_{n≤N} F(φ_n) + φ_{N+1} C_x(N) + P(⌊x⌋, 0),

where
- ψ(φ) = φ/2 + (φ² − φ)/(2x);
- P(g, φ) = (g−1)g(g+1)/(6x) − (φ/x + ½)·g(g−1)/2;
- F(φ) = −φ(φ − ½) + g·ψ(φ) + P(g, φ), with g = ⌊x + φ⌋.

Moreover ∫₀¹ F = x·κ(x), with **κ(x) = ¼ − (x + 1/x)/12**.

*Proof.*
1. Split the m-range into the blocks [m_n, m_{n+1}).
2. Inside a block, {k/x} = (k − m_n)/x − φ_n/x.
3. Apply Lemma A at m_n.
4. Use m_{n+1} − m_n = x + φ_n − φ_{n+1}.
5. Sum by parts: Σ(φ_n − φ_{n+1}) C_x(n) = Σ φ_n(φ_n − ½) − φ_{N+1} C_x(N). ∎

The identity was checked to 10⁻⁵⁵ at 60 digits, and the integral to 10⁻⁴⁰, for x = a(7/2), a(43/7), √2, π and e (`scripts/experiments/lemmaB_check.py`; `verify.py` §6 repeats the identity check).

**Consequence of Lemma B.** Suppose all partial quotients of x (including ⌊x⌋) are ≤ K. Then F has bounded variation. By Koksma's inequality, with N·D*_N = O_K(log N) and |C_x(N)| ≤ N·D*_N:

  |A_x(N) + A_{1/x}(M) − κ(x)| ≤ C_K (1 + log N)/N, whenever |M − xN| ≤ x + 2.

**Theorem B (Beck's mean formula).** Let y ∈ (0, 1) have all partial quotients a_ℓ ≤ K. Then for every M ≥ 1,

  A_y(M) = (1/12) Σ_{ℓ=1}^{k(M)} (−1)^ℓ a_ℓ + O_K(1), where k(M) = max{k : q_k ≤ M}.

*Proof.*
1. **Gauss-map chain.** Set y₀ = y and y_{i+1} = {1/y_i}, so 1/y_i = a_{i+1} + y_{i+1} and C_{1/y_i} = C_{y_{i+1}}. Set M₀ = M and M_{i+1} = ⌊y_i M_i⌋, continuing while M_i ≥ K + 2.
2. **One step.** By the consequence of Lemma B, A_{y_i}(M_i) = κ(1/y_i) − A_{y_{i+1}}(M_{i+1}) + e_i, with |e_i| ≤ C_K (1 + log M_{i+1})/M_{i+1}.
3. **Constants.** κ(1/y_i) = −a_{i+1}/12 + w_i + w_{i+1}, where w_i = 1/8 − y_i/12. So the alternating sum Σ_{i<k} (−1)^i κ(1/y_i) equals (1/12) Σ_{ℓ≤k} (−1)^ℓ a_ℓ + w₀ − (−1)^k w_k.
4. **Errors.** y_i·y_{i+1} < ½, so M_i > 2M_{i+2}, and Σ|e_i| = O_K(1).
5. **Last term.** At the stopping index, M_k < K + 2, so A_{y_k}(M_k) = O(K).
6. **Stopping index.** M_i = θ_{i−1} M + O(1), with θ_{i−1} = |q_{i−1}y − p_{i−1}| ∈ (1/(2q_i), 1/q_i). So k = k(M) + O_K(1). ∎

**Corollary (Step 5).** For a > 1 of bounded type, A_a(M) + A_{1/a}(M) = O(1) for every M.

*Proof.* Apply Theorem B to {a} = [0; a₁, a₂, …] and to 1/a = [0; a₀, a₁, …]. Since q_k(1/a) = p_{k−1}(a), the two indices k(M) differ by O(1). The alternating sums are Σ_{ℓ≤k} (−1)^ℓ a_ℓ and −a₀ − Σ_{ℓ≤k−1} (−1)^ℓ a_ℓ, so they cancel up to O(K). ∎

So (1/M) Σ_{n≤M} S(n) = O(1). Take M = qH_j and use |S(n) − S(q⌊n/q⌋)| ≤ q: then (1/H_j) Σ_{N<H_j} S(qN) = O(1). By Lemma 5, μ = 0.

## Step 6. Conclusion

Duke (Acta Arith. 214 (2024), Theorem 1, with α = a and β = 1/a, α + β = r ∈ Q \ Z) shows that S is unbounded.

Suppose λ₊ = 0. Then λ₊ = μ, and Lemma 6 says every path weight is O(1). By Step 3, S(qN) is then bounded over all N < H_j for every j. Since H_j → ∞, S would be bounded, a contradiction. Hence λ₊ > 0, and likewise λ₋ < 0.

**Rates.** H_j = Θ(ρ^j), with ρ the Perron root of A. It is a unit of Q(√D):
- The absolute cell lengths satisfy |d|_n = Σ_c A_cd |c|_{n+L}, and the normalised lengths repeat.
- So the length vector is a positive eigenvector of Aᵀ with eigenvalue ℓ_{n₀}/ℓ_{n₀+L} ∈ K. By Perron–Frobenius this eigenvalue is ρ.
- It is a unit because A is a product of unimodular Rauzy matrices.
- Unboundedness does not need this. For q H_j ≤ N < q H_{j+1}, the running maximum lies between its values at those two ends, so max_{n≤N} S(n) = (λ₊/log ρ) log N + O(1). The minimum is the same. ∎

---

## Theorem 2: all Galois pairs

**Theorem 2.** Let α be a real quadratic irrational whose trace t = α + ᾱ is rational but not an integer. Then S(n) = C_α(n) + C_ᾱ(n) satisfies

max_{n≤N} S(n) = c₊ log N + O(1) and min_{n≤N} S(n) = c₋ log N + O(1), with c₊ > 0 > c₋.

(When t ∈ Z, S is bounded, as noted by Duke.)

### Proof

Steps 0–4 and 6 above go through unchanged.

- **Step 0.** {kᾱ} = 1 − {kα − kt}, so S(n) = Σ_{k≤n} ({kα} − {kα − kt}). With t = p/q, along multiples of q, S is a Birkhoff sum of the rotation by δ = {qα}. The summand is a mean-zero step function with jumps −1 at {−jα} and +1 at {jᾱ}, all in Q(√D).
- **Step 6.** Duke's Theorem 1 needs only α irrational and α + β ∈ Q \ Z.

Only Step 5 changes. It needs E(α) + E(ᾱ) = 0, where E is Beck's mean coefficient: (1/M) Σ_{N≤M} C_N(x) = E(x) log M + O(1).

**Lemma 7 (equivariance).** E(gx) = det(g)·E(x) for every g ∈ GL₂(Z) and every quadratic irrational x.

Here E(x) := lim_M A_x(M)/log M, which exists by Theorem B.

*Proof.* It suffices to check three generators.

1. x ↦ x + 1: C_x depends only on x mod 1.
2. x ↦ −x: C_{−x} = −C_x for irrational x.
3. x ↦ 1/x: if x = [a₀; a₁, a₂, …] with x > 1, then 1/x = [0; a₀, a₁, …]. So a_ℓ(1/x) = a_{ℓ−1}(x), and the alternating sum in Beck's formula changes sign. The denominators shift by one index, which changes log q_k by O(1). Hence E(1/x) = −E(x). The cases 0 < x < 1 and x < 0 reduce to this one by (2).

The first map has determinant 1, the other two determinant −1. ∎

**Lemma 8.** E(α) + E(ᾱ) = 0.

*Proof.* Write α = g·α₀ with α₀ reduced (α₀ > 1 and −1 < ᾱ₀ < 0). Then ᾱ = g·ᾱ₀, and by Lemma 7 it suffices to treat α₀.

Let α₀ = [\overline{a₀; a₁, …, a_{L−1}}].
- **L odd.** The alternating sum over two periods cancels, so E(α₀) = 0. Likewise for −1/ᾱ₀, whose period is the reversed one (Galois). By Lemma 7, E(ᾱ₀) = E(−1/ᾱ₀) = 0, since x ↦ −1/x has determinant 1.
- **L even.** The alternating sum over one period is Σ_{i=0}^{L−1} (−1)^i a_i for α₀. For −1/ᾱ₀ = [\overline{a_{L−1}; a_{L−2}, …, a₀}] it is −Σ_{i=0}^{L−1} (−1)^i a_i. Both have the same growth of log q_k per period. That growth is the log of the spectral radius of the product of the matrices [[a_i, 1], [1, 0]] over one period. Each factor is symmetric, so the product for the reversed period is the transpose, which has the same spectral radius. Hence E(−1/ᾱ₀) = −E(α₀), and so E(ᾱ₀) = E(−1/ᾱ₀) = −E(α₀). ∎

So (1/M) Σ_{n≤M} S(n) = O(1), μ = 0, and Step 6 gives c₊ > 0 > c₋. ∎

### Numerical checks

- E(α) + E(ᾱ) for 300 random α = (P + √D)/Q (exact continued fractions, any reduction status): the maximum error is 6.6·10⁻³ with 600 partial quotients and 5.0·10⁻⁴ with 6000. That is the O(1/k) truncation of the limit, so the identity is consistent (`scripts/experiments/econj.py`, run with 600 and 6000 partial quotients).
- μ = 0 in 60 of 60 Galois pairs of various norms, and λ₊ = −λ₋ > 0 in 120 of 120 (`results/mean_contrast.log`, `results/galois.log`).
- For generic shifts (t not the trace), E(α) − E(α − t) ≠ 0. Examples with t = 1/2: golden +0.173, √2 − 1 −0.213. This matches μ ≠ 0 and the one-sidedness seen there.

---

## Remarks and checks

- **Contrast cases.** For sums Σ_{k≤n}({kα} − {kα − kt}) with t not the trace of α, Lemmas 1–6 still apply, but the mean drift is generally nonzero. In every such case where one side stays bounded, μ ≠ 0 lies strictly between λ₋ and λ₊, and the bounded side is where μ points away from.
  - Golden α, t = 1/2: λ₋ = 0 < μ = 1/2 < λ₊ = 1.
  - √2 − 1, t = 1/2: λ₋ = −3/2 < μ = −3/4 < λ₊ = 0.

  So the mean-zero property is exactly what fails there. (30 generic cases; `results/mean_contrast.log`.)
- **Mean drift checks.**
  - μ for all 349 certified r: `results/mean_drift_all.log` (|μ|/λ₊ < 3·10⁻¹⁶).
  - Galois pairs C_α + C_ᾱ of any norm: μ = 0 in 60/60 tests, as Theorem 2 predicts.
- **Beck numerically.** For r = 43/7, 48/5, 57/7 (even periods, |E| ≈ 0.5), the means of C_a and C_{1/a} up to 2·10⁶ track +E log M and −E log M within O(1), and the mean of S stays O(1) (`scripts/experiments/beck_exact.py`).
- **Open.** λ₋ = −λ₊ holds in all 349 cases. The τ(x) = −x̄ duality is a conjectured mechanism (README §5).
