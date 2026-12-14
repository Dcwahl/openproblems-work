# Report: why det(xI - A(y)) and det(xI - A(1/y)) agree for Galois pairs

*Framework for the symmetry proof (PROOF.md, Step 7). Written 2026-12-13 by a Claude (Opus) agent as a working report. Only Lemmas 2.1-2.5 are used by Step 7. Lemma 4.2, Theorem 4.3 and the intertwiner K are not used. The scripts it mentions (folder AG) are not part of this repository; the checks that matter are re-done in `scripts/experiments/symmetry/`. Not checked by a person.*

**Scope.** Written 2026-12-13. Nothing in ~/openproblems was modified. All scripts are in
`pressure/agent/` (the first agent's working folder), called AG below.
Run them from AG with `../../../zv/bin/python <script> <args>`.

## 0. Summary

**Mechanism.**
- The renormalisation over one lengthened period is a hyperbolic toral automorphism f, read on an L-shaped fundamental domain Ω.
- The cells of the brief's matrix A(y) are a Markov partition of f, and the prefix sums φ are a cocycle W.
- Galois conjugation gives an involution τ̂ of Ω with τ̂ f τ̂ = f^{-1}.
- The y -> 1/y symmetry comes from one explicit identity with a bounded, piecewise-constant potential g:

  **(H)**  W(P) + W(τ̂ f P) = g(P) - g(f P),  where  g(u,v) = Σ_i w_i (1[u ≥ x_i] - 1[{-v} ≥ x_i]) · 1[v > conj(x_i)].

**Status.**
- **PROVED:** if (H) holds, then ρ(A(y)) = ρ(A(1/y)) for every y > 0. Hence the pressure P(s) = log ρ(A(e^s)) is even, lam- = -lam+, and μ = P'(0) = 0.
  - On the refined alphabet 𝒞 = {(c, c', k)}, the rectangles of 𝒫 ∨ τ̂𝒫, (H) gives a monomial similarity A_𝒞(y) = GΠ A_𝒞(1/y)^T (GΠ)^{-1}.
  - On the original cells it gives an explicit nonnegative intertwiner K(y), with A(y)K(y) = K(y)A(1/y)^T.
- **PROVED:** the tropical-limit lemma, with explicit bounds λ+ ≤ P(s)/s ≤ λ+ + log(d)/s for s > 0. It needs no primitivity.
- **PROVED:** the structural lemmas: τ̂Ω = Ω, τ̂T = Tτ̂, τ̂fτ̂ = f^{-1}, the Markov structure, W = F∘u - ν∘u∘f, and g∘τ̂ = -g.
- **VERIFIED-NUMERICALLY (exact arithmetic in Q(√D)), not proved in general:** (H).
  - A complete check on every component of the refined Markov partition, for 11 table values of r and 4 Galois pairs.
  - Exact checks at random points for 7 table r and 5 Galois pairs.
  - Float checks at 3000 points for 5 cases.
- **PROVED for each listed case (computer-assisted, unconditional):** A(y)K(y) = K(y)A(1/y)^T as an exact identity of Laurent polynomials, together with primitivity of A(1).
  - By the Perron lemma this proves ρ(A(y)) = ρ(A(1/y)) for all y > 0 in 119 of the 349 table r and 5 Galois pairs.
  - Coverage: all of q = 2, 3; 13 of 15 for q = 4; 30 of 31 for q = 5; 5 for q = 6; 42 of 47 for q = 7; 7 for q = 8.
  - There were no failures. 20 cases were stopped by the memory watchdog, and the rest were not attempted (§6).
- **Gaps:**
  - a general proof of (H);
  - the full characteristic polynomial (only the Perron root follows; see Remark 3);
  - n0 > 0 (never met: n0 = 0 in all 124 cases run);
  - the non-Galois τ-duality, not tested in 2D form.

## 1. Setting and hypotheses

**Notation.**
- R_δ(x) = x + δ mod 1 with δ ∈ (0,1) in K = Q(√D). Write O = Z + Zδ, conj for Galois conjugation, and τ(x) = -conj(x).
- F = Σ_i w_i h_{x_i}, with x_i ∈ [0,1) and h_x(u) = 1[u ≥ x] - (1 - x). Then Σ w_i = 0.
- For every real x, F(x) = Σ_i w_i (x_i + ⌊x - x_i⌋).
- A = 1 - δ. The level-0 cells I_c are the open intervals between consecutive points of {0, A} ∪ {x_i}. F ≡ s_c on I_c.

**Hypotheses for one case.**
- **(A1)** m0 := δ + conj(δ) ∈ Z, and H0 := -conj(δ) > 1. Put H1 = H0 + 1.
  - Galois pairs: conj(δ) = qᾱ - ⌊qα⌋, so m0 = p - 2⌊qα⌋.
  - Family: H0 = √D - δ > √D - 1 > 1.
  - The six Galois pairs in exact_tr have H0 = 1.72, 6.87, 8.80, 14.21, 1.91 and 11.46.
- **(A2) Galois anti-invariance.** The jump multiset {(x_i, w_i)} is invariant under (x, w) -> ({τx}, -w). Also conj(x_i) ∉ Z.
  - For Galois pairs, τ({-jα}) ≡ jᾱ.
- **(A3) Self-similarity with n0 = 0.** The renormalisation (renorm.py, GEN2) returns at level LP to the level-0 normalised state, with scale ε ∈ (0,1) and the same cell sums.
  - Equivalently: the first return of R_δ to [0, ε), conjugated by y -> εy, is R_δ, and the Birkhoff sum of F over the excursion of εy equals F(y).
  - ε ∈ O with N(ε) = +1, so εO = O. If N(ε) were -1, use ε², i.e. two periods.
  - core.System checks this exactly in every case. It held in all 124 cases run.
- **(A4)** A(1), the substitution matrix, is primitive. This was checked in all 124 cases (t19, t20).

## 2. Natural extension and the involution (PROVED)

**Definitions.**
- Ψ(z) = (z, conj z), Γ = Ψ(O), V = [0,1) × R.
- T(u,v) = (u + δ - m, v + conj(δ) - m), with m = ⌊u + δ⌋.
- t(u,v) = (u - v)/(δ - conj δ).

**Lemma 2.1.**
- For Y ∈ V, (Y + Γ) ∩ V = {T^b Y}.
- t(TY) = t(Y) + 1, and v(TY) = v(Y) - H(u), with H = H0 on [0, A) and H1 on [A, 1).
- Ω := {Y ∈ V : v(Y) ≥ 0 > v(TY)} = [0,A)×[0,H0) ∪ [A,1)×[0,H1) is a fundamental domain of Γ.

*Proof.* For each b, exactly one a puts u + a + bδ into [0,1). Along an orbit, v strictly decreases to -∞ (and increases to +∞ backwards), so exactly one orbit point lies in Ω. ∎

**Definition (f and W).**
- D = diag(ε, 1/ε). Then DΓ = Γ and DV ⊂ V.
- f(P) := the point of (DP + Γ) ∩ Ω. It equals T^j DP with j ≥ 0.
- W(P) := Σ_{i<j} F(u(T^i DP)).
- f is the toral automorphism induced by D, read on Ω.
- Write R_c = I_c × [0, H_c), and 𝒫 = {R_c}.

**Lemma 2.2 (self-similarity, from A3).** For Y ∈ V, D(TY) = T^h(DY) and Σ_{i<h} F(u(T^i DY)) = F(u(Y)). Here h is the return time of εu to [0, ε).

*Proof.* D(TY) ∈ (DY + Γ) ∩ V has first coordinate ε R_δ(u). A point of a T-orbit in V is determined by its first coordinate. ∎

**Lemma 2.3 (Markov structure; A(y) is the brief's matrix).** For a cell c, let w_c = d_0 … d_{r-1} be the itinerary of εI_c, so the floors are J_m = T^m(εI_c) ⊂ I_{d_m}. Put a_m = Σ_{i<m} H_{d_i} and φ_m = Σ_{i<m} s_{d_i}. Then:
- (a) Σ_{m<r} H_{d_m} = H_c/ε.
- (b) R_c = ⊔_m π_m with π_m = I_c × ε[a_m, a_m + H_{d_m}).
  - On π_m, f(u,v) = (T^m(εu), v/ε - a_m), and f(π_m) = J_m × [0, H_{d_m}) ⊂ R_{d_m}.
  - W ≡ φ_m on π_m.
- Hence A(y)[c][d] = Σ_{m: d_m = d} y^{φ_m}, the brief's matrix. It is the W-weighted transition matrix of 𝒫, where each π_m is a full-width horizontal strip and each f(π_m) is a full-height vertical strip.

*Proof.*
- Along the orbit of DP, the first coordinate runs through J_0, J_1, … .
- At step m, v drops by H_{d_m}, because J_m lies on one side of A.
- For (a): D(TP) = T^r DP has v-coordinate (v - H_c)/ε.
- W = φ_m because F ≡ s_d on I_d. ∎

**Lemma 2.4 (involution).** Let ρ(u,v) = (-v, -u), and τ̂(u,v) = (⌈v⌉ - v, ⌈v⌉ - u) = ρ(u,v) + Ψ(⌈v⌉). On V:
- (a) τ̂V ⊂ V and τ̂² = id.
- (b) τ̂T = Tτ̂.
- (c) t∘τ̂ = t.
- (d) τ̂Ω = Ω up to a null set.
- (e) ρDρ = D^{-1}, and τ̂fτ̂ = f^{-1} a.e. on Ω.

*Proof.*
- (a) ⌈k - u⌉ = k for u ∈ [0,1).
- (b) ρ(Y + Ψ(z)) = ρY + Ψ(τz), and τO = O because τδ = δ - m0. So τ̂TY and Tτ̂Y lie in the same Ψ(Z)-coset, which meets V once.
- (c) Direct computation.
- (d) For u ≠ 0: v(τ̂Y) = ⌈v⌉ - u ≥ 0 ⟺ v > 0. So τ̂P ∈ Ω ⟺ v(P) > 0 ≥ v(TP), which differs from P ∈ Ω only on a null set.
- (e) ρDρ(u,v) = (u/ε, εv) because ε conj(ε) = 1. Also τ̂ ≡ ρ mod Γ. ∎

**Lemma 2.5 (ν-form).** W(P) = F(u) - ν(u(fP)). Here ν(w) is the Birkhoff sum of F from w (inclusive) up to the first n ≥ 1 with R_δ^n w ∈ [0, ε).

*Proof.* By Lemma 2.2, D(TP) = T^h DP with excursion sum F(u). Then fP = T^j DP with j < h, because v(D(TP)) < 0 ≤ v(fP). No point strictly between DP and D(TP) lies in [0, ε) × R. ∎

## 3. The coboundary identity (H)

**Definition.** g(P) = Σ_i w_i (1[u ≥ x_i] - 1[{-v} ≥ x_i]) · 1[v > conj(x_i)]. Here conj is taken of the representative x_i ∈ [0,1).

**Lemma 3.1 (PROVED).** (a) g is constant on each rectangle of 𝒞 (§4). (b) g∘τ̂ = -g.

*Proof of (b).*
- Let k = ⌈v⌉, w = k - v, and a(x) := 1[u ≥ x] - 1[w ≥ x]. Then g(τ̂P) = -Σ_i w_i a(x_i) 1[k - u > conj x_i].
- Both v and k - u lie in (k-1, k]. So 1[v > conj x_i] - 1[k - u > conj x_i] vanishes unless n_i := ⌈conj x_i⌉ = k.
- In that case, with y_i := {τ x_i} = n_i - conj x_i, the difference equals a(y_i).
- So g(P) + g(τ̂P) = Σ_{i: n_i = k} w_i a(x_i) a(y_i).
- By (A2), the pairing i <-> i' with x_{i'} = y_i, w_{i'} = -w_i also has y_{i'} = x_i and n_{i'} = n_i. So the terms cancel in pairs. ∎

*Proof of (a).* 1[v > conj x_i] is constant on (c, c', k): when n_i = k it equals 1[{-v} < y_i], and y_i is a cell endpoint.

**Equivalent form.** Let σ := τ̂f, an involution. By Lemma 2.5 and 3.1(b), (H) is equivalent to Λ∘σ = -Λ, where Λ(u,v) := F(u) - ν({-v}) - g(u,v).

**Status of (H): VERIFIED-NUMERICALLY (§6). Open in general.**

## 4. From (H) to isospectrality (PROVED, given (H) and A1–A4)

**Lemma 4.1 (refined partition).** For k ≥ 1, R_c ∩ τ̂R_{c'} ∩ {⌈v⌉ = k} is either I_c × (k - I_{c'}) or empty.

*Proof.*
- Layer k of τ̂R_{c'} has u-range [0,1), except the top layer k = ⌈H_{c'}⌉, which has u-range (A, 1). This uses ⌈H⌉ - H = 1 - δ = A for H ∈ {H0, H1}.
- A and 0 are cell endpoints, and H_c = ⌈H_c⌉ - A. ∎

The rectangles C = (c, c', k) form 𝒞 = 𝒫 ∨ τ̂𝒫, and τ̂(c, c', k) = (c', c, k).

**Lemma 4.2 (𝒞 is Markov).** Let π_m be a floor of R_c with d_m = e, and C' = (e, e', k') ∈ 𝒞. Then κ = π_m ∩ f^{-1}C' = I_c × ε(a_m + k' - I_{e'}) lies in a single 𝒞-rectangle of R_c.

*Proof.*
- By Lemma 2.3, f^{-1} maps vertical cell-boundary segments into vertical cell-boundary segments: inside J_m × [0,H), a cell endpoint can only be an endpoint of J_m.
- τ̂ maps the vertical cell boundaries onto the horizontal cuts {v = k - x} of 𝒞.
- fτ̂ = τ̂f^{-1}. These are piecewise-affine maps that agree a.e., hence agree on the closures of the pieces.
- So f maps the horizontal cuts of 𝒞 into horizontal cuts or onto v = 0. A cut crossing the interior of κ would be mapped into the interior of C', a contradiction. ∎

This is proved up to routine boundary bookkeeping. The property was also checked exactly as (M) in t21.

**Definition (refined matrices).**
- A_𝒞(y)[C][C'] = Σ over components κ (as in Lemma 4.2) with κ ⊂ C of y^{φ_m}.
- L[c][C] = 1[C ⊂ R_c].
- Then A L = L A_𝒞: each floor of R_c crosses each C' ⊂ R_{d_m} exactly once.

**Theorem 4.3.** Assume (A1)–(A4) and (H). Then:
- (i) σ = τ̂f is a bijection from the components of C ∩ f^{-1}C' to the components of τ̂C' ∩ f^{-1}τ̂C, and A_𝒞(y) = GΠ A_𝒞(1/y)^T Π G^{-1}. Here G = diag(y^{g(C)}) and Π is the permutation C -> τ̂C.
- (ii) Put K(y) := L G Π L^T, i.e. K(y)[c][d] = Σ_{k: (c,d,k) ∈ 𝒞} y^{g(c,d,k)}. Then A(y)K(y) = K(y)A(1/y)^T.
- (iii) ρ(A(y)) = ρ(A(1/y)) for all y > 0.

*Proof of (i).*
- Take κ = I_c × ε(a_m + k' - I_{e'}). Then fκ = J_m × (k' - I_{e'}), and σκ = I_{e'} × (k' - J_m). This is a full-width strip of R_{e'} of height |J_m| = ε|I_c|.
- f(σκ) = τ̂κ is a rectangle with v-range k - I_c, of length less than 1.
- If σκ met two floors of R_{e'}, then f(σκ) would contain points near v = 0 and near v = H ≥ H0 > 1. That is impossible, so σκ lies in one floor, and hence in one component of τ̂C' ∩ f^{-1}τ̂C.
- By Lemma 4.2, that component has height ε|I_c|. Equal heights give equality.
- σ is an involution, so the map is a bijection.
- (H) gives W(κ) = g(C) - g(C') - W(σκ). Summing over components gives the entry identity.

*Proof of (ii).*
- A K = L A_𝒞(y) G Π L^T.
- By (i) this equals L G Π A_𝒞(1/y)^T L^T = L G Π (A(1/y) L)^T = K A(1/y)^T.

*Proof of (iii).* Apply Lemma 4.4 to A = A(y), B = A(1/y) and K ≥ 0, K ≠ 0. ∎

**Lemma 4.4 (Perron).** Let A, B ≥ 0 be irreducible, and K ≥ 0 with K ≠ 0. If AK = KB^T, then ρ(A) = ρ(B).

*Proof.*
- Let ξ > 0 with B^T ξ = ρ(B)ξ. Then A(Kξ) = ρ(B)Kξ.
- Kξ ≥ 0 and Kξ ≠ 0.
- Every nonnegative eigenvector of an irreducible A belongs to ρ(A). ∎

**Corollary 4.5.** In every case satisfying the hypotheses of Theorem 4.3:
- P(s) is even;
- μ = P'(0) = 0 (P is analytic because ρ is simple, and P'(0) is the Parry mean of φ);
- by Lemma 5.1, lam- = lim_{s->-∞} P(s)/s = -lim_{s->+∞} P(s)/s = -lam+.

**Corollary 4.6 (unconditional, computer-assisted).** Wherever (ii) has been checked as an exact Laurent-polynomial identity and A(1) is primitive, Lemma 4.4 gives (iii) and Corollary 4.5 directly, without (H). This holds for the 119 table r and 5 Galois pairs listed in §6.

**Remark 1 (Route 1 of the brief).**
- The monomial conjugacy the brief looked for does exist. It lives on the refined alphabet 𝒞, over the whole period: the permutation τ̂ times diag(y^g).
- On the original cells only the singular intertwiner K survives. rank K(1) = 2 for 7/2, 9/4, 11/5 and 13/5.
- This explains why the literal-transpose and antitranspose tests (routeB) failed.

**Remark 2 (periodic orbits).**
- Under (H), every periodic orbit of f avoiding the boundaries satisfies Σ_{τ̂𝒪} W = -Σ_𝒪 W, by telescoping g.
- Independently of (H), t4 verified exactly that X -> {τX} is a φ-negating bijection on all branch fixed points of A^n for n = 1, 2.

**Remark 3 (full characteristic polynomial).**
- L is onto and A_𝒞 preserves ker L, so det(x - A_𝒞(y)) = det(x - A(y)) · det(x - A_𝒞(y)|_{ker L}).
- (H) makes the left side symmetric under y <-> 1/y.
- The symmetry of det(x - A(y)) alone therefore also needs the ker L factor to be symmetric.
- **CONJECTURE**, verified only by the main session's exact_tr. It is not proved here.

## 5. Tropical limit (PROVED)

**Lemma 5.1.**
- Setting: A(y)[c][d] = Σ_{e ∈ E(c,d)} y^{φ(e)}, with E(c,d) finite multisets of edges carrying real weights φ(e), and at least one cycle.
- Let λ+ be the maximum cycle mean, and d the maximum row sum of A(1).
- Claim: for s > 0, λ+ ≤ (1/s) log ρ(A(e^s)) ≤ λ+ + (log d)/s.
- So the limit as s -> +∞ is λ+. Applying this to A(1/y) gives λ- as s -> -∞.
- No primitivity is needed.

*Proof.*
- **Lower bound.** Let γ be a cycle of length l with mean λ+ through c0. Then ρ(B)^l = ρ(B^l) ≥ (B^l)_{c0c0} ≥ e^{s l λ+}, using monotonicity of ρ on principal submatrices.
- **Upper bound.**
  - At most d^m paths of length m start at any vertex.
  - A path is a union of cycles plus a simple path of length at most n - 1. So its weight is at most mλ+ + C, with C = (n-1)(max|φ| + |λ+|).
  - Hence ||B^m||_∞ ≤ d^m e^{s(mλ+ + C)}. Gelfand's formula gives ρ(B) ≤ d e^{sλ+}. ∎

**Numerical check (t22, 900-digit mpmath).**

| Case | λ+ | s | P(s)/s | bound |
|---|---|---|---|---|
| 7/2 | 1/2 | 80 | 0.531061 | [0.5, 0.549148] |
| 13/5 | 1 | 80 | 1.008664 | [1, 1.040726] |

P(s) - P(-s) = 0 at s = 1, 5, 20 and 80.

At 40 digits, s = 80 gave a spurious 1.118 for 13/5, outside the bound: the entries span e^{±800}.

## 6. Computations (scripts in AG; outputs abridged but exact)

**core.py.** System(cfg) runs the renormalisation under GEN2 and finds n0 and the lengthened period. It returns ε, the cells, the sums and the composed words, and resets renorm.GEN2 to None in a finally block. It also provides family_config(p,q), galois_config(D,u,v) and tau_config.

The key definitions, used in t11, t17, t19 and t21:

```python
def tauhat(P): u, v = P; k = ceil(v); return (k - v, k - u)
def g(u, v):   # J = [(x_i in [0,1), conj(x_i), w_i)]
    k = ceil(v); up = k - v
    return sum(w * ((u >= x) - (up >= x)) * (v > xb) for x, xb, w in J)
def f(P):      # returns f(P) and W(P)
    x, y = eps * P[0], P[1] / eps; W = 0
    while not (0 <= y < H(x)):
        W += F(x); x = x + delta; m = floor(x); x -= m; y = y + conj(delta) - m
    return (x, y), W
# K(y)[c][d] = sum over k with (mid_c, k - mid_d) in R_c and (mid_d, k - mid_c) in R_d of y^{g(mid_c, k - mid_d)}
```

**t21.py — complete exact check of (H) on the refined partition.** It checks (T) the tower heights, (M) the Markov property, and (S) the entrywise monomial symmetry of A_𝒞, which is the form of (H) the proof uses. All runs gave (T) True, (M) True, (S) True, 0 bad pairs.

| Case | \|𝒞\| | components |
|---|---|---|
| 7/2 | 96 | 4416 |
| 9/2 | 128 | 33024 |
| 11/2 | 160 | 13120 |
| 7/3 | 120 | 1311 |
| 8/3 | 204 | 3255 |
| 11/3 | 336 | 27885 |
| 9/4 | 256 | 16896 |
| 11/4 | 480 | 144960 |
| 13/4 | 608 | 49920 |
| 11/5 | 480 | 2301 |
| 13/5 | 880 | 21983 |
| Galois D=6 (u=9/10, v=1/10) | 280 | 2784 |
| Galois D=15 (9/11, 1/11) | 3828 | 30141 |
| Galois D=23 (11/7, 1/7) | 1932 | 92713 |
| Galois D=2 (1/4, 1/2) | 32 | 38048 |

The 17/6 run was stopped before it finished.

**t17.py — exact Q(√D) check at random points (u, v independent in K).** It tests τ̂Ω = Ω, (τ̂f)² = id, (H), and g∘τ̂ = -g. Every count is n/n.
- 300 points: 7/2, 11/5, 9/4.
- 200 points: 13/5, 17/6, 23/7, 43/7, and the Galois pairs D=6, 15, 23, 13 (u=1/3, v=2/3) and 2.
- 5:3/8:2/3 did not finish.

**t11.py (float, 3000 points).** The (H) residual was 0 in all 3000 for 7/2 (ε=0.02175), 9/4 (0.01515), 11/5 (0.2087), 13/5 (0.04006) and 17/6 (0.00173).

**t15.py.** The ν-form of E = W + W∘σ matched exactly at 2000/2000 points.

**t18.py.** A(y)K(y) = K(y)A(1/y)^T holds with y^{+g} and fails with y^{-g}. rank K(1) = 2 for 7/2, 11/5, 9/4 and 13/5, which have 4, 10, 8 and 10 cells.

**t19.py and t19_driver.sh — exact Laurent-polynomial check of Theorem 4.3(ii), plus primitivity.** Logs: t19_all.log, t19_rest.log, t19_galois.log.
- Results by q (cases True / total): q=2 7/7; q=3 15/15; q=4 13/15; q=5 30/31; q=6 5/14; q=7 42/47; q=8 7/31; q = 9..12 not attempted.
- That is 119 True and 0 False. The longest word length handled was 26,011,131.
- 20 cases were killed by the 3000 MB watchdog: 35/4, 39/4, 37/5, 19/6, 25/6, 35/6, 41/6, 47/6, 49/6, 53/6, 55/6, 59/6, 45/7, 60/7, 65/7, 67/7, 68/7, 25/8, 33/8, 35/8.
- Galois pairs D=6, 15, 23, 13 and 2: all True. 5:3/8:2/3 was killed by the watchdog.
- A(1) is primitive in all 124 cases (exponents 1 to 4). Primitivity was checked by t20.log for the first 34, and by t19 for the rest.

**t4.py — branch fixed points, X -> {τX}, φ -> -φ.**

| Case | n = 1 | n = 2 |
|---|---|---|
| 7/2 | 48/48 | 2116/2116 |
| 9/4 | 72/72 | 4360/4360 |
| 11/5 | 5/5 | 23/23 |
| 13/5 | 25/25 | 623/623 |

**t22.py.** Tropical bounds; see §5.

**Memory warning for the main session.**
- The watchdog polls every 2 s, and RSS reached 6–10 GB before the kill.
- The cause is core.System storing fully composed words.
- The remaining cases need a leaner representation, for example column counts plus prefix-sum generating functions instead of the words themselves.
- All of my processes are stopped.

## 7. What failed (negative results)

- Candidate involutions on the branch fixed points other than τ (t2, t3) do not work. Only X -> {τX} maps branches to branches.
- Pointwise negation W(τ̂fP) = -W(P) is false (t6). The correction is exactly the coboundary g.
- Fitting g on coarser labels fails (t7). The fit needs the full triple label (cell(u), cell({-v}), ⌈v⌉), i.e. the 𝒞-rectangle.
- Single-jump versions fail:
  - the periodic-sum version (t8: 13/5 terms are ±1/5, ±2/5, and the cancellation pairs j with q - j);
  - the coboundary version (t12–t14).
- Regressing g on cross-section sums fails (t10).
- The manifestly antisymmetric g2 = G+ - G+∘τ̂, with G+ = Σ w_i 1[u ≥ x_i] 1[v > conj x_i], fails (t16). For example, for 13/5 the residual is nonzero at 491 of 3000 points, while g gives 0.
- K(1) is singular (rank 2), so K cannot give the full characteristic polynomial.

## 8. The gap and suggested next steps

1. **Prove (H), or Λ∘σ = -Λ, in general.** Two routes look natural.
   - **Step level.** Refine each Rauzy level l by the τ̂-image of level LP - l. Route A's height reversal suggests this pairing. Then prove a one-step monomial symmetry; composing the steps gives Theorem 4.3(i).
   - **Lattice points.** From F(x) = Σ w_i (x_i + ⌊x - x_i⌋), W and g are weighted signed counts of the marked cosets Ψ(x_i) + Γ, which are q-torsion points of the torus, in polygons. (H) should then be a Dedekind-type reciprocity under ρ.
2. **The n0 > 0 case.** It needs the level-n0 tower domain and a τ̂ adapted to it. It was not met in any case run.
3. **The non-Galois τ-duality.** The natural 2D guess, untested, is g = Σ_i w_i [1[u ≥ x_i, v > conj x_i] + 1[{-v} ≥ x*_i, v > ⌈conj x_i⌉ - x_i]], with x*_i = {τ x_i}.
4. **The full characteristic polynomial.** It needs the ker L factor in Remark 3.
