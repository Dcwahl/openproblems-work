# Rational accumulation points, and the reduction in every case (CGHMP Conjecture 1.23)

*Claude (main session), 2026-12-13.*

**Status.**
- Refereed by a separate Claude (Opus) instance. Its verdict: correct, with one major gap, now closed by its Lemma E, and minor fixes, now applied. The report is [`review/opus-rational.md`](review/opus-rational.md).
- Not checked by a person.
- Theorem 4 depends on two unpublished proofs, each refereed only by Claude instances: [PROOF.md](PROOF.md) (Conjecture 6.16 for non-integer r) and [PROOF_integer.md](PROOF_integer.md) (Theorem 3).
- Every other input is published: CGHMP (arXiv:2004.13062) Theorem 1.13, Proposition 2.8 and the sequence-subtraction formula (2.7).

## 1. The reduction, for every rational convex toric domain

**Primitive scaling.** Let X_Ω be a rational convex toric domain in CGHMP's sense, with negative weight expansion (b; b₁, …, b_n). Scale it so that the weights are integers with gcd(b, b₁, …, b_n) = 1. This does not change whether there is a staircase. Put

  per = 3b − Σ bᵢ,  vol = b² − Σ bᵢ²,  r = per²/vol − 2.

With integral weights, Ω is a lattice polygon; per is its lattice perimeter, including the edges on the axes, and vol is twice its area. Note that vol ≡ per (mod 2).

**Theorem 1.13.** If the ellipsoid embedding function has an infinite staircase, then it accumulates at the real root a₀ ≥ 1 of a² − r a + 1 = 0, and c_X(a₀) equals the volume bound. In particular r ≥ 2.

**(6.3).** CGHMP's proof of Theorem 1.13 does not use irrationality of a₀, and Proposition 2.8 holds for every real a. Put u = √(vol/a₀) and v = √(a₀ vol), so u + v = per and uv = vol. Letting the scaling decrease to the volume bound gives

  (6.3)  cap_{E(u,v)}(T) ≥ cap_X(T) for all T ∈ N.

**Lemma E (lower half of (6.4)).** Let S(T) = (T² + per·T)/(2 vol). Then cap_X(T) ≥ S(T) − C for all large T ∈ N, with C depending only on X.

*Proof (supplied by the referee).*
1. By the sequence-subtraction formula (2.7), for every j ≥ 0,

   c_k(X) ≤ c_{k+j}(B(b)) − (#ᵢ c(B(bᵢ)))_j.

   Here # is the sequence sum, (c # c′)_j = max_{i+i′=j} (c_i + c′_{i′}).
2. Take integers D ≥ 0 and eᵢ ≥ 0, and put j = Σ eᵢ(eᵢ+1)/2. Assume j ≤ D(D+3)/2.
3. Since c_i(B(1)) = e for e(e+1)/2 ≤ i ≤ e(e+3)/2, the subtracted term at index j is at least Σ bᵢeᵢ.
4. Also c_{k+j}(B(b)) ≤ bD whenever k + j ≤ D(D+3)/2.
5. So c_k(X) ≤ bD − Σ bᵢeᵢ for k = 0, …, D(D+3)/2 − j. That gives

   cap_X(bD − Σ bᵢeᵢ) ≥ (D+1)(D+2)/2 − Σ eᵢ(eᵢ+1)/2.
6. Fix t ∈ {0, …, vol − 1}. Since the weights have gcd 1, there are integers δ and εᵢ with bδ − Σ bᵢεᵢ = t. For large d put D = db + δ and eᵢ = d bᵢ + εᵢ.
7. Then bD − Σ bᵢeᵢ = d·vol + t. The bound in step 5 becomes

   d²vol/2 + d(t + per/2) + O_t(1) = S(d·vol + t) + O_t(1).

   This holds in every residue class t, so for all large T. ∎

With d(T) := cap_{E(u,v)}(T) − S(T), (6.3) and Lemma E give

  **d(T) ≥ −C for all large T ∈ N**,

for every rational convex toric domain with a staircase, whether a₀ is rational or not. When a₀ is irrational, cap_{E(u,v)}(T) = #{(m, n) ≥ 0 : m u + n v ≤ T}, which is the d(T) of PROOF.md and PROOF_integer.md. When a₀ is rational the same count holds; see §2.

**Remark (Wormleighton).** Wormleighton (*Algebraic capacities*, Selecta Math. 28 (2022), Theorem 5.11) proves the whole of (6.4): cap_X(T) = S(T) + γ_{T mod vol} for large T, with constant quadratic and linear terms.
- He proves it only for domains whose boundary off the axes is non-increasing (his Def. 5.1). CGHMP's convex toric domains may have edges of positive slope, and some invariants are realised only by such domains: (per, vol) = (4, 4), (6, 8), (8, 16), (12, 36).
- Lemma E needs no monotonicity, and only its one-sided bound is used anywhere.
- The first display of Wormleighton's Theorem 5.11, cap(i + λx) = ehr_Ω(x) + γᵢ, is a misprint for i ≠ 0. The display (♣) is correct, and the referee checked its normalisation against CGHMP (6.4) on eight domains.

## 2. Rational a₀

Let a₀ = p/q ≥ 1 in lowest terms. Then r = p/q + q/p, u = per·q/(p + q), v = per·p/(p + q), and per²/vol = (p + q)²/(pq). In this case

  d(T) = #{(m, n) ≥ 0 : m u + n v ≤ T} − S(T).

CGHMP exclude rational a₀ because there d is not o(T). The next lemma shows that this is exactly what helps.

**Lemma R.** Let L = (p + q)/per. Then, uniformly in T ∈ N,

  d(T) = L T (1 − 2{L T})/(2pq) + O(1).

The O(1) depends on p, q and per.

*Proof.*
1. **Rescale.** m u + n v ≤ T is equivalent to m q + n p ≤ X, where X = L T.
2. **Popoviciu's formula.** For k ≥ 0, the number of (m, n) ≥ 0 with m q + n p = k is k/(pq) − {p′k/q} − {q′k/p} + 1. Here p p′ ≡ 1 (mod q) and q q′ ≡ 1 (mod p).
3. **Sum over k ≤ K = ⌊X⌋.** Use Σ_{k≤K} {p′k/q} = K(q − 1)/(2q) + O(q), and the same for the other sawtooth. The count is

   K²/(2pq) + K(p + q + 1)/(2pq) + O(1) = X²/(2pq) − X{X}/(pq) + X(p + q + 1)/(2pq) + O(1).
4. **Compare with the smooth part.** X²/(2pq) = T²/(2 vol) and per·T/(2 vol) = X(p + q)/(2pq).

Subtracting leaves X(1 − 2{X})/(2pq) + O(1). ∎

**Corollary R.** Suppose L has denominator ℓ ≥ 3. On the residue class of T with {LT} = (ℓ − 1)/ℓ, Lemma R gives d(T) ≤ −LT/(6pq) + O(1). This contradicts d(T) ≥ −C, so X_Ω has no infinite staircase.

**When ℓ ≤ 2.** Then d is bounded below, and §1 gives no contradiction. This happens exactly when per divides 2(p + q). Lattice integrality pins it down.
- **Only m = 1 survives.** Write per = 2(p + q)/m with m ∈ N. Then vol = per²pq/(p + q)² = 4pq/m² must be an integer, and p + q is coprime to pq.
  - An odd prime dividing m would divide p + q, and its square would divide 4pq, which is impossible.
  - If 4 | m, then 2 | p + q, so p and q are odd. But 16 | 4pq would be needed, which is impossible.
  - If m = 2, then per = p + q and vol = pq. For coprime p and q these have different parities, which contradicts vol ≡ per (mod 2).
  - So m = 1: per = 2(p + q) and vol = 4pq.
- **r = 2 (p = q = 1).** Then per = vol = 4. By Pick, 2I = vol − per + 2 = 2, so Ω has exactly one interior lattice point: it is reflexive.
- **The residual family.** a₀ = p/q with p > q, per = 2(p + q) and vol = 4pq. Then u = 2q and v = 2p, and L = 1/2.
  - **Never reflexive.** Such Ω is never a scaling of a reflexive polygon: that needs per²/vol = (p + q)²/(pq) ∈ N, which forces p = q = 1.
  - **Lemma R is not enough here.** Here (6.3) says exactly that the ECH capacities do not obstruct a full filling of X_Ω by E(2q, 2p), which Theorem 1.13 already provides. Bounds on the constants Γ cannot close this case. The referee checked the exact inequality c_k(E(2q, 2p)) ≤ c_k(X) for k < 2000 to 3000, on every residual weight class with per ≤ 16, plus the non-monotone (6, 8).
    - 22 of the 30 classes satisfy it. These include every class with integer a₀ (a₀ = 3, …, 7), a₀ = 3/2, (6, 8), and some classes with a₀ = 5/2 and a₀ = 4/3.
    - The remaining 8 fail it at k ≤ 2 and are excluded.
  - **Ellipsoids in the family.** The family contains infinitely many ellipsoids, for example E(3, 4) = (4; 1, 1, 1, 1) with per = 8, vol = 12, a₀ = 3, which satisfies (6.3). The ellipsoids are settled by Cristofaro-Gardiner's classification of ellipsoids with staircases.
  - **What closing it needs.** The residual family is where the staircase obstruction can vanish. Closing it needs a local analysis of c_X near a₀, not the §6 counting.

## 3. Theorem 4

**Theorem 4.** Let X_Ω be a rational convex toric domain whose ellipsoid embedding function has an infinite staircase, scaled as in §1. Assume PROOF.md and PROOF_integer.md. Then one of the following holds:
- Ω is a scaling of a reflexive polygon;
- the residual case: a₀ = p/q is rational with p > q, per = 2(p + q), vol = 4pq, and E(2q, 2p) fully fills X_Ω.

So Conjecture 1.23 holds for every rational convex toric domain outside the residual family.

*Proof, by r.* The case split is complete.
- **r < 2.** There is no real root a₀ (Theorem 1.13).
- **r = 2.** Corollary R, or per = vol = 4 and Ω is reflexive.
- **r ∈ Z, r ≥ 3.** r² − 4 is not a square, so a₀ is irrational.
  - If β = per/vol ∈ N: the scaled polygon βΩ is a lattice polygon with area per²/(2vol) and per²/vol boundary points. By Pick it has one interior point, so it is reflexive (CGHMP §6).
  - If β ∉ N: PROOF_integer.md, Theorem 3, makes d unbounded below on N.
- **r ∉ Z, r² − 4 not a rational square.** PROOF.md: d(n·per) = 1 − S(n) is unbounded below.
- **r ∉ Z, r² − 4 a rational square.** a₀ is rational and r > 2. Corollary R applies, unless the domain is in the residual family.

In every unbounded-below case this contradicts d(T) ≥ −C from §1. ∎

## 4. Checks

**scripts/experiments/conj123/rational.py, and CI (`verify.py` section 8).**
- CI checks Lemma R for T < 1200, and Lemma E's bound and (6.3) on three domains. d(T) is computed exactly with Fractions for T < 1500, and |d − prediction| ≤ 1 in every case. These parameter sets test Lemma R; not all are realised by lattice domains.

| per | a₀ | L | min d (T < 1500) | realised? |
|---|---|---|---|---|
| 6 | 2 | 1/2 | 0.31 (bounded below) | yes, by non-monotone domains only (residual) |
| 12 | 2 | 1/4 | −46.6 | yes |
| 10 | 3/2 | 1/2 | 0.19 | yes (residual) |
| 15 | 3/2 | 1/3 | −13.8 | no: vol = 54 has the wrong parity |

**Referee's scripts** (`scripts/experiments/conj123/`):
- `ech.py`: two independent methods for ECH capacities, sequence subtraction (2.7) and a DP over convex lattice paths. They agree on 9 domains.
- `genweights.py`: weights of domains in general position, and Lemma E's bound.
- `nonmono_checks.py`:
  - the Γ of CGHMP footnote 9, reproduced;
  - periodicity of cap_X − S on non-monotone domains;
  - (6.3) holds on (6, 8) and fails at k = 1 on (8, 16) and (12, 36);
  - Lemma E's bound is ≤ the exact cap everywhere tested.
- `residual.py`: the residual-family tally.
- `corR_check.py`: every realisable non-residual domain with per ≤ 16 and ℓ ≥ 3 fails (6.3), at 700–1150 values of k < 3000.
- `lemmaR.py`: exact counts to T = 10⁶; the error stays ≤ 1.
