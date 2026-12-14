# Rational accumulation points, and the reduction in every case (CGHMP Conjecture 1.23)

*Claude (main session), 2026-12-13.*

**Status.**
- Refereed by a separate Claude (Opus) instance. Its verdict: correct, with one major gap, now closed by its Lemma E, and minor fixes, now applied. The report is `review/opus-rational.md`.
- Not checked by a person.
- Theorem 4 depends on two unpublished proofs, each refereed only by Claude instances: PROOF.md (Conjecture 6.16 for non-integer r) and PROOF_integer.md (Theorem 3).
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
  - **What closing it needs.** The residual family is where the staircase obstruction can vanish. Closing it needs a local analysis of c_X near a₀, not the §6 counting. §3b–3c give that analysis: Proposition 5, Theorem P and the status table.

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

## 3b. Local rigidity in the residual family

Let X be in the residual family, with a0 = p/q, per = 2(p+q) and vol = 4pq.

Notation:
- c(a) is the ellipsoid embedding function of X.
- N_k(a) is the k-th ECH capacity of E(1, a), i.e. the k-th smallest number m + n·a with m, n ≥ 0, where N_0 = 0.
- c_k(E(2q, 2p)) = 2q·N_k(a0).

Standard facts:
- c is non-decreasing.
- c(a)/a is non-increasing, since E(1, λa) ⊂ λE(1, a) for λ ≥ 1.
- c(a) ≥ N_k(a)/c_k(X) for every k ≥ 1, by monotonicity and conformality of ECH capacities.

**Proposition 5.** Assume c(a0) = √(a0/vol) = 1/(2q). This holds if X has a staircase (CGHMP Theorem 1.13). It also holds if (6.3) holds for all k, by Cristofaro-Gardiner's sharpness theorem for embeddings of concave into convex domains.

Let v > 0 be a value of N(a0), and let k be the **last** index with N_k(a0) = v. Suppose c_k(X) ≤ 2q·v.
- (a) If v = m ∈ Z, then c ≡ 1/(2q) on (a0 − δ, a0] for some δ > 0. So no staircase accumulates at a0 from below.
- (b) If v = n·a0 with n ∈ N, then c(a) = a/(2p) on [a0, a0 + δ) for some δ > 0. So no staircase accumulates at a0 from above.

Equality c_k(X) = 2q·v is then automatic, since 1/(2q) = c(a0) ≥ v/c_k(X). Only finitely many pairs (m′, n′) have m′ + n′a0 ≤ v + 1. So, for a close enough to a0, every value that exceeds v at a0 still exceeds the relevant bound at a.

*Proof.*
- (a) Let a < a0 be close to a0. The k + 1 pairs with value ≤ m at a0 keep values ≤ m, since each value is non-decreasing in a. Their maximum is m, attained by (m, 0). By local finiteness, the other values stay > m. So N_k(a) = m, and

  c(a) ≥ m/c_k(X) ≥ 1/(2q) = c(a0) ≥ c(a).
- (b) The representations of n·a0 are (jp, n − jq) for 0 ≤ j ≤ n/q. At a > a0 their values are na − jq(a − a0), and the largest is na, from (0, n). Values that were < n·a0 have n′ ≤ n, so they stay < na. By local finiteness, values that were > n·a0 stay > na. So N_k(a) = na, and

  c(a) ≥ na/(2pn) = a/(2p) = c(a0)·a/a0 ≥ c(a). ∎

So a tight last index at value v gives left rigidity iff v ∈ Z, right rigidity iff v ∈ a0·N, and both iff v ∈ pN.

**Exact check (scripts/experiments/residual/tight.py, tight68.py, integer arithmetic).** Classes checked: all 72 residual weight classes of primitive monotone lattice domains with per ≤ 20, plus the non-monotone (6,8).
- ech_convex truncates the infimum in CGHMP (2.7), so it returns rigorous upper bounds for c_k(X). With "≤" in the hypothesis, every tightness certificate is rigorous, and so is every certificate that (6.3) fails.
- The referee recomputed every row independently, with lattice-path capacities over all 447 domains (scripts/experiments/residual/lp.py, classes.py; review/opus-prop5.md).

Results:
- 28 classes fail (6.3) (all at k ≤ 3), so they have no staircase.
- 44 classes satisfy (6.3) for k < 2000 (k < 1500 for (6,8)). The cutoff does not affect any conclusion: Proposition 5 needs only c(a0) = 1/(2q) and one finite tight index.
  - All 44 satisfy (a).
  - 16 have q ≥ 2 and also satisfy (b), with n = 1, or n = 2 for (12;6,3,3,2,1,1). They have no staircase.
  - The remaining 28 are open on the descending side: 27 with q = 1, and (11;7,2,2,2,2) with a0 = 7/2.
- (6,8), weights (4;2,1,1,1,1), q = 1: (a) holds at m = 1, since c_1(X) ≤ 2 because Ω ⊂ [0,4]×[0,2]. It is also open on the descending side.
- In every open class the general (b) fails: c_k(X) − 2pn ∈ {1, 2} at the last index of value n·a0, for every n tested.

**Literature: the residual family contains the special rational Hirzebruch surfaces.**
- 5·H_{1/5} = weights (5;1), per 14, vol 24, a0 = 6: no staircase (Bertozzi–Holm–Maw–McDuff–Mwakyoma–Pires–Weiler, arXiv 2010.08567, Thm 6 / Thm 94). There c = 1/2 on (6 − ε, 6] (this is Proposition 5(a) with m = 5) and c = (z + 6)/24 on [6, 6 + ε).
- The class (4;1,1,1,1) contains E(3,4) and is settled by Cristofaro-Gardiner (concave into convex, §2.5). c_X depends only on the weights.
- The special rational values b_i of Magill–McDuff–Weiler are residual classes: (31;11), (179;59), (1045;349), and so on. Magill–Pires–Weiler (arXiv 2308.08065, Thm 1.2.1) exclude their staircases. Their right-hand step is the Cremona reduction showing c = (1 + z)/(3 − b) on a right neighbourhood. The referee checked (31;11): (a) holds at m = 29, (b) fails, and the right-hand line is (1 + a)/82.

With these, **27 classes with per ≤ 20 stay open**, all on the descending side: 25 monotone with q = 1, (6,8), and (11;7,2,2,2,2). §3c (Theorem P) then settles all q = 1 classes, leaving (11;7,2,2,2,2) and (6,8).

**The right side: exact pointwise certificates (scripts/experiments/residual/cremona.py, allopen.py).**

For a rational z and a candidate λ, E(1, z) embeds in λX if and only if ⊔B(w(z)) ⊔ ⊔B(λb_i) packs into B(λb) (Cristofaro-Gardiner, concave into convex). The packing exists if and only if the vector (λb; λb_i, w(z)) Cremona-reduces to a reduced vector with non-negative entries and non-negative volume (Buse–Pinsonnault, Karshon–Kessler; this is the criterion used by MPW). So if the reduction succeeds at the ECH lower bound λ_K(z) := max_{k<K} N_k(z)/c_k(X), then c(z) = λ_K(z) exactly.

- allopen.py covers all 29 classes left open by Proposition 5, including the two settled in the literature. It tests 40 random rationals z in (a0, a0 + 0.05) per class: 1160 certificates, 0 failures.
- In each class a single index attains the maximum:
  - For q = 1 it is k = 3p + 1, with c_k(X) = 4p and N_k(z) = p + z. So c(z) = (p + z)/(4p), the tangent to the volume curve at p. This matches BHM's (z + 6)/24 for 5·H_{1/5}. The line lies strictly between the volume curve and the scaling ray a/(2p), so monotonicity and scaling alone cannot determine c there.
  - For (11;7,2,2,2,2) it is k = 10 with c_10 = 26, so c(z) = (3 + z)/26. Its slope 1/26 is steeper than the tangent slope 1/28.

**Conjecture R.** For every residual class satisfying (6.3), c_X is linear on [a0, a0 + δ). With Proposition 5(a), the residual family would then have no staircases, which would complete Conjecture 1.23 for rational convex toric domains (subject to PROOF.md and PROOF_integer.md). The known Hirzebruch cases above are consistent with it.

**What is not proved.**
- Conjecture R itself. The certificates are pointwise, and a staircase could in principle hide between sample points.
- Whether a tight index of the type in (a) exists for every residual class.

**Routes.**
- *The BHM §4.3 pivot.* Carried out in §3c (Theorem P). It settles all 27 q = 1 classes with per ≤ 20, and 24 more with per 22–26.
- *Composing through E(1,p) fails.* E(1,p) is rigid right of p, with c(z) = z/p there (scripts/experiments/residual/ellp.py). So that route only recovers the scaling bound.

## 3c. Theorem P: integer a0 (q = 1), the pivot argument

This generalises the argument of Bertozzi–Holm–Maw–McDuff–Mwakyoma–Pires–Weiler (arXiv 2010.08567, §4.3, Thm 94) from 5·H_{1/5} (p = 6) to every p ≥ 2. It reduces each q = 1 class to the finite check (L), (R), (Lt) of Corollary P′.

**Setting.**
- p ≥ 2 is an integer, and X = X_Ω for a primitive monotone lattice convex domain Ω (non-increasing concave boundary off the axes), with per = 2p + 2 and vol = 2·Area(Ω) = 4p. So a0 = p.
- cap_Y(t) = #{k ≥ 0 : c_k(Y) ≤ t}.
- λ(z) = (z + p)/(4p).
- ehr_z(t) = #{(m,n) ∈ Z≥0^2 : 4p(m + nz) ≤ t(z + p)}. This is cap of λ(z)^(−1)·E(1, z).
- ehr_p(t) = #{2m + 2pn ≤ t} = cap_{E(2,2p)}(t).
- D(t) = [t even]·⌈t/(4p)⌉ and δ(t) = [t even, 0 < t mod 4p < 2p]. (D is unrelated to the d of §1.)
- **H_p(t) = ehr_p(t) − D(t) + δ(t)**, and S(t) = (t^2 + (2p+2)t)/(8p).

Published inputs:
- [CG1] Cristofaro-Gardiner, concave into convex (JDG 2019). Thm 1.2 (sharpness, in the form CGHMP Prop. 2.8 / (2.10): c_X(z) = sup_k N_k(z)/c_k(X); [CG1] Def. 1.1 is the general convex notion, monotone or not), the lattice-path formula (Cor. A.5, so the c_k(X) are integers), and Thm A.1 (= CGHMP (2.7)).
- [W] Wormleighton, Selecta 2022, Thm 5.11, formula (♣) with its onset criterion.
- CGHMP Thm 1.13.

**Lemma A (pivot).** For every integer t ≥ 0 and every real z > p, ehr_z(t) ≥ H_p(t).

*Proof.* Put s = z − p, x_p(n) = t/2 − pn and x_z(n) = x_p(n) + s(t/(4p) − n). Row n of ehr_z (resp. ehr_p) counts the m ∈ Z≥0 with m ≤ x_z(n) (resp. ≤ x_p(n)).
- **Rows n < t/(4p).** Here x_z ≥ x_p > t/4 ≥ 0, and the row gains g(n) − [x_p(n) ∈ Z], where g(n) = #Z ∩ [x_p(n), x_z(n)]. Since x_p(n) ≡ t/2 (mod 1), Σ_{0≤n<t/(4p)} [x_p(n) ∈ Z] = D(t).
- **Rows n > t/(4p).** These lose ℓ(n) = #Z≥0 ∩ (x_z(n), x_p(n)], which is 0 for n > t/(2p). (If t/(4p) ∈ Z, the row n = t/(4p) has x_z = x_p and is unchanged.)
- So ehr_z = ehr_p − D + Σg − Σℓ, and it suffices to show Σℓ ≤ Σg − δ(t).
- **Pairing.** Let T = ⌊t/(2p)⌋. The map φ(y0) = T − y0 sends the integers in (t/(4p), T] injectively onto the integers of [0, T − ⌊t/(4p)⌋ − 1] ⊂ [0, t/(4p)) (empty if T = ⌊t/(4p)⌋). Put α = y0 − t/(4p) > 0 and β = t/(4p) − φ(y0) = α + {t/(2p)} ≥ α. Then ℓ(y0) ≤ #Z ∩ (A − sα, A] and g(φ(y0)) = #Z ∩ [B, B + sβ], with A ≡ B ≡ t/2 (mod 1).
  - t even: ℓ ≤ ⌈sα⌉ ≤ ⌊sβ⌋ + 1 = g.
  - t odd: ℓ ≤ max(0, ⌈sα − 1/2⌉) ≤ ⌊sα + 1/2⌋ ≤ ⌊sβ + 1/2⌋ = g.
- **Unpaired heights.** Write t = 4pQ + r with 0 ≤ r < 4p. The number of unpaired heights in [0, t/(4p)) is ⌈t/(4p)⌉ − (T − ⌊t/(4p)⌋) = [0 < r < 2p]. When it is 1, the unpaired height is Q, and for t even x_p(Q) ∈ Z, so g(Q) ≥ 1.
- Hence Σℓ ≤ Σ_hit g ≤ Σg − δ(t). ∎

**Lemma B.** H_p(t + 4p) − H_p(t) = S(t + 4p) − S(t) = t + 3p + 1.

*Proof.* Use ehr_p(t + 4p) − ehr_p(t) = t + 3p + 1 + [t even], D(t + 4p) − D(t) = [t even], and the fact that δ is 4p-periodic. ∎

**Lemma C.** If ehr_z(t) ≥ cap_X(t) for all integers t ≥ 0, then c_X(z) ≤ λ(z).

*Proof.* The c_k(X) are integers (lattice-path formula), so cap_X(t) = cap_X(⌊t⌋) ≤ ehr_z(⌊t⌋) ≤ ehr_z(t) for real t. Evaluating at t = c_k(X) gives N_k(z)/λ ≤ c_k(X) for every k. Then CGHMP (2.10), i.e. [CG1] Thm 1.2 via CGHMP Prop. 2.8, gives c_X(z) ≤ λ. ∎

**Lemma D.** N_{3p+1}(z) = z + p for z ∈ [p, p + 1]. For z > p the 3p + 1 values 0, …, 2p and z, …, z + p − 1 lie strictly below z + p, and the next value is z + p (since 2z > z + p and 2p + 1 ≥ z + p). At z = p the value 2p occurs at indices 3p, 3p + 1 and 3p + 2.

**Theorem P.** Let X be as in the setting.
- (i) If **(L)** cap_X(t) ≤ H_p(t) for all integers t ≥ 0, then c_X(z) ≤ (z + p)/(4p) for every z > p, and c_X(p) = 1/2.
- (ii) If moreover **(R)** c_{3p+1}(X) ≤ 4p, then c_X(z) = (z + p)/(4p) on [p, p + 1].
- (iii) If moreover **(Lt)** the hypothesis of Proposition 5(a) holds for some m, then c_X ≡ 1/2 on (p − δ, p], and X has no infinite staircase.

*Proof.*
- (i) Lemmas A and C give the bound. Monotonicity of c_X gives c_X(p) ≤ 1/2, and the volume bound gives equality.
- (ii) Lemma D and the ECH lower bound.
- (iii) Proposition 5(a), whose hypothesis c(a0) = 1/2 now comes from (i). So c_X is constant on (p − δ, p) and affine on (p, p + 1). By packing stability (CGHMP Prop. 2.1(4)), an infinite staircase would have a limit point of singular points. By the proof of CGHMP Thm 1.13 (§4, Steps 3–4, which do not use irrationality of a0), every such limit point equals a0 = p. But p is not such a limit point. ∎

Conversely, (L) is necessary for c_X(z) ≤ λ(z) on any interval (p, p + ε). For each t, ehr_z(t) = H_p(t) once z − p is small enough, because then nothing is gained, for t odd no row loses anything, and for t even each row t/(4p) < n ≤ t/(2p) loses exactly its integer endpoint: Σℓ = [t even]·(T − ⌊t/(4p)⌋) = D − δ.

Lemmas A–D and Theorem P (i)–(iii) do not use monotonicity of Ω; only Corollary P′ (Wormleighton) does.

**Corollary P′ (finite check).** By [W] (♣), cap_X − S is periodic with period the Ω-perimeter 2·Area(Ω) = 4p for t ≥ x0, where x0 satisfies [W] (i) x0 > 2vol(Ω) − ℓ(∂Ω) and (ii) every value in a window of length 2vol(Ω) starting at x0 is attained. By Lemma B, H_p − S is also 4p-periodic. So (L) holds for all t once it holds for 0 ≤ t < x0 + 4p.
- Here ℓ_{Z²}(∂Ω) = per = 2p + 2, including the axis edges. vol(Ω) = Area(Ω) = 2p: this is forced by matching both coefficients of (♣) with S, and by Wormleighton's Weyl law (his Thm 5.13). So the criterion is x0 > 2p − 2 with a window of 4p. The period is the Ω-perimeter ℓ_Ω(∂Ω) = 2·Area = 4p (the axis edges contribute 0).
- The certificates use the stricter doubled reading, x0 ≥ 6p − 1 with a window of 8p, so they hold under either reading. They also check (L) up to x0 + 8p − 1, so even a doubled period would be covered.

**Proposition Q (computer-assisted).** (L), (R) and (Lt) hold for all 27 primitive monotone q = 1 residual classes with per ≤ 20, and for all 24 with per 22–26. So none of these 51 classes has an infinite staircase, and on each, c_X(z) = (z + p)/(4p) on [p, p + 1].
- The 27 with per ≤ 20 include the two classes settled in the literature: (5;1) = 5·H_{1/5}, and (4;1,1,1,1), which contains E(3,4).
- Capacities are exact: an exhaustive convex-lattice-path DP, agreeing with (2.7). For monotone Ω, monotone paths suffice: down-closure preserves ℓ_Ω and does not decrease the lattice count (Hutchings' Ex. 4.16(a), quoted after CGHMP Thm 2.15).
- The main session independently re-implemented the check: capacities from (2.7), and H_p by direct lattice counting (scripts/experiments/residual/recheck.py).
- Control: for (5;1) the computation reproduces BHM's onset t0 = 42 and their Claim 97 table exactly.
- Lemmas A and B were also brute-forced for p = 2…12, t ≤ 40p and 7 values of z (results/residual/pivot_lemma.log).

**Status of the residual family with per ≤ 20.** There are 72 primitive monotone classes, plus the non-monotone (6,8).

| Outcome | Classes |
|---|---|
| Fail (6.3) | 28 |
| Proposition 5(a)+(b) | 16 |
| Theorem P | all 27 with q = 1, including (5;1) and (4;1,1,1,1), which are also known from the literature |
| Open | (11;7,2,2,2,2) and the non-monotone (6,8) |

- **(11;7,2,2,2,2)**, q = 2: the pivot needs modification, because the fractional parts of x_{a0}(n) alternate with n. The Cremona certificates (§3b) indicate c = (z + 3)/26 on the right.
- **(6,8)**: (L), (R) and (Lt) hold numerically for t ≤ 196. Theorem P (i)–(iii) apply as written, since sharpness (CGHMP Prop. 2.8) and the lattice-path formula (CGHMP Thm 2.15) hold for [CG1]'s general convex domains. A proof needs only a computable onset of periodicity for cap_X − S, because Wormleighton's Def. 5.1 requires a non-increasing boundary.

**Conjecture P.** Every primitive monotone q = 1 residual class satisfies (L), (R) and (Lt). For p = 10, 11, 12 the enumeration with per ≤ 26 finds exactly the classes (p+j+2; p+j, 2^j, 1^4), 0 ≤ j ≤ p − 4.

## 4. Checks

**rational.py.** d(T) is computed exactly with Fractions for T < 1500, and |d − prediction| ≤ 1 in every case. These parameter sets test Lemma R; not all are realised by lattice domains.

| per | a₀ | L | min d (T < 1500) | realised? |
|---|---|---|---|---|
| 6 | 2 | 1/2 | 0.31 (bounded below) | yes, by non-monotone domains only (residual) |
| 12 | 2 | 1/4 | −46.6 | yes |
| 10 | 3/2 | 1/2 | 0.19 | yes (residual) |
| 15 | 3/2 | 1/3 | −13.8 | no: vol = 54 has the wrong parity |

**Referee's scripts** (`referee_rat/`):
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
