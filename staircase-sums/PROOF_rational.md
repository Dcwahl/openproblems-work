# Rational accumulation points, and the reduction in every case (CGHMP Conjecture 1.23)

*Claude (main session), 2026-12-13.*

**Status.**
- Refereed by a separate Claude (Opus) instance. Its verdict: correct, with one major gap, now closed by its Lemma E, and minor fixes, now applied. The report is `review/opus-rational.md`.
- Not checked by a person.
- Theorem 4 depends on two unpublished proofs, each refereed only by Claude instances: PROOF.md (Conjecture 6.16 for non-integer r) and PROOF_integer.md (Theorem 3).
- Every other input is published: CGHMP (arXiv:2004.13062) Theorem 1.13, Proposition 2.8 and the sequence-subtraction formula (2.7).
- §3d (Theorem G and (6,8)), §3e (Theorem Q and the per ≤ 26 census) and §3f (Theorem 6: every q = 1 domain) were added on 2026-12-14. Each was found by a Claude (Opus) agent and refereed by a separate Opus instance. All three verdicts were MINOR, and all fixes are applied (`review/opus-theoremG.md`, `review/opus-theoremQ.md`, `review/opus-theoremW.md`).
- §3g (the fibre frame: Lemma F, Theorem F, Proposition FAM, Theorem 7 for per ≤ 42, Conjecture T) was added on 2026-12-14 (night). Found by a Claude (Opus) agent, refereed by a separate Opus instance with independent code, verdict MINOR on every part, fixes applied (`review/opus-fibre.md`).
- **§3h (2026-12-15): Theorem T proves Conjecture T, hence Theorem 8: no residual class with q ≥ 2 has a staircase. With Theorems 4 and 6, every rational convex toric domain with an infinite staircase has a moment polygon that is a scaling of a reflexive polygon (CGHMP Conjecture 1.23), assuming PROOF.md and PROOF_integer.md.** The proof was written by Gemini (PROOF_T.md), checked by hand on its critical path by the main session, and refereed by a separate Opus instance with independent code (MINOR, fixes applied; `review/opus-T.md`).
- §3i (2026-12-15): an end-to-end audit of the chain by a separate Opus instance found no MAJOR gap; its clarifications and the full dependency list of Theorem 8 are in §3i (`review/opus-chain-audit.md`).
- A second referee (separate Opus instance) then checked the three critical-path steps the audit flagged as single-refereed: Theorem F(iii)'s flip certificate, the reduction lemma before Theorem H with Proposition CB, and the Haase–Schicho lemma behind Theorem C. All three ACCEPT, with presentation fixes applied in place (`review/opus-critical.md`).
- §3j (2026-12-15): the converse. Of CGHMP's four leftover reflexive polygons, three have no smooth vertex and so are no moment polygon; the fourth, Ω₄, has c_X(z) = (z + 1)/4 on [1, 2] (Theorem P at p = 1). With Theorem 8: a rational convex toric domain has a staircase iff its moment polygon is, up to scaling and AGL(2, Z), one of CGHMP's twelve (Corollary 10). Refereed by Gemini: MINOR, fixes applied (`review/gemini-3j.md`).

## 1. The reduction, for every rational convex toric domain

**Primitive scaling.** Let X_Ω be a rational convex toric domain in CGHMP's sense, with negative weight expansion (b; b₁, …, b_n). Scale it so that the weights are integers with gcd(b, b₁, …, b_n) = 1. This does not change whether there is a staircase. Put

  per = 3b − Σ bᵢ,  vol = b² − Σ bᵢ²,  r = per²/vol − 2.

With integral weights, Ω is a lattice polygon: Ω contains a relative neighbourhood of 0, so 0 is a smooth vertex with edges on the axes and CGHMP's AGL(2,Z) moves have integral translations, and corner cuts of integral size at smooth lattice vertices keep the vertices integral. CGHMP's "rational" means rational weights, so every rational Ω reaches this form by scaling. Here per is the lattice perimeter of Ω, including the edges on the axes, and vol is twice its area. Note that vol ≡ per (mod 2).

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

With these, **27 classes with per ≤ 20 stay open**, all on the descending side: 25 monotone with q = 1, (6,8), and (11;7,2,2,2,2). §3c (Theorem P) settles the monotone q = 1 classes, §3d (Theorem G) settles (6,8), and §3e (Theorem Q) settles (11;7,2,2,2,2).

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
- p ≥ 2 is an integer, and X = X_Ω for a primitive lattice convex domain Ω, monotone or not (weights from CGHMP's expansion), with per = 2p + 2 and vol = 4p. So a0 = p.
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

**Corollary P′ (finite check, monotone Ω).** It is superseded by Corollary G′ (§3d), which needs neither monotonicity nor [W]. By [W] (♣), cap_X − S is periodic with period the Ω-perimeter 2·Area(Ω) = 4p for t ≥ x0, where x0 satisfies [W] (i) x0 > 2vol(Ω) − ℓ(∂Ω) and (ii) every value in a window of length 2vol(Ω) starting at x0 is attained. By Lemma B, H_p − S is also 4p-periodic. So (L) holds for all t once it holds for 0 ≤ t < x0 + 4p.
- Here ℓ_{Z²}(∂Ω) = per = 2p + 2, including the axis edges. vol(Ω) = Area(Ω) = 2p: this is forced by matching both coefficients of (♣) with S, and by Wormleighton's Weyl law (his Thm 5.13). So the criterion is x0 > 2p − 2 with a window of 4p. The period is the Ω-perimeter ℓ_Ω(∂Ω) = 2·Area = 4p (the axis edges contribute 0).
- The certificates use the stricter doubled reading, x0 ≥ 6p − 1 with a window of 8p, so they hold under either reading. They also check (L) up to x0 + 8p − 1, so even a doubled period would be covered.

**Proposition Q (computer-assisted).** (L), (R) and (Lt) hold for all 27 primitive monotone q = 1 residual classes with per ≤ 20, and for all 24 with per 22–26. So none of these 51 classes has an infinite staircase, and on each, c_X(z) = (z + p)/(4p) on [p, p + 1].
- The 27 with per ≤ 20 include the two classes settled in the literature: (5;1) = 5·H_{1/5}, and (4;1,1,1,1), which contains E(3,4).
- Capacities are exact: an exhaustive convex-lattice-path DP, agreeing with (2.7). For monotone Ω, monotone paths suffice: down-closure preserves ℓ_Ω and does not decrease the lattice count (Hutchings' Ex. 4.16(a), quoted after CGHMP Thm 2.15).
- The main session independently re-implemented the check: capacities from (2.7), and H_p by direct lattice counting (scripts/experiments/residual/recheck.py).
- Control: for (5;1) the computation reproduces BHM's onset t0 = 42 and their Claim 97 table exactly.
- Lemmas A and B were also brute-forced for p = 2…12, t ≤ 40p and 7 values of z (results/residual/pivot_lemma.log).
- Re-certified without [W], by Corollary G′ (§3d): 52/52, including (6,8).

**Status of the residual family with per ≤ 20.** There are 72 primitive monotone classes, plus the non-monotone (6,8).

| Outcome | Classes |
|---|---|
| Fail (6.3) | 28 |
| Proposition 5(a)+(b) | 16 |
| Theorem P | all 27 with q = 1, including (5;1) and (4;1,1,1,1), which are also known from the literature; and the non-monotone (6,8), by Theorem 68 (§3d) |
| Theorem Q | (11;7,2,2,2,2) (§3e) |
| Open | none |

Both former open cases are now settled. §3e covers all 348 monotone classes with per ≤ 26.

**Conjecture P.** Every primitive monotone q = 1 residual class satisfies (L), (R) and (Lt). For p = 10, 11, 12 the enumeration with per ≤ 26 finds exactly the classes (p+j+2; p+j, 2^j, 1^4), 0 ≤ j ≤ p − 4. Conjecture W (§3d) is the sharper statement cap ≡ H_p for this family. Both are now proved, for every q = 1 domain, monotone or not: Theorem 6 and Theorem W (§3f).

## 3d. Theorem G: the dual of (2.7), eventual periodicity for every convex domain, and (6,8)

The q = 1 certificates in §3c needed Wormleighton's periodicity theorem, which covers only monotone domains. This section proves that periodicity directly from (2.7), with an explicit onset, for every convex toric domain. As a consequence the non-monotone (6,8) has no staircase.

**Notation.**
- Weights (b; b_1, …, b_n) are positive integers with gcd 1, taken from CGHMP's weight expansion of a convex toric domain, monotone or not (CGHMP §1.1, footnote 3).
- per = 3b − Σb_i, vol = b² − Σb_i² > 0, and S(t) = (t² + per·t)/(2vol).
- Tri(D) = (D+1)(D+2)/2 and τ(e) = e(e+1)/2. For w = (D; e) ∈ Z^{1+n}, Q(w) = Tri(D) − Στ(e_i), and the level of w is ⟨w⟩ = bD − Σb_i e_i.
- A = (b; b_1, …, b_n), so ⟨A⟩ = vol. Also g(x) = Σ_{i≥1} x_i² − x_0², C = per²/(8vol) + (n−1)/8 and gap0 = (1/8)Σ(b² − b_i²).
- Q(w) = (w·w − K·w)/2 + 1 is the Riemann–Roch χ on CP²#n(−CP²) with K = (−3; −1, …, −1), and ⟨w⟩ = A·w. This is Wormleighton's algebraic picture, with the non-negative orthant in place of the nef cone.

**Proposition G1 (the dual of (2.7)).** Let X be a convex toric domain with weights (b; b_i). For every integer t ≥ 0,

cap_X(t) = max{ Q(D, e) : (D, e) ∈ Z^{1+n}_{≥0}, bD − Σb_i e_i ≤ t }.

In particular, Lemma E (§1) is sharp.

*Proof.*
1. (2.7) reads c_k(X) = inf_l [c_{k+l}(B(b)) − c_l(⊔B(b_i))], with c_l(⊔B(b_i)) = max_{Σl_i = l} Σc_{l_i}(B(b_i)). Every term is an integer, so the infimum is attained and c_k(X) ∈ Z. Hence c_k(X) ≤ t iff some (l_i) satisfies c_{k+Σl_i}(B(b)) ≤ t + Σc_{l_i}(B(b_i)).
2. Let e_i be the level of l_i, so that c_{l_i}(B(b_i)) = b_i e_i and τ(e_i) ≤ l_i. Replacing l_i by τ(e_i) keeps the right side and does not increase the index on the left, and c_j(B(b)) is non-decreasing in j. Every e_i ≥ 0 arises this way.
3. For u ≥ 0, c_j(B(b)) ≤ u iff j ≤ Tri(⌊u/b⌋) − 1. So c_k(X) ≤ t iff k ≤ Tri(⌊(t + Σb_i e_i)/b⌋) − 1 − Στ(e_i) for some e ∈ Z^n_{≥0}.
4. Hence {k : c_k(X) ≤ t} = {0, …, G − 1}, with G = max_e [Tri(⌊(t + Σb_i e_i)/b⌋) − Στ(e_i)]. For fixed e, ⌊(t + Σb_i e_i)/b⌋ is the largest D ≥ 0 with bD − Σb_i e_i ≤ t, and Tri is increasing. ∎

**Lemma G2 (one level).** Fix L. Put M = L + per/2 and v*(L) = (Mb/vol − 3/2; Mb_i/vol − 1/2). For every real w with ⟨w⟩ = L:
- (a) w − v*(L) lies in A^⊥ = {b x_0 = Σb_i x_i}, and Q(w) = S(L) + C − g(w − v*(L))/2.
- (b) On A^⊥, g(x) ≥ (vol/b²)|x′|² and |x_0| ≤ (√(Σb_i²)/b)|x′|, where x′ = (x_1, …, x_n).
- (c) Hence Q(w) ≥ S(L) + C − G implies |e − e*|² ≤ 2b²G/vol and |D − D*| ≤ (√(Σb_i²)/b)·√(2b²G/vol).

*Proof.*
1. Put X = D + 3/2 and Y_i = e_i + 1/2. Then Q = (X² − ΣY_i²)/2 + (n−1)/8 and bX − Σb_iY_i = M.
2. With the Lorentz form q, y = (X; Y) and y* = (M/vol)A: q(A, y − y*) = 0 and q(y) = M²/vol + q(y − y*). Also M²/(2vol) = S(L) + per²/(8vol). This gives (a).
3. (b) is Cauchy–Schwarz applied to b x_0 = Σb_i x_i. (c) follows. ∎

**Lemma G3.** Every level set P_L = {w ∈ Z^{1+n} : ⟨w⟩ = L} is non-empty (because gcd = 1), and F_unc(L) = max_{P_L} Q exists. The function φ(L) = F_unc(L) − S(L) satisfies:
- (a) φ(L + vol) = φ(L);
- (b) C − gap0 ≤ φ ≤ C.

*Proof.*
1. By Lemma G2, the super-level sets of Q on P_L are finite, so the maximum exists.
2. (a): w ↦ w + A maps P_L bijectively onto P_{L+vol}, and v*(L + vol) = v*(L) + A.
3. (b), upper bound: g ≥ 0 on A^⊥.
4. (b), lower bound: the vectors u_i = b_i ε_0 + b ε_i lie in A^⊥ ∩ Z^{1+n}, are linearly independent, and span A^⊥ over R. They generate a sublattice of finite index (256 for (6,8)), not all of A^⊥ ∩ Z^{1+n}. Fix w_0 ∈ P_L. Babai's nearest-plane algorithm, with the Gram–Schmidt vectors u_i* taken with respect to the positive definite form g on A^⊥, gives w ∈ w_0 + ΣZu_i ⊂ P_L with w − v* = Σδ_i u_i* and |δ_i| ≤ 1/2. Hence g(w − v*) ≤ (1/4)Σg(u_i*) ≤ (1/4)Σg(u_i) = (1/4)Σ(b² − b_i²). ∎

Coordinate-wise rounding in the u_i would not give this bound; for (6,8) it gives 10 > 9.

**Proposition G4 (orthant onset).** Let m ≤ min φ, R = b√(2(C − m)/vol), and let L0 be the least integer L with

(L + per/2)·b_min/vol ≥ 1/2 + R and (L + per/2)·b/vol ≥ 3/2 + R√(Σb_i²)/b.

Then for every L ≥ L0, every w ∈ P_L with Q(w) ≥ S(L) + m has D ≥ 0 and all e_i ≥ 0. So the orthant maximum F(L) = max{Q(w) : w ∈ P_L ∩ Z^{1+n}_{≥0}} equals F_unc(L).

With m = C − gap0 this gives L0 ≤ ⌈vol(3/2 + R0)/b_min − per/2⌉, where R0 = (b/2)√(Σ(b² − b_i²)/vol). For (6,8) the two values are 49 and 57.

*Proof.* Apply Lemma G2(c) with G = C − m: e_i ≥ Mb_i/vol − 1/2 − R ≥ 0 and D ≥ Mb/vol − 3/2 − R√(Σb_i²)/b ≥ 0. Every maximiser has Q = S(L) + φ(L) ≥ S(L) + m. ∎

**Theorem G (eventual periodicity).** Let X be a convex toric domain with primitive integral weights, monotone or not. Let:
- m = min φ and Mx = max φ (over one period);
- L0 be as in Proposition G4, and L0′ = max(L0, 1);
- t1 be the least t ≥ L0′ with (T1) (2t − 1 + per)/(2vol) ≥ Mx − m and (T2) S(t) + m ≥ cap_X(L0′ − 1).

Then **cap_X(t) = S(t) + φ(t mod vol) for all t ≥ t1.**

A priori version, with no lattice search: replace m by C − gap0, Mx by C, and cap_X(L0′ − 1) by max(1, S(L0′ − 1) + C). In closed form, t1 can be taken as the least t ≥ L0′ with 2t − 1 + per ≥ vol·Σ(b² − b_i²)/4 and S(t) ≥ 1 + gap0 − C.

*Proof.*
1. By Proposition G1, cap_X(t) = max(cap_X(L0′ − 1), max_{L0′ ≤ L ≤ t} F(L)).
2. For L0′ ≤ L ≤ t − 1: F(L) ≤ S(L) + φ(L) ≤ S(t − 1) + Mx ≤ S(t) + m. The last step is (T1), which persists for t ≥ t1 because S(t) − S(t − 1) increases.
3. By (T2), cap_X(L0′ − 1) ≤ S(t) + m.
4. By Proposition G4, F(t) = S(t) + φ(t) ≥ S(t) + m.
5. Hence cap_X(t) = F(t) = S(t) + φ(t).

For the a priori version, Lemma G3(b) bounds m and Mx. Orthant points with level in [0, L0′ − 1] have Q ≤ S(L0′ − 1) + C by Lemma G2(a). Orthant points with negative level are counted in cap_X(0), and cap_X(0) = 1 because c_1(X) > 0: X contains a small ball, and ECH capacities are monotone under inclusion. ∎

So, given (2.7), Theorem G recovers the periodicity in Wormleighton's (♣) for every convex toric domain, with an explicit onset and without his "attained values" criterion. The only domain-specific input is c_1(X) > 0.

**Theorem 68.** For (6,8), with weights (4;2,1,1,1,1), cap_X(t) = H_2(t) for every integer t ≥ 0. Consequently (6,8) has no infinite staircase: c_X(z) = (z + 2)/8 on [2, 3], and c_X ≡ 1/2 on (2 − δ, 2] for some δ > 0.

*Proof.*
1. Data: per = 6, vol = 8, C = 17/16, gap0 = 9, R0 = 6. The a priori L0 is 49, and (T1) reads 2t + 5 ≥ 144, so t1 = 70.
2. For t ≥ 70, cap_X − S depends only on t mod 8, by Theorem G. H_2 − S is 8-periodic by Lemma B.
3. Finite check: cap_X(t) = H_2(t) for 0 ≤ t ≤ 77 (run to t = 400). Two independent exact computations agree: Proposition G1 by a knapsack table with a certified window (t ≤ 400), and (2.7) directly with a certified truncation window (t ≤ 249).
4. For t ≥ 78, take t′ ∈ [70, 77] with t′ ≡ t (mod 8). Then cap_X(t) − S(t) = cap_X(t′) − S(t′) = H_2(t′) − S(t′) = H_2(t) − S(t).
5. In particular (L) holds. (R) holds: c_7(X) = 8 ≤ 4p. (Lt) holds at m = 1: the last index of value 1 in N(2) is k = 1, and c_1(X) = 2 ≤ 2. Theorem P (i)–(iii), which do not use monotonicity (§3c), give the rest. ∎

Robustness, checked by the referee:
- The exact φ is φ(r) = 1, 9/16, 1, 5/16, 1/2, 9/16, 1/2, 5/16 for r = 0, …, 7, equal to H_2 − S on every class. The sharp onset is t1 = 15, and in fact cap − S = φ(t mod 8) from t = 0.
- The standard-position expansion of Ω is (6;4,2,2,1,1,1,1) = W(2,2). It is Cremona-equivalent to (4;2,1,1,1,1) and gives the same capacities.
- A lattice-path DP over all convex lattice polygons in the quadrant, non-monotone and degenerate ones included, uses no weight expansion and no (2.7). On Ω = conv{(0,0), (2,0), (4,2), (0,1)} it equals H_2 for t ≤ 96, and it gives c_1 = 2 and c_7 = 8. Checks of this DP: it matches the monotone DP on 5 domains, and CGHMP footnote 9's formula for the non-monotone (3;1^5) quadrilateral for t ≤ 60.
- CGHMP's convex toric domains (§1, after [CG1] Def. 1.1) are not required to be monotone. Their footnote 9 itself applies (2.7) to a non-monotone quadrilateral.

**Corollary G′ (finite check without [W]).** Let X be a q = 1 residual class, monotone or not. Then (L) holds for all t iff it holds for 0 ≤ t < t1 + 4p, with t1 from Theorem G. The proof is the same as steps 2–4 of Theorem 68, with Lemma B. Corollary G′ replaces Corollary P′ and removes its question of how to read Wormleighton's onset.

Re-certification (scripts/experiments/residual/certify_q1_G.py) uses the sharp onsets, with φ computed exactly:
- a lower bound from an explicit orthant point;
- an exhaustive search over the region Lemma G2(c) guarantees, with equal weights grouped by Cauchy–Schwarz and a balanced split.

All 51 monotone q = 1 classes with per ≤ 26, plus (6,8), are certified for (L), (R) and (Lt) for all t, with t1 ≤ 385 (52/52). This re-proves Proposition Q without Wormleighton.

**Conjecture W (now Theorem W, §3f).** For W(p, j) = (p+j+2; p+j, 2^j, 1^4), with p ≥ 2 and j ≥ 0, cap ≡ H_p. Here cap is the counting function of the (2.7) sequence of the weight vector.
- 47 of the 52 certified classes satisfy cap ≡ H_p. They are exactly the W(p, j) with j ≤ p − 4, plus (6,8) = W(2,0).
- The other five have (L) strict somewhere: (4;1,1,1,1), (5;2,2,1), (5;2,1), (7;4,3) and (5;1).
- PROVED, computer-assisted, for 2 ≤ p ≤ 12 and 0 ≤ j ≤ 8, 99 vectors (family_check.py). Each is proved by Theorem G plus a finite check.
- Theorem G needs c_1 > 0, and this fails for some weight vectors that are not domains: (3;2,2), (4;3,2) and (5;4,2) have c_1 = 0. For W(p, j) it holds: Cremona moves (W(p, j) → W(p, j−2) on (p+j, 2, 2), and W(p, 1) → W(p, 0) on (p+1, 2, 1)) reduce it to (p+2; p, 1^4). That vector is reduced and non-negative, so ⊔B(b_i) ⊔ B(ε) embeds in B(b). ECH monotonicity and the disjoint-union formula then give c_1 > 0.
- Only W(p, j) with j ≤ p − 4, and (6,8), are known to be realised by domains.
- A proof for all p and j would settle (L) for the whole family, which is the main open part of Conjecture P. Q(w) and the level are Cremona-invariant, but the orthant is not.

Scripts (scripts/experiments/residual/; logs in results/residual/):
- capformula.py: library for Proposition G1, Lemmas G2–G3, Proposition G4 and the onsets.
- onset68.py: Theorem 68.
- certify_q1_G.py: Corollary G′, 52/52.
- family_check.py: Conjecture W instances, 99/99.
- identity_check.py: Proposition G1 against (2.7) on 18 domains (12 monotone, 6 non-monotone), and against the lattice-path DP.
- general_check.py: Theorem G's predictions on 99 domains, including 30 random non-monotone polygons.
- lp_general.py: the referee's no-expansion DP for (6,8).

Referee: review/opus-theoremG.md (verdict MINOR; all fixes applied above).

## 3e. Theorem Q: the pivot for a0 = p/q with q ≥ 2, and the census for per ≤ 26

Theorem P's pivot pairs row y0 with row ⌊t/2p⌋ − y0. For q ≥ 2 this fails, because the fractional parts of x_{a0}(n) depend on n mod q. The fix is to reflect within a residue class. A right-side line that is strictly steeper than the volume tangent (δ ≥ 1 below) then removes the unpaired rows.

**Setting.**
- Coprime integers p > q ≥ 1, and a0 = p/q.
- Integers m′ ≥ 0 and n′ ≥ 1. Put c = 2(qm′ + pn′), δ = pn′ − qm′, and λ(z) = (m′ + n′z)/c, so λ(a0) = 1/(2q).
- For integer t ≥ 0 and real z > 0, ehr_z(t) = #{(m, n) ∈ Z²_{≥0} : m + nz ≤ tλ(z)}, the cap of λ(z)^(−1)·E(1, z).
- Row n of ehr_z has right end x_z(n) = tλ(z) − nz and contributes max(0, ⌊x_z(n)⌋ + 1). Write x_0(n) = x_{a0}(n) = (t − 2pn)/(2q) ∈ (1/2q)Z.
- ehr_{a0}(t) = #{2qm + 2pn ≤ t} = cap_{E(2q,2p)}(t).
- Pivot: n* = tn′/c. With s = z − a0 > 0, (P) x_z(n) = x_0(n) + s(n* − n).
- (F1) x_0(n*) = tm′/c, so x_0(n) > 0 for n < n*. (F2) x_0(n) ≥ 0 iff n ≤ t/(2p). (F3) n* ≤ t/(2p), since 2pn′ ≤ c. Also x_0(2n* − y) = −tδ/(qc) + yp/q, since c − 4pn′ = −2δ.
- L0(t) = #{n ∈ Z : n* < n ≤ t/(2p), x_0(n) ∈ Z} and **H(t) = ehr_{a0}(t) − L0(t)**. For odd t, L0 = 0.
- S(t) = (t² + 2(p+q)t)/(8pq).
- For q = 1 and (m′, n′) = (p, 1), H = H_p of §3c, since then L0 = [t even](⌊t/2p⌋ − ⌊t/4p⌋) = D − δ(t).

**Decomposition.** For s > 0, row n < n* gains g(n) = #Z ∩ (x_0(n), x_z(n)]. Row n > n* loses ℓ(n) = #Z_{≥0} ∩ (x_z(n), x_0(n)]. The row n = n* is unchanged. Split ℓ = ℓ_0 + e, with ℓ_0(n) = [x_0(n) ∈ Z_{≥0}] and e(n) = #Z_{≥0} ∩ (x_z(n), x_0(n)) (open on the right). By (F2), Σ_{n>n*} ℓ_0 = L0(t). Hence

(★) ehr_z(t) − H(t) = Σ_{n<n*} g(n) − Σ_{n>n*} e(n).

**Lemma Q1 (H is the right limit).** For each integer t there is ε(t) > 0 with ehr_z(t) = H(t) for z ∈ (a0, a0 + ε(t)). Hence (L) below is necessary for c_X ≤ λ on any interval (a0, a0 + ε).

*Proof.* For small s, no shift s(n* − n) reaches the next integer: every g(n) = 0, and every interval (x_z(n), x_0(n)) is integer-free. Necessity: c_X ≤ λ on (a0, a0 + ε) gives ehr_z ≥ cap_X there, and letting z → a0+ at fixed t gives cap_X(t) ≤ H(t). ∎

**Lemma Q2 (pivot).** Assume δ ≥ 0. Let t ≥ 0 be an integer and z = a0 + s with s > 0. Then ehr_z(t) ≥ H(t) in each of these cases:
- (i) q = 1;
- (ii) m′ = 0;
- (iii) q ≥ 2, δ ≥ 1 and t ≥ t1 := cp(q−1)/δ;
- (iv) q ≥ 2, δ ≥ 1, m′ ≥ 1 and s ≤ s0 := δ/(2q²(q−1)m′).

*Proof.* By (★) it suffices to show Σ_{n>n*} e(n) ≤ Σ_{n<n*} g(n). Write f(n) = {x_0(n)} ∈ (1/2q)Z.

*Step 0 (formulas).*
- For a gain row n′ < n*, with β = n* − n′: g(n′) = ⌊f(n′) + sβ⌋. Here x_0(n′) > 0 by (F1).
- For a loss row n > n*, with α = n − n* and A = x_0(n): e(n) ≤ #Z ∩ (A − sα, A). This is ⌈sα⌉ − 1 if f(n) = 0, and max(0, ⌈sα − f(n)⌉) if f(n) > 0. If A ≤ 0 then e(n) = 0. Rows with x_z(n) < 0 only make e smaller.

*Step 1 (pairing).*
- Let p̄ satisfy p̄p ≡ 1 (mod q), and let N be the largest integer ≤ 2n* with N ≡ p̄t (mod q). Then ⌊2n*⌋ − (q − 1) ≤ N ≤ 2n*, and N may be negative.
- For each integer n with n* < n ≤ N, put n′ = N − n. Then 0 ≤ n′ < n*, the map is injective, and β = α + (2n* − N) ≥ α.
- Since Np ≡ t (mod q), x_0(n) + x_0(N − n) = (t − Np)/q ∈ Z. So either f(n) = f(N − n) = 0, or f(n) + f(N − n) = 1.
  - If f(n) = 0: e(n) ≤ ⌈sα⌉ − 1 ≤ ⌊sα⌋ ≤ ⌊sβ⌋ = g(N − n).
  - If f(n) = f > 0: e(n) ≤ max(0, ⌈sα − f⌉) ≤ max(0, ⌊sα − f⌋ + 1) = max(0, ⌊sα + (1 − f)⌋) ≤ ⌊sβ + f(N − n)⌋ = g(N − n).
- So the paired loss rows are dominated by distinct gain rows, and g ≥ 0 on the rest.

*Step 2 (unpaired loss rows, n > max(n*, N)): e(n) = 0.*
- (ii) m′ = 0: then n* = t/(2p), so x_0(n) < 0 for n > n*.
- (i) q = 1: then N = ⌊2n*⌋ and n > 2n*, so x_0(n) < x_0(2n*) = −tδ/c ≤ 0.
- (iii): n ≥ N + 1 > 2n* − q + 1, so x_0(n) < −tδ/(qc) + (q − 1)p/q ≤ 0, using t ≥ t1.
- (iv): if t ≥ t1, use (iii). If t < t1, every loss row is empty, paired or not. A row with e(n) > 0 has x_0(n) > 0, so n* < n < t/(2p) and α < t/(2p) − tn′/c = tqm′/(pc) < q(q−1)m′/δ. Hence sα < 1/(2q). Since x_0(n) ∈ (1/2q)Z, the interval (x_0(n) − sα, x_0(n)) contains no integer, so e(n) = 0. This is where s0 comes from. ∎

The hypotheses are needed. Beyond s0 with t < t1, (11;7,2,2,2,2) has failures, for example at z = 423/119 with t = 141. For tangent lines with q ≥ 2 (δ = 0), H is not a uniform lower bound: for every s > 0 there are t ≈ C/s with ehr_z(t) = H(t) − 1 (scripts/experiments/residual/delta0.py). No class with per ≤ 26 has such a line.

**Lemma Q3 (period increment).** Assume δ ≥ 0. Then (H − S)(t + 4pq) − (H − S)(t) is 0 for odd t and lies in {0, 1} for even t. In particular, H − S is non-decreasing along t ↦ t + 4pq.

*Proof.*
1. (m, n) ↦ (m, n + 2q) maps {2qm + 2pn ≤ t} bijectively onto the points of {2qm + 2pn ≤ t + 4pq} with n ≥ 2q. Summing over the first 2q rows gives ehr_{a0}(t + 4pq) − ehr_{a0}(t) = t + 2pq + p + q + [t even] (pn mod q takes each residue twice). And S(t + 4pq) − S(t) = t + 2pq + p + q. So ehr_{a0} − S gains exactly [t even].
2. For odd t, L0 = 0. For even t, the interval (n*, t/(2p)] moves by 2q at the top and by ℓ = 4pqn′/c at the bottom. Since δ ≥ 0, ℓ ∈ [q, 2q]. The residue class of admissible n is unchanged. So the top gains 2 points of the class and the bottom loses 1 or 2.
3. Hence H − S changes by 1 − (2 − #) = # − 1 ∈ {0, 1}, where # ∈ {1, 2} is the number lost at the bottom. For q = 1 and δ = 0, ℓ = q and the change is 0 (Lemma B). For δ < 0 the change −1 occurs. ∎

**Theorem Q.** Let X be a residual convex toric domain (a0 = p/q, per = 2(p+q), vol = 4pq). Take a line (m′, n′) as in the setting, with δ ≥ 0, and δ ≥ 1 if q ≥ 2 and m′ ≥ 1. Let ε1 > 0 be the first z > a0 at which some value m + nz crosses m′ + n′z, and let k = #{(m, n) : m + nz < m′ + n′z} for z ∈ (a0, a0 + ε1). Then N_k(z) = m′ + n′z on [a0, a0 + ε1], with the endpoints by continuity. Assume:
- **(L)** cap_X(t) ≤ H(t) for every integer t ≥ 0;
- **(R)** c_k(X) ≤ c;
- **(Lt)** the hypothesis of Proposition 5(a) for some m.

Then:
1. c_X ≤ λ on (a0, a0 + s0], and on all of (a0, ∞) if q = 1 or m′ = 0. Also c_X(a0) = 1/(2q).
2. c_X = λ on [a0, a0 + min(s0, ε1)].
3. c_X ≡ 1/(2q) on (a0 − η, a0] for some η > 0.
4. X has no infinite staircase.

*Proof.*
1. Lemma Q2, (L) and Lemma C (§3c; integer t suffices) give the bound. Then c_X(a0) ≤ λ(z) → 1/(2q) as z → a0+, and the volume bound gives equality.
2. By (R), c_X(z) ≥ N_k(z)/c_k(X) ≥ λ(z).
3. Proposition 5(a), with c(a0) = 1/(2q) from part 1.
4. As in Theorem P(iii): packing stability and the proof of CGHMP Thm 1.13 force any limit point of singular points to be a0, but c_X is constant just left of a0 and affine just right of it. ∎

Note that (L) implies (6.3) for every t, since H ≤ ehr_{a0}.

**Corollary Q′ (finite check).** Let X be a residual class, monotone or not, with t1(G) the onset of Theorem G (§3d), and let the line have δ ≥ 0. Then (L) holds for all t iff it holds for 0 ≤ t < t1(G) + vol.

*Proof.* For t ≥ t1(G), write t = t′ + j·vol with t′ ∈ [t1(G), t1(G) + vol). Then (cap_X − S)(t) = (cap_X − S)(t′) ≤ (H − S)(t′) ≤ (H − S)(t), by Theorem G and then Lemma Q3 (vol = 4pq). ∎

Wormleighton's Thm 5.11, in the doubled reading of Corollary P′, gives the same reduction for monotone domains. Its onsets agree with Theorem G's to within one, except for (16;10,3,3,3,3), where Theorem G's is later (497 against 438). In every case the checked ranges cover both.

**Proposition Q2 (computer-assisted).** Each of the following classes satisfies (L), (R) and (Lt) for the line given, with δ = 1. So none has an infinite staircase, and c_X = λ on the whole interval shown.

| Class | a0 | Line | k | t1 (Lemma Q2) | s0 | c_X = λ on | Left side |
|---|---|---|---|---|---|---|---|
| (11;7,2,2,2,2) | 7/2 | (3+z)/26 | 10 | 182 | 1/24 | [7/2, 4] | c_X ≡ 1/4 on [1, 7/2] |
| (13;9,2,2,2,2) | 9/2 | (4+z)/34 | 13 | 306 | 1/32 | [9/2, 5] | c_X ≡ 1/4 on [1, 9/2] |
| (15;11,2,2,2,2) | 11/2 | (5+z)/42 | 16 | 462 | 1/40 | [11/2, 6] | c_X ≡ 1/4 on [1, 11/2] |
| (17;13,4,2,2,2,2) | 11/2 | (5+z)/42 | 16 | 462 | 1/40 | [11/2, 6] | c_X ≡ 1/4 on [1, 11/2] |
| (16;10,3,3,3,3) | 10/3 | (3+z)/38 | 10 | 760 | 1/108 | [10/3, 4] | c_X ≡ 1/6 on [1, 10/3] |

How each column is established:
- **The interval beyond s0** comes from an exact event sweep. For t < t1, it checks cap_X(t) ≤ ehr_z(t) at every breakpoint of z ∈ (a0, a0 + ε1] (range_scan.py). For t ≥ t1, Lemma Q2(iii) applies.
- **Left side:** c_1(X) = 2q in all five classes. Since N_1 = 1 on [1, ∞) and c_X is non-decreasing, c_X ≡ 1/(2q) on [1, a0].
- **Equivalence:** (17;13,4,2,2,2,2) is Cremona-equivalent to (15;11,2,2,2,2), and their capacities are identical.

The rigour of (L) rests on exact capacities, and in particular on upper bounds for cap_X. Truncated (2.7) sequences give upper bounds on c_k, which are lower bounds on cap, so they serve only as a consistency check. The capacities come from three exact methods, which all agree on the ranges used:
- the exhaustive convex-lattice-path DP lp.dp (CGHMP Thm 2.15, with the monotone-path reduction);
- the referee's independent DP (refQ/caps.py);
- Proposition G1 (§3d) with its certified window.

**Family (p+4; p, 2⁴), p odd ≥ 7.**
- Ω_p = (0,4), (p−6,4), (p+2,2), (p+2,0) is a monotone domain with these weights, for every odd p ≥ 7.
- The line is ((p−1)/2 + z)/(4p − 2), with k = (3p − 1)/2 and δ = 1. (Lt) at m = 1 holds automatically.
- Proved (computer-assisted) for p = 7, 9, …, 23. The sources are family2.py and family2.log, plus the Theorem G route in refQ/thmG_family.py.
- **Conjecture:** the same holds for every odd p ≥ 7. More generally, every q ≥ 2 residual class that satisfies (6.3) but fails Proposition 5(b) has a right-side line with δ ≥ 1 satisfying (L) and (R). Every case found has δ = 1.

**Census: all primitive monotone residual classes with per ≤ 26.** There are 348 classes (scripts/experiments/residual/census.py and table.py).

| per | Fail (6.3) | Proposition 5 | Theorem P (q = 1) | Theorem Q | Open | Total |
|---|---|---|---|---|---|---|
| 8 | 0 | 0 | 2 | 0 | 0 | 2 |
| 10 | 0 | 1 | 2 | 0 | 0 | 3 |
| 12 | 0 | 0 | 3 | 0 | 0 | 3 |
| 14 | 4 | 4 | 5 | 0 | 0 | 13 |
| 16 | 4 | 0 | 4 | 0 | 0 | 8 |
| 18 | 9 | 7 | 5 | 1 | 0 | 22 |
| 20 | 11 | 4 | 6 | 0 | 0 | 21 |
| 22 | 46 | 15 | 7 | 1 | 0 | 69 |
| 24 | 22 | 0 | 8 | 0 | 0 | 30 |
| 26 | 134 | 31 | 9 | 3 | 0 | 177 |
| **All** | **230** | **62** | **51** | **5** | **0** | **348** |

How the classes were decided:
- **Fail (6.3):** each has a witness k ≤ 5, from upper bounds on c_k.
- **Proposition 5:** decided by "≤" certificates at the last tight indices, which are also upper bounds.
- **Theorem Q:** if Proposition 5(b) fails, take the tight index whose right-side value m′ + n′z has the largest slope n′/c_k, and certify that line. This choice is only a search heuristic. Any line that passes (L) and (R) equals c_X on a right neighbourhood, so it is unique.
- **Independent recheck:** the referee rechecked all 297 q ≥ 2 records with an independent DP, and spot-checked 5 random classes with three capacity methods.

Dependencies:
- the completeness of classes26.json (classes.py);
- Theorem P with Corollary G′ for the 51 q = 1 classes;
- §1–2 for the necessity of (6.3).

Non-monotone residual classes were not enumerated. The only one examined is (6,8), which is settled in §3d.

Scripts (scripts/experiments/residual/; logs in results/residual/):
- pivq.py: H, L0, S.
- certq.py: the Theorem Q certificate.
- range_scan.py: the exact intervals.
- case7_2.py: all checks for (11;7,2,2,2,2).
- census.py, table.py: the census.
- pivot_test.py, sanity_pivot_test.py: brute force of Lemmas Q1–Q3.
- delta0.py: the δ = 0 counterexamples.
- cremona_range.py: Cremona packing certificates.
- family2.py, famsearch2.py: the family.
- refQ/: the referee's independent re-implementation. It contains lemma2_bf.py (exact brute force of Lemmas Q1–Q3, about 100k checks, 0 failures), caps.py, certQ_indep.py, thmG_check.py and thmG_family.py.

Referee: review/opus-theoremQ.md (verdict MINOR; all fixes applied above).

## 3f. Theorem 6: integer a0 in general

**Theorem 6.** Let X_Ω be a rational convex toric domain, monotone or not, in the residual family with integer a0 = p (q = 1). Then X_Ω has no infinite staircase. Moreover c_X(z) = (z + p)/(4p) on [p, p + 1], and c_X ≡ 1/2 on (p − δ, p] for some δ > 0.

At primitive scale (§1), Ω is a lattice polygon with B = per = 2p + 2 lattice boundary points and 2·Area = vol = 4p. Pick's theorem gives I = p interior lattice points. Also p ≥ 2: p = 1 would give I = 1, and a lattice polygon with one interior point is reflexive. The proof has two cases.
- Ω has lattice width 2 (Theorem H). A Riemann–Roch maximisation on conic bundles gives (L) for every such polygon at once.
- Otherwise Ω is one of 18 polygons, all with p ≤ 6 (Theorem C). Each is checked directly.

Theorem P (§3c) then applies. Its parts (i)–(iii) do not use monotonicity.

**Lemma F (the lattice-path formula, convention).** For a convex lattice polygon Λ anywhere in R², possibly a segment or a point, set ℓ_Ω(Λ) = Σ_e len(e)·h_Ω(ν_e). Here len(e) is the lattice length of edge e, ν_e is its primitive outer normal, and h_Ω is the support function of Ω. Then

c_k(X_Ω) = min{ ℓ_Ω(Λ) : Λ a convex lattice polygon with |Λ ∩ Z²| ≥ k + 1 }.

In particular, ℓ_Ω(Λ) = D_Λ·D_Ω (a mixed area), and c_k depends only on the AGL(2,Z) class of Ω.

*Proof.*
1. [CG1] (arXiv 1409.4378, Def. 1.1) allows non-monotone domains. The paths of [CG1] Def. A.6 run from (0, y(Λ)) to (x(Λ), 0) with x(Λ), y(Λ) ≥ 0, and the case of 0 is allowed. Their edge angles are non-decreasing in (0, 3π/2). So the regions they bound are exactly the convex lattice polygons Λ with 0 ∈ Λ ⊂ R²_{≥0}, and the formula over these regions is [CG1] Cor. A.12, which is CGHMP Thm 2.15.
2. ℓ_Ω is translation-invariant, since Σ_e len(e)ν_e = 0. Given any Λ, translate it so that min x = min y = 0, and let Λ′ = conv(Λ ∪ {0}).
   - The edges removed have outer normals in the open third quadrant. They cost 0, because 0 ∈ Ω ⊂ R²_{≥0}.
   - The edges added lie on the axes, and they also cost 0.
   - So ℓ_Ω(Λ′) = ℓ_Ω(Λ), Λ′ has at least as many lattice points, and Λ′ is a region of the form in step 1. This is the same truncation as [CG1] Thm A.1, Step 4.
3. Since c_k is non-decreasing in k, the minimum over |Λ ∩ Z²| ≥ k + 1 is c_k. ∎

The convention matters for non-monotone Ω. For Ω = conv{(0,0), (1,0), (5,4), (4,4), (0,1)} (p = 3, width 2 in the direction x − y), a formula that required a non-degenerate axis segment would give c_1 = 4. Lemma F, (2.7) and the no-expansion DP all give c_1 = 2.

**Lemma W1.** Let L ≥ 0, M = ⌊L/2p⌋, ℓ = ⌊L/2⌋, and P_ℓ(k) = Σ_{n=0}^{k} (ℓ − pn + 1) = (k+1)(2ℓ + 2 − pk)/2 for k ∈ Z. Then:
- H_p(L) = max_{k∈Z} [P_ℓ(k) − [L even]·⌈k/2⌉], with the maximum at k = M;
- H_p is non-decreasing;
- H_p(0) = 1.

*Proof.*
1. ehr_p(L) = P_ℓ(M). For L odd, D = δ = 0.
2. For L even, write L = 2pM + ρ with 0 ≤ ρ < 2p. Then D(L) − δ(L) = ⌈M/2⌉.
3. The increments Ψ(k) − Ψ(k−1) = ℓ + 1 − pk − [L even][k odd] are strictly decreasing.
4. With ℓ = pM + ρ′ (0 ≤ ρ′ ≤ p − 1), the increment is ≥ 0 at k = M and ≤ 0 at k = M + 1. So the maximum is at k = M.
5. Monotonicity:
   - For t odd, H(t+1) − H(t) = ⌊(t+1)/2p⌋ + 1 − ⌈(t+1)/4p⌋ + δ(t+1) ≥ 0.
   - For t even, H(t+1) − H(t) = ⌈t/4p⌉ − δ(t) ≥ 0. ∎

**Proposition CB (conic bundles).** Let Y be a smooth projective surface with Pic Y = ZS ⊕ ZF ⊕ ⊕_i ZE_i, where:
- S² = −a with a ≥ 0, S·F = 1, F² = 0, E_i² = −1, and all other products are 0;
- K = −2S − (a + 2)F + ΣE_i.

This is F_a blown up repeatedly at points in fibres, with E_i the total transforms. Let w = 2S + kF − Σβ_iE_i with β_i ∈ {0, 1, 2}, w² = 4p and −K·w = 2p + 2. Then:
- exactly four β_i equal 1, and k = p + 1 + a + #{i : β_i = 2};
- max{χ(A) : A ∈ Pic Y, A·w = L} = H_p(L) for every L ≥ 0.

*Proof.*
1. Write n_b = #{β_i = b}. Then w² = −4a + 4k − n_1 − 4n_2 and −K·w = −2a + 2k + 4 − n_1 − 2n_2. Eliminating k gives n_1 = 4, and then the value of k.
2. For A = xS + yF − Σe_iE_i:
   - A·w = (k − 2a)x + 2y − Σβ_ie_i;
   - χ(A) = 1 + (−ax² + (2 − a)x)/2 + (x + 1)y − Στ(e_i).
3. Solve the level equation for y. The coordinates then separate:
   - a coordinate with β = 0 contributes at most 0;
   - a coordinate with β = 2 contributes e(2x + 1 − e)/2 ≤ x(x+1)/2;
   - a coordinate with β = 1 contributes e(x − e)/2 ≤ ⌊x²/4⌋/2.
4. Integrality of y is the parity condition L − (p+1+a+n_2)x + Σ_{β=1} e_i ≡ 0. For x odd, the optimal e ∈ {(x ± 1)/2} have both parities. For x even and L odd, one β = 1 coordinate must move off x/2, which costs 1/2.
5. The a-terms and the n_2-terms cancel. What remains is 1 + Φ_L(x), with Φ_L(x) = [(x+1)(L − px) + x]/2 − ε, where ε = 0 if x and L are both even and ε = 1/2 otherwise.
6. As polynomial identities in x:
   - L even: 1 + Φ_L(x) = P_ℓ(x) − ⌈x/2⌉;
   - L odd: 1 + Φ_L(x) = P_ℓ(x).
   Lemma W1 finishes the proof. ∎

Reduction lemma, used in Theorem H. Let Σ be a smooth complete fan containing the rays ±(0,1). Then the toric surface Y_Σ is F_a, for some a ≥ 0, blown up at torus-fixed points. The projection (x, y) ↦ x induces a toric P¹-fibration, which is the composite of the blow-downs and the ruling of F_a. *Proof* (written out by the second referee, review/opus-critical.md §2.1):
- Each open half-plane x > 0, x < 0 contains a ray, since cone((0,−1),(0,1)) is not strictly convex.
- On the right side, list v_0 = (0,−1), v_1, …, v_k, v_{k+1} = (0,1) counter-clockwise, with first coordinates x_i ≥ 1 for 1 ≤ i ≤ k. Smoothness gives v_{i−1} + v_{i+1} = b_iv_i, so x_{i−1} + x_{i+1} = b_ix_i.
- If k = 1 then v_1 = (1, c). If k ≥ 2, let j be the last index with x_j = max x_i. Then b_j·x_j = x_{j−1} + x_{j+1} lies in (0, 2x_j), so b_j = 1. Note: an arbitrary ray of maximal x can have b = 2, as for the middle ray of (0,−1), (1,0), (1,1), (1,2), (0,1).
- So D_j is a (−1)-curve. Deleting v_j leaves the smooth cone cone(v_{j−1}, v_{j+1}) (determinant b_j = 1), keeps ±(0,1), and commutes with the projection. The left side is the mirror image.
- After finitely many steps each side has one ray, (1, c) and (−1, c′). A shear (x, y) ↦ (x, y − cx), and if needed y ↦ −y, gives the fan of F_a with a = |c + c′|.
- Since every step commutes with the projection, the fibre class is the pull-back of the ruling of F_a, and the blown-up points lie on fibres. Total transforms then give the basis above. ∎
(redlemma_check.py, by the referee, reduces all 2413 smooth half-fans with k ≤ 8 and coordinates ≤ 9 this way.)

**Theorem H (width-2 polygons).** Let Ω be a lattice polygon of lattice width 2, with B = 2p + 2 and 2·Area = 4p. Then:
- |Λ ∩ Z²| ≤ H_p(ℓ_Ω(Λ)) for every convex lattice polygon Λ;
- hence (L) cap_X ≤ H_p holds for X = X_Ω, monotone or not;
- (R) c_{3p+1}(X) ≤ 4p;
- (Lt) holds with m = 1: c_1(X) ≤ 2.

*Proof.*
1. Put Ω in the strip −1 ≤ y ≤ 1. Given Λ, let Y be the toric surface of a smooth fan that refines the normal fans of Ω and Λ and contains ±(0,1). By the reduction lemma, Y is F_a blown up at fixed points, and the projection (n_x, n_y) ↦ n_x is a toric P¹-fibration with fibre F.
2. For w = D_Ω:
   - w·F = Σ_{ρ_x > 0} ρ_x·len_ρ(Ω), which is the height of Ω, namely 2;
   - w² = 2·Area = 4p and −K·w = B = 2p + 2;
   - 0 ≤ β_i = w·E_i ≤ w·F = 2, since w is nef and E_i and F − E_i are effective.
3. Pick's theorem gives χ(D_Λ) = (D_Λ² − K·D_Λ)/2 + 1 = Area(Λ) + B(Λ)/2 + 1 = |Λ ∩ Z²|, with no vanishing theorem needed. Also D_Λ·D_Ω = ℓ_Ω(Λ).
4. Proposition CB and monotonicity of H_p give |Λ ∩ Z²| ≤ H_p(ℓ_Ω(Λ)). Lemma F turns this into (L).
5. (R): take Λ = Ω, which has I + B = 3p + 2 lattice points and ℓ_Ω(Ω) = 2·Area = 4p.
6. (Lt): take Λ = a primitive lattice segment parallel to the lines y = const, e.g. [(0,0), (1,0)], so that ℓ_Ω(Λ) = h_Ω(0,1) + h_Ω(0,−1) is the width in the strip direction. It has 2 lattice points and ℓ_Ω(Λ) = width = 2, so c_1 ≤ 2. For a0 = p ≥ 2, the last index of value 1 in N(a0) is k = 1, so this is Proposition 5(a) with m = 1. ∎

**Lemma S.** For a lattice polygon with I ≥ 2, the following are equivalent: the interior lattice points are collinear; the polygon has lattice width 2.

*Proof.*
1. Suppose the interior points are collinear, placed on y = 0 and including (1,0) and (2,0). If a vertex v had |v_y| ≥ 2, the triangle conv((1,0), (2,0), v) would have area ≥ 1. By Pick it would contain a fourth lattice point. That point is a convex combination with positive weight on interior points, so it lies in int P, and it has y ≠ 0. This is a contradiction, so P lies in −1 ≤ y ≤ 1.
2. Conversely, width 2 in a direction u puts every interior point on the middle line. ∎

**Theorem C (classification; computer-assisted).** A lattice polygon with I = p ≥ 2 and B = 2p + 2 either has lattice width 2, or is one of exactly 18 polygons, distributed 7, 6, 2, 3 over p = 3, 4, 5, 6. Their weight vectors are (4;1^4) (7 polygons), (5;2,2,1) (6), (5;2,1) (2), (7;4,3) (2) and (5;1) (1).

*Proof.*
1. If the interior points are not collinear, the interior hull P^(1) is 2-dimensional. Then B ≤ B(P^(1)) + 9 ≤ I + 9, by Haase–Schicho ("Lattice polygons and the number 2i + 7", Amer. Math. Monthly 116 (2009) 151–165, arXiv:math/0406224, Lemma 11, whose proof needs P^(1) 2-dimensional, as here; the lemma also says equality holds iff P is a multiple of the standard triangle). With B = 2I + 2 this gives I ≤ 7. Equality at I = 7 would make P = kΔ, but (k−1)(k−2)/2 ≠ 7. So I ≤ 6.
2. Two independent exact enumerations of all lattice polygons with 2·Area ≤ 24 find the same 18 classes after normal form.
   - **The agent's enumeration** (enum2.py, run to I ≤ 17) grows polygons by one lattice point at a time within the layer Q(−1); that is Haase–Schicho Lemma 8.
   - **The referee's enumeration** (refW/strip_enum.py) puts the lattice-width direction vertical and pairs the left and right boundary chains by area. It uses no growth lemma.
   - Both reproduce Castryck's totals of polygons with I interior points (16, 45, 120, 211, 403, 714, 1023, 1830, 2700 for I = 1, …, 9), and find no non-collinear examples for 7 ≤ I ≤ 10 (the agent's run: none for 7 ≤ I ≤ 17). ∎

**The 18 polygons.** (L), (R) and (Lt) hold for each, by two independent routes.
- **Weight-free route (toric.py, refW/exc.py).**
  - Let Y be the minimal smooth resolution of Ω's normal fan, w = D_Ω, and F_unc(L) = max{χ(A) : A·w = L}.
  - Further blow-ups do not change F_unc, since χ(π*A − eE) = χ(A) − τ(e). So F_unc bounds |Λ ∩ Z²| for every Λ with ℓ_Ω(Λ) = L, as in Theorem H.
  - χ(A + w) = χ(A) + A·w + 3p + 1, and H_p satisfies the same shift (Lemma B). So F_unc − H_p is 4p-periodic, and F_unc ≤ H_p on [0, 4p) gives (L) for all t.
  - An explicit Λ with p lattice points and ℓ_Ω(Λ) = 2(p − 1) gives (Lt) with m = p − 1, and Λ = Ω gives (R).
  - The F_unc search uses a floating-point Fincke–Pohst bound with a safety margin.
- **Weight route (classify.py), exact arithmetic throughout:** Proposition G1 and Theorem G (Corollary G′) for the weights of every smooth-vertex placement.

**Proof of Theorem 6.**
1. By Theorem C, Ω has width 2 or is one of the 18 polygons.
2. In the first case Theorem H gives (L), (R) and (Lt). In the second case the certificates above give them.
3. Theorem P (i)–(iii) gives the conclusion. Its inputs are Lemma C (via Lemma F) and Proposition 5(a), and CGHMP Prop 2.1(4) and Thm 1.13; none of them uses monotonicity. ∎

**Theorem W (the (2.7) route; not needed for Theorem 6).** For W(p,j) = (p+j+2; p+j, 2^j, 1^4), cap ≡ H_p for all p ≥ 2, j ≥ 0, t ≥ 0. Here cap is the counting function of Proposition G1 for the weight vector, whether or not it is realised. This settles Conjecture W of §3d.

*Proof.* Put k = D − e_0. Then the level is 2D + (p+j)k − 2Σf_a − Σg_i, and Tri(D) − τ(D − k) = (k+1)D + 1 − k(k−1)/2. Solving for D splits Q into the same one-variable maximisations as Proposition CB, with a = 1 and n_2 = j. So the unconstrained level maximum is F(L) = 1 + max_k Φ_L(k) = H_p(L) for L ≥ 0. It remains to show the orthant maximum equals F.
1. **Negative levels.**
   - If k < 0, then Q ≤ Tri(D) − τ(D+1) = 0.
   - If k ≥ 0, a negative level gives (k+1)D < (k+1)(Σf + Σg/2 − (p+j)k/2). Using max_f[(k + 1/2)f − f²/2] = k(k+1)/2 and (kg − g²)/2 ≤ k²/8, this yields Q < 1 + k/2 − pk(k+1)/2 ≤ 1.
   So every orthant point of negative level has Q ≤ 0.
2. **Upper bound.** Orthant points at levels 0 ≤ L ≤ t have Q ≤ F(L) = H_p(L) ≤ H_p(t), and negative levels give Q ≤ 0.
3. **Attainment.** The orthant point with k = M, f_a = M, g_i ∈ {⌊M/2⌋, ⌈M/2⌉} (adjusted for parity), D = (t − pM + jM + Σg)/2 and e_0 = D − M has level t. It satisfies e_0 ≥ (pM − 2)/2 ≥ 0 and Q = H_p(t). ∎

So for W(p,j), cap(0) = 1, c_1 = 2 and c_{3p+1} = 4p, since H_p(2) = 2, H_p(4p−1) = 3p and H_p(4p) = 3p + 2. Every width-2 placement checked (p ≤ 13) has a weight expansion of the form W(p,j). The monotone ones are exactly those with j ≤ max(0, p − 4).

**What this leaves of Conjecture 1.23.** Theorems 4 and 6 and Proposition 5 together give the following. If a rational convex toric domain has an infinite staircase, then:
- its moment polygon is a scaling of a reflexive polygon; or
- it is in the residual family with non-integer a0 = p/q (q ≥ 2).

By §3e, no monotone class of the second kind with per ≤ 26 has a staircase. §3g extends this to per ≤ 42 and to the infinite family (p+2q; p, q⁴), and reduces the rest to Conjecture T. **§3h proves Conjecture T, so the second kind never has a staircase either (Theorem 8).**

**Status.**
- Found by a Claude (Opus) agent (review/theoremW-agent.md).
- Refereed by a separate Opus instance, verdict MINOR, all fixes applied (review/opus-theoremW.md).
- The referee re-implemented the following from scratch:
  - Theorem W (p = 13–16);
  - Proposition CB (21,000 cases);
  - toric F_unc on all width-2 classes with p ≤ 5;
  - the enumeration;
  - the 18 exceptions.
  It also read [CG1] for the convention in Lemma F.
- Not checked by a person.

Scripts are in scripts/experiments/qone/, with logs in results/qone/:
- wclosed.py: Lemma W1 and Theorem W.
- conic.py: Proposition CB.
- polylib.py, polyenum.py, enum2.py, filtercheck.py: the classification.
- toric.py, toric_check.py: the weight-free F_unc.
- classify.py: the weight route for the 18 polygons.
- lt_check.py: (R) and (Lt).
- hyper_extra.py: width-2 weight expansions.
- refW/: the referee's independent code, namely thmW.py, cb.py, width2.py, strip_enum.py, exc.py and diag.py.

## 3g. The fibre frame: q ≥ 2 reduced to a finite check, the family (p+2q; p, q⁴), and every class with per ≤ 42

*Added 2026-12-14 (night). Found by a Claude (Opus) agent (review/fibreF-agent.md, review/fibreT-agent.md). Refereed by a separate Opus instance, verdict MINOR on every part, all fixes applied below (review/opus-fibre.md). Not checked by a person.*

**Setting.** X is a residual class: a0 = p/q, per = 2(p+q), vol = 4pq, weights A = (b; b_1, …, b_n). Let w(a0) be the weight expansion of a0 and

W := (b; b_1, …, b_n, 2q·w(a0)) ∈ Z^{1+N}.

This is the ball-packing vector for "E(2q,2p) and the balls B(b_i) inside B(b)". A vector (d; m) means the class dL − Σ m_iE_i in a blow-up of CP², with the pairing dd′ − Σ m_im′_i and c_1 = 3d − Σ m_i. Then W is integral (2q·w(p/q) is), W² = (b² − Σb_i²) − 4q²|w(a0)|² = vol − 4q²·a0 = 0, and c_1(W) = per − 2q·Σw(a0) = 2(p + q) − 2q(a0 + 1 − 1/q) = 2. Put F := (1; 1, 0, …, 0) = L − E_1, the fibre class of a ruling. C̄ is the closure of the symplectic cone: {v : v² ≥ 0, v_0 ≥ 0, v·E ≥ 0 for every exceptional class E}.

**Literature used** (all checked against the papers by the agent and again by the referee).
- [CG1] (JDG 112 (2019)): Thm 1.2 (sharpness of ECH capacities, interior to interior), Thm 2.1 (concave into convex ⟺ an open ball packing of B(b)), Thm A.1 (= CGHMP (2.7)), Cor. A.3, Thm A.5 (= Choi–CG–Frenkel–Hutchings–Ramos, Thm 1.4).
- Karshon–Kessler (arXiv:1407.5312): Def 1.2 (reduced vectors), Thm 1.9, Lemmas 2.12, 2.15, 2.16 (Cremona moves are induced by diffeomorphisms, so they preserve exceptional classes and blow-up forms), 2.17 (the reduction algorithm), Lemma 3.10, and §6 facts (1)–(2), which they attribute to Li–Li (Asian J. Math. 6 (2002)) and Li–Liu (JDG 58 (2001)). These assume the standard canonical class, which holds throughout here (their Remark 6.1).
- McDuff–Schlenk (Annals 175 (2012)), Thm 1.2.2: a closed E(1,a) embeds in int B(μ) iff μL − Σw_iE_i lies in the open cone.
- CGHMP Prop 2.1(4) and Thm 1.13, for the last step, exactly as in Theorem P(iii).

**Lemma F (the fibre criterion).** For a residual class the following are equivalent:
- (a) (6.3), i.e. int E(2q,2p) ↪ int X;
- (b) W ∈ C̄;
- (c) the Cremona reduction algorithm applied to W ends at F.

Moreover, (6.3) fails iff the algorithm meets a negative entry.

*Proof.*
- (a)⇒(b): [CG1] Thm 1.2 and Thm 2.1 give an open ball packing. Blow up slightly shrunk closed balls (a line survives, so this is a blow-up form), apply Karshon–Kessler Lemma 2.12(c) to get v·E > 0 for the shrunk vector v, and let the shrinking tend to 0.
- (b)⇒(c): C̄ is Cremona-invariant. Along the algorithm d = v·L ≥ 0 and each entry v_i = v·E_i ≥ 0, and each move lowers the integer d, so it stops at a reduced non-negative integral vector with v² = 0 and c_1 = 2. Suppose m_3 > 0 and put s = m_1 + m_2. Then Σ_{i≥3} m_i² ≤ m_3(3d − 2 − s) and d(d − 3m_3) ≥ (s + m_3)(s − 2m_3), which give m_1m_2 + m_3 ≤ m_3² ≤ m_1m_2, a contradiction. So m_3 = 0. Then d ≥ m_1 + m_2 and d² = m_1² + m_2² force m_2 = 0 and d = m_1, and c_1 = 2 gives d = 1: the endpoint is F.
- (c)⇒(b): F is nef (Karshon–Kessler Lemma 2.15) with F² = 0, so F ∈ C̄, and C̄ is Cremona-invariant.
- (b)⇒(a): for each n, v_n = (W_0(1 + 1/n); W_1, …) lies in the open cone, so by Karshon–Kessler §6 (1) and blowing down the balls pack. ECH monotonicity and n → ∞ give c_k(⊔ balls) ≤ c_k(B(b)) in the limit form needed; then [CG1] Thm A.5, Cor. A.3/Thm A.1 and Thm 1.2 give (6.3).
- Negative entries: if no negative entry ever appears, the algorithm stops at a reduced non-negative vector with v² = 0 and c_1 = 2, which lies in C̄ (see step 4 of Theorem F(iii) below), so (6.3) holds. If d would become negative, c_1-invariance forces a negative entry first. If a negative entry appears, then v·E_i < 0 for the transformed vector, so W ∉ C̄. ∎

**Lemma H (the tail).** Let a0 = [k_0; k_1, …, k_m] with m ≥ 1, and r_{j+1} = r_{j−1} − k_jr_j. Write z = a0 ± s with s > 0 small.
1. r_{m+1}(z) = ±(qz − p) up to sign, so |r_{m+1}| = qs.
2. w(z) = head(z) ⧺ WE(R, qs), where head(z) has the length of w(a0) and is exactly affine in s on each side, and R = 1/q + O(s).
3. |head(z)|² = z − s + O(s²), hence ⟨head(z), w(a0)⟩ = a0 on the right and z on the left.

So, after a Cremona transformation Φ with Φ(W) = F = L − E_{i1} (extended by the identity on the tail coordinates), the head of V(z, λ) = (λb; λb_i, w(z)) with λ = 1/2q + μ becomes

U = F/2q + μ·PA + s·PB±, with PA = Φ(A) and PB± integral, and U·F = V·W = 4pqμ (right side), 4pqμ + 2qs (left side).

**Lemma O.** If E² = −1, c_1(E) = 1 and E·F = 0, then E = E_i or F − E_i with i ≠ i1. (A lattice computation.) So the exceptional classes that are tight at (a0, 1/2q) are the 2(N − 1) classes Φ⁻¹(E_i), Φ⁻¹(F − E_i) and the tail class.

**Theorem F.** For 0 < s small, each of the following rows gives an exceptional class E with E·V = c_μ·μ + c_s·s exactly (φ_s = 0 on the right, 2q on the left):

| Row | (c_μ, c_s) |
|---|---|
| E_i, i ≠ i1 (head) | (PA_i, PB_i) |
| F − E_i, i ≠ i1 (head) | (4pq − PA_i, φ_s − PB_i) |
| F − E_tail | (4pq, φ_s − q) |

Let κ± := max(−c_s/c_μ) over the rows with c_μ > 0 on the given side. Then:
- (i) c_X(a0 ± s) ≥ 1/2q + κ±·s.
- (ii) κ+ ∈ [1/4p, 1/2p] and κ− ∈ [−1/4p, 0].
- (iii) If κ+ > 1/4p, then c_X(a0 + s) = 1/2q + κ+·s for all small s > 0. If κ− > −1/4p, then c_X(a0 − s) = 1/2q + κ−·s for all small s > 0.
- (iv) If both inequalities in (iii) hold, X has no infinite staircase.

So for each class, (6.3) and (iv) are decided by an exact finite computation without capacities: reduce W, then evaluate the 2N − 1 integer linear forms of the table. The method decides nothing when κ+ = 1/4p or κ− = −1/4p (the volume tangent); this is the δ = 0 case of Theorem Q.

*Proof.*
- (i) Each row is the image under Φ⁻¹ of an exceptional class, hence exceptional (Karshon–Kessler Lemma 2.16). c_μ = E·A ≥ 0 because A ∈ C̄ (Traynor's trick and Lemma F's argument). A row with c_μ = 0 has c_s ≥ 0, since otherwise no λ would work. So each row with c_μ > 0 gives λ ≥ 1/2q + (−c_s/c_μ)s.
- (ii) The tail row gives ±1/4p; the bounds 1/2p and 0 come from scaling (c_X(z)/z non-increasing) and monotonicity, with c_X(a0) = 1/2q.
- (iii), right side; first for rational z (then by continuity of c_X). Take μ = κs with κ = κ+, and write U = (β + φ; β, x_i) with φ = 4pqκs and β = 1/2q + O(s).
  1. Every row inequality holds, so x_i ∈ [0, φ] for the head entries. The first tail entry is qs ∈ [φ/2, φ]: qs ≤ φ is the tail row, and qs ≥ φ/2 is κ+ ≤ 1/2p, part (ii).
  2. Enlarge the tail to n copies of qs (n = n_t + 1 or n_t + 2, chosen for parity). This only makes packing harder: the tail balls WE(qs, r′) pack into E(r′, qs) ⊂ B(qs) ([CG1] Thm A.5 and Traynor), so a packing for the enlarged vector, whose extra copy of qs stands for that B(qs), gives one for the true vector. The comparison is used only through packings; C̄-membership of the true vector is never needed.
  3. The reflection in L − E_{i1} − E_a − E_b acts by (a, b) ↦ (φ − b, φ − a), β ↦ β + φ − a − b, and fixes φ. Pair up the entries larger than φ/2 and flip each pair. If their number is odd (this can happen only when κ+ = 1/2p, where every tail entry equals φ/2), pair the last one, a, with a tail entry φ/2: (a, φ/2) ↦ (φ/2, φ − a). Afterwards every entry is ≤ φ/2 and β_f ≥ (4pκ − 1)/2q − K·s > φ/2, with an explicit K depending only on the head data (review/opus-critical.md §1.2), not on the tail length n_t ≈ 1/(q²s). So there is an explicit s_0 > 0 that works for all z, which is what makes "rational z, then continuity" valid.
  4. The final vector is reduced and non-negative, with square ≥ s(4pκ − 1) + s²(4pqκ² − 2q²) > 0 for s < s_0. A reduced non-negative vector v with v² ≥ 0 lies in C̄: write v = Σ_k (m_k − m_{k+1})G_k + (d − m_1 − m_2 − m_3)L with G_1 = L − E_1, G_2 = 2L − E_1 − E_2 and G_k = 3L − E_1 − … − E_k for k ≥ 3. For k ≥ 3, G_k·E ≥ 3d_E − Σa_i = 1 for every exceptional E (in Karshon–Kessler's sense, E ∈ E_K) other than the E_i, using a_i ≥ 0; G_1, G_2 and L are nef (L − E_i is nef; Karshon–Kessler Lemma 3.10).
  5. The enlarged vector has only positive entries, so adding εdL puts it in the open cone directly. By Lemma F's (b)⇒(a) argument applied to E(1, z), c_X(a0 + s) ≤ 1/2q + κs; with (i) this is equality.
  Left side: the same, with φ = 2qs(1 + 2pκ), β_f ≥ (1 + 4pκ)/2q − O(s) and U² = s(1 + 4pκ) + O(s²).
- (iv) c_X is affine on a left and on a right neighbourhood of a0. Conclude as in Theorem P(iii): by packing stability (CGHMP Prop 2.1(4)) an infinite staircase has a limit point of singular points, and by the proof of CGHMP Thm 1.13 that limit point is a0. ∎

The rows realise the geometry of Theorem H through a Cremona frame: the F-frame target is a ruled surface with base of area ≈ 1/2q and fibres of area O(s), and the tail of w(z) is a thin ribbon E(qs, ≈ 2·base), a 2-section, which the flips fold.

**Proposition FAM.** For all coprime p > 3q with q ≥ 2, the class (p+2q; p, q⁴) has no infinite staircase. It is realised by Ω = (0,0), (0,2q), (p−3q, 2q), (p+q, q), (p+q, 0). Write M = ⌊p/q⌋ and r = p − qM. Then:
- c_X ≡ 1/2q on [1, a0];
- c_X(z) ≥ (M + z)/(2(qM + p)) on [M, M + 1], and c_X is affine on a right neighbourhood of a0.

*Proof.*
1. W ~ F. In W = (p+2q; p, q⁴, (2q)^M, 2·WE(q, r)), d minus the p-entry is 2q. Flip pairs of 2q-entries, (2q, 2q) ↦ (0, 0), and if M is odd also (2q, q) ↦ (q, 0). This gives W0(q, r) = (r + 2q; r, q⁴, 2·WE(q, r)) for either parity. The reflection on three q-entries gives (q + 2r; q, r⁴, 2·WE(q, r)) = W(q, r). Following the Euclidean algorithm, W ~ … ~ (2; 0, 1⁴) ~ F.
2. E_R := (M+2; M, 1⁴ | 2^M, 1) is exceptional: the reflection in L − E_{(M-entry)} − two 2-entries sends (M+2; M, 1⁴, 2^M, 1) to (M; M−2, 1⁴, 2^{M−2}, 1), and the base cases (2; 1⁵) and (3; 2, 1⁶) ~ (2; 1⁵) are exceptional. E_R·W = 2p − 2qM − 2r = 0, and for z ∈ [M, M+1], E_R·V = 2(qM + p)λ − (M + z). So κ+ ≥ 1/(2(qM + p)) > 1/4p, because qM < p.
3. E_L := L − E_{b_1} − E_{w_1} has E_L·W = 0 and E_L·V = 2qλ − 1, so c_X ≥ 1/2q on [1, a0], and c_X ≤ c_X(a0) = 1/2q there. So κ− = 0.
4. Theorem F (iii)–(iv). ∎

For q = 2 this proves the conjecture of §3e for the family (p+4; p, 2⁴), p odd ≥ 7; 7 of the 10 Theorem Q classes with per ≤ 32 are members. That c_X = (M + z)/(2(qM + p)) exactly just right of a0 is checked for 901 members (2 ≤ q ≤ 12, p ≤ 160) and, by the referee, 129 more (13 ≤ q ≤ 61); it is not proved in general (it is not needed).

**Theorem 7 (computer-assisted).** No primitive monotone residual class with per ≤ 42 has an infinite staircase.
- per ≤ 32: the capacity census (§3e and its extension, results/residual/census32.jsonl: 520 more classes with per 28–32, 460 failing (6.3), 55 settled by Proposition 5, 5 by Theorem Q, none open). Lemma F agrees with the capacity test on all 817 classes with q ≥ 2: 690 meet a negative entry, 127 end at F. Theorem F gives κ− = 0 and κ+ = the census line slope on all 127, with min(κ+ − 1/4p) = 1/1300.
- per 34–42: capacity-free, by Lemma F and Theorem F. Of 5119 classes with q ≥ 2, 255 reduce to F, and all 255 have κ+ > 1/4p and κ− = 0 (min(κ+ − 1/4p) = 1/2812). The 4864 others fail (6.3).
- q = 1 is Theorem 6.

**Conjecture T.** For every residual class satisfying (6.3), κ+ > 1/4p and κ− > −1/4p (in fact κ− = 0). *(Proved in §3h, Theorem T.)* With Theorems F, 6 and 4 this would complete Conjecture 1.23 for rational convex toric domains (subject, as before, to PROOF.md and PROOF_integer.md).

**What is known about Conjecture T.**
- (A) With Y := PA + 4p·PB+, κ+ > 1/4p iff some head coordinate has Y_i ∉ [0, 4pq]; with Z := PA − 4p·PB−, κ− > −1/4p iff some Z_i ∉ [−4pq, 0]. Also Z = Y − 4pq·Φ(E_last), where E_last is the last weight class of a0 and Φ(E_last) is an exceptional 2-section.
- (B) Σ_{i≠i1} Y_i(4pq − Y_i) = 4pq(4pq + 2p − 2q + 1) and Σ_{i≠i1} (−Z_i)(4pq + Z_i) = 4pq(4pq − 2p + 2q + 1) (from the invariants Y², c_1(Y)).
- (C) Second-order flips: in the bad case κ+ = 1/4p, c_X(a0 + s) ≤ 1/2q + s/4p + νs² for an explicit ν, and likewise on the left.
- (D) **Proposition T-L.** Let U^±(t) = #{(m, n) ∈ Z²_{≥0} : 2qm + 2pn = t, and pn > qm (+) or pn < qm (−)} and H_T^±(t) = ehr0(t) − U^±(t), the right and left limits of the counting function of the volume-tangent line. If cap_X(t) > H_T^+(t) for some t, then κ+ > 1/4p; if cap_X(t) > H_T^−(t) for some t, then κ− > −1/4p. (The limit argument of Lemma Q1, then (C).) So Proposition 5(b) (any n) gives T on the right, Proposition 5(a) (any m) gives T on the left, and lattice width 2q gives T on the left: c_1(X) ≤ 2q (a two-point lattice segment in the lattice-path formula has Ω-length equal to the width of Ω in its direction), so cap_X(2q) ≥ 2 > 1 = H_T^−(2q).

So Conjecture T is now a statement about lattice polygons alone: for each residual Ω satisfying (6.3), find lattice polygons Λ± with #(Λ± ∩ Z²) > H_T^±(ℓ_Ω(Λ±)). Such witnesses were found on both sides for all 127 classes with per ≤ 32 (CHECKED; they are not of a single shape).

**Scripts** (scripts/experiments/residual/fibre/; logs in results/residual/fibre/ and results/residual/census32.*):
- frame.py: library (tracked Cremona reduction, Lemma H, the rows, κ±).
- fibre.py: Lemma F against the capacity census (817 classes). run_frame.py: κ± against the census lines (run_frame.log).
- flipcheck.py: the Theorem F(iii) certificate, exactly, at s = 1/7003, 1/70003, 1/700003 on both sides, plus the repo's Cremona packing test at and just below the predicted λ.
- family.py, family_W0.py, family_rec.py: Proposition FAM (W ~ F, E_R, κ±) over ranges of (p, q); famq.py: (L) for the family's lines.
- tdata.py: (A), (B) and Z = Y − 4pq·Φ(E_last). tlattice.py: lattice witnesses for Proposition T-L (tlattice.log).
- tcheck.py: the capacity-free check of Theorem 7 for per 34–42 (results t34.jsonl, t36_42.jsonl, t36_42.log). Its inputs classes34–42.json (18 MB) are not in the repo; regenerate them with classes_ext.py (per 42 peaks at about 3 GB).
- census_ext.py, classes_ext.py: the per 28–32 census (classes32.json is in scripts/experiments/residual/).
- ref/: the referee's independent code (shares no code with the above): refcore.py, kappa.py, run_kappa.py (κ± on the 127 classes), run_ech.py (κ± against the ECH lower bound max_k N_k(z)/c_k(X) from exact capacities, and the packing test, at s = 1/1009, 1/10007, 1/100003: 180/180 and 120/120), run_fam.py, run_fam_ech.py (Proposition FAM for 129 members with 13 ≤ q ≤ 61), run_BD.py ((A), (B)), run_ext.py, run_lemF_ext.py (per 34–42; random classes against exact capacities), run_G.py. Outputs in results/residual/fibre/ref/.

## 3h. Theorem T: Conjecture T holds, so no residual class with q ≥ 2 has a staircase

*Added 2026-12-15. The proof was written by Gemini (gemini-4-neon-xhigh); its note is PROOF_T.md. The main session checked the critical path below by hand. Refereed by a separate Claude (Opus) instance with independent code: overall MINOR, critical path correct, fixes applied here (review/opus-T.md). Not checked by a person.*

Notation as in §3g. a0 = p/q = [k_0; k_1, …, k_m] with m ≥ 1 and k_m ≥ 2. The weight expansion w(a0) has blocks 0, …, m of lengths k_0, …, k_m. Block r consists of k_r copies of t_r/q, where t_{−1} = p, t_0 = q, t_{r+1} = t_{r−1} − k_rt_r (so t_m = 1, t_{m+1} = 0). Let P_r/Q_r be the convergents (Q_{−1} = 0, Q_0 = 1). The classes are A = bL − Σ b_iE_i and W = A − Σ_j 2q·w_{0,j}·E_{n+j}, and Φ is a Cremona transformation with Φ(W) = F = L − E_{i1}. Indices i range over I = {1, …, N} ∖ {i1}, and v_i = v·E_i.

**Lemma T1 (head derivatives).** Write head(a0 ± s) = w(a0) + s·B_± (Lemma H). For j in block r,

B_{+,j} = (−1)^{r−1}Q_{r−1} − [m odd, j last]·q,  B_{−,j} = −(−1)^{r−1}Q_{r−1} − [m even, j last]·q.

*Proof.* The Euclidean remainders of z are r_r(z) = (−1)^{r−1}(Q_{r−1}z − P_{r−1}), with r_r(a0) = t_r/q. For small s the first m quotients do not change, and r_{m+1}(a0 + σs) = (−1)^mσqs. If (−1)^mσ = 1, block m keeps k_m entries and the tail starts with qs. Otherwise the last entry of block m becomes r_m(z) − qs. Differentiate in s. ∎

Put B^±_cls = −Σ_j B_{±,j}E_{n+j}, PA = Φ(A), PB_± = Φ(B^±_cls) and G^(j) = Φ(E_{n+j}). Then PA = F + Σ_j 2q·w_{0,j}·G^(j) and PB_± = −Σ_j B_{±,j}G^(j). These are exactly the PA and PB_± of Theorem F (U = F/2q + μ·PA + s·PB_±). Write G = G^(last). From Lemma T1 one checks the following by telescoping sums: PB_+·F = 0, PB_−·F = 2q, PA·F = 4pq, and 4p·B_{+,j} − 4q·w_{0,j} = 4q(−1)^{r−1}P_{r−1} ≡ 0 mod 4q.

**Lemma T2.**
- (a) For all j and i ∈ I, 0 ≤ G^(j)·E_i ≤ G^(j)·F = 2q·w_{0,j}. Hence 0 ≤ PA_i ≤ 4pq. Moreover PA_i = 0 iff every G^(j)·E_i = 0, and PA_i = 4pq iff every G^(j)·E_i = G^(j)·F.
- (b) G_i ∈ {0, 1, 2} for i ∈ I, and exactly five of them equal 1.
- (c) PA_i is even. Let Y = PA + 4p·PB_+ and Z̃ = 4p·PB_− − PA. Then Y_i ≡ PA_i mod 4p and Y_i ≡ −PA_i mod 4q. If Y_i ≡ 0 mod 4pq or Z̃_i ≡ 0 mod 4pq, then PA_i ∈ {0, 4pq}.

*Proof.*
- (a) G^(j) is exceptional, since Cremona moves preserve exceptional classes (Karshon–Kessler, Lemma 2.16). G^(j) ≠ E_i because G^(j)·F ≥ 2 > 0 = E_i·F. Distinct exceptional classes meet non-negatively (both are represented by embedded J-spheres for generic tame J; positivity of intersections). This gives G^(j)·E_i ≥ 0. For the upper bound, take k ∈ I ∖ {i} and the reflection R in L − E_{i1} − E_i − E_k. It sends F − E_i to E_k, and R(G^(j)) ≠ E_k, so G^(j)·(F − E_i) = R(G^(j))·E_k ≥ 0. The rest follows from PA_i = Σ_j 2q·w_{0,j}·(G^(j)·E_i) and Σ_j (2q·w_{0,j})² = 4pq.
- (b) Let d = G·L. Then G·F = 2 gives G_{i1} = d − 2. G² = −1 and c_1(G) = 1 then give Σ_{i∈I} G_i(2 − G_i) = 5.
- (c) PA − F = Φ(A − W) has even coordinates. Also Y − 2F = −PA + 4q·Φ(C) for an integral class C, by the congruence above. Write PA_i = 2a and Y_i = 2y. Then y ≡ a mod 2p and y ≡ −a mod 2q. If y ≡ 0 mod 2pq, then 2pq divides a, because gcd(p, q) = 1; and 0 ≤ a ≤ 2pq. For Z̃: G = Φ(E_last) and B^+_cls + B^−_cls = q·E_last, so Z̃ = −Y + 4pq·G, and Z̃_i ≡ −Y_i mod 4pq. ∎

**The test classes.** The right-hand class is D = Φ(E_a − E_b) if m is odd, where a and b are the last two indices of block m. If m is even, it is D = Φ(E_c − Σ_{block m} E_j), where c is the last index of block m − 1. The left-hand class D_L is defined in the same way with the parities swapped (for m = 1, block m − 1 = 0). In every case:
- D·F = 0 and PA·D = 0;
- G·D = 1;
- PB_+·D = q, respectively PB_−·D_L = q;
- D² = −2 and c_1(D) = 0, or D² = −(k_m + 1) and c_1(D) = 1 − k_m.

All of these follow from Lemma T1 and Q_{m−2} + k_mQ_{m−1} = q, t_{m−1} = k_m. Since D_0 = D_{i1}, the last three facts give

Σ_{G_i=0} D_i(D_i − 1) + Σ_{G_i=1} D_i² + Σ_{G_i=2} D_i(D_i + 1) = 1.

The first and third sums consist of even non-negative terms. So D_i ∈ {0, 1} where G_i = 0, D_i ∈ {0, −1} where G_i = 2, and exactly one index with G_i = 1 has D_i = ±1. With G·D = 1 this gives D_0 + #{i : D_i = −1} = 1, and then Y·D = 4pq and Y·F = 4pq give

Σ_{D_i=1} Y_i + Σ_{D_i=−1} (4pq − Y_i) = 0.   (★)

The same holds for D_L with Z̃ in place of Y (Z̃·F = 4pq and Z̃·D_L = 4pq).

**Theorem T.** For every residual class with q ≥ 2 satisfying (6.3),

κ_+ ≥ 1/4p + 1/(4p(2pq − 1)) and κ_− ≥ −1/4p + 1/(4p(2pq − 1)).

In fact κ_− = 0 (PROOF_T.md, Theorem T(2); this part also uses Theorem F(ii), i.e. that c_X is non-decreasing).

*Proof.* If D_i ≠ 0, then 0 < PA_i < 4pq: D is an integral combination of the G^(j) with D·F = 0, so apply Lemma T2(a). By Lemma T2(c), every summand of (★) is then a non-zero even integer, and the sum is non-empty. So some summand is ≤ −2.
- If D_i = 1 and Y_i ≤ −2, the row E_i has c_μ = PA_i > 0 and gives κ_+ ≥ −PB_{+,i}/PA_i ≥ 1/4p + 1/(2p·PA_i).
- If D_i = −1 and Y_i ≥ 4pq + 2, the row F − E_i has c_μ = 4pq − PA_i > 0 and gives κ_+ ≥ PB_{+,i}/(4pq − PA_i) ≥ 1/4p + 1/(2p(4pq − PA_i)).

Since PA_i is even with 0 < PA_i < 4pq, both bounds are at least 1/4p + 1/(4p(2pq − 1)). The left side is the same with D_L and Z̃, using the rows (PA_i, PB_{−,i}) and (4pq − PA_i, 2q − PB_{−,i}). ∎

**Theorem 8.** No residual rational convex toric domain with q ≥ 2 has an infinite staircase. By Theorem T and Theorem F(iii)–(iv), each such domain either fails (6.3) or has c_X affine on both sides of a0. Together with Theorems 4 and 6: **if a rational convex toric domain has an infinite staircase, its moment polygon is a scaling of a reflexive polygon.** This is CGHMP Conjecture 1.23 for rational convex toric domains, assuming PROOF.md and PROOF_integer.md.

**Checks.**
- verify_T.py (Gemini) checks every identity above, and Theorem T(1)–(2), on 1778 pairs (p, q), on the 127 classes with (6.3) and per ≤ 32 and the 195 with per 36–42, and on 2056 abstract classes with W ~ F.
- The referee's refcheck.py (its own Cremona reduction, weight expansions and rows) builds D and D_L in each class and checks every identity and bound: 727 classes with (6.3) at per 36–54 (min(κ_+ − 1/4p) = 1/4900, κ_− = 0 throughout, κ_± equal to frame.constraints), 6564 members of the family (p+2q; p, q⁴) with p ≤ 260, and abstract classes with three weights. lemma4_coeffs.py checks Lemma 4 of PROOF_T.md for all 48278 coprime pairs with p ≤ 400.
- The census agrees: tcheck.py on all 39922 classes with q ≥ 2 and per 44–54 (classes_stream.py) finds 638 with (6.3). All have κ_+ > 1/4p and κ_− = 0, with min(κ_+ − 1/4p) = 1/4900, attained by (29;25,2,2,2,2). That class is in the family (p+2q; p, q⁴), where κ_+ = 1/(2(qM + p)) = 1/98.

## 3i. End-to-end audit, and what Theorem 8 rests on

*Added 2026-12-15. A separate Claude (Opus) instance audited the whole chain against CGHMP, [CG1], Karshon–Kessler and McDuff–Schlenk (review/opus-chain-audit.md). Its verdict: the chain proves Conjecture 1.23 exactly as CGHMP state it, for every rational convex toric domain in their sense, monotone or not, conditional on PROOF.md and PROOF_integer.md. It found no MAJOR gap at any join, and it notes that the proof is computer-assisted. Its clarifications follow.*

**1. The weight expansion.** Throughout, A = (b; b_1, …, b_n) means [CG1]'s expansion (§2.2): the standard triangle {x + y ≤ b} at the origin, with b = max(x + y) over Ω, and the concave expansions of its two corner regions. [CG1] Theorems A.1 and 2.1, which are CGHMP (2.7) and (2.18), are proved for this expansion. CGHMP's own definition uses the smallest AGL(2,Z) triangle, and the two can differ: for conv{(0,0),(1,0),(2,1),(0,1)} they give (2;1) and (3;2,1,1). The code has always used [CG1]'s expansion (`conj123/ech.py`, `convex_weights`). per = 3b − Σb_i and vol = b² − Σb_i² are intrinsic either way. Lemma E, Proposition G1, Theorem G, Lemma F, Theorem F and Theorem T use only integrality, b_i ≥ 0, A² = vol, c_1(A) = per and A ∈ C̄, so they hold as stated for [CG1]'s expansion. In Theorem 6, the exact route for the 18 polygons uses standard-position weights.

**2. Primitive scale.** At [CG1]'s expansion of a lattice polygon placed at the origin, every edge has a primitive integral direction and an integral lattice length, and lengths are sums and differences of b and the b_i. So a lattice polygon has integral weights. Conversely, a polygon whose weights have gcd g is g times a lattice polygon. So gcd = 1 iff Ω is primitive, which is what Lemma E (step 6) and Lemma G3 use.

**3. (6.3).** (6.3) is stated for T ∈ N. It is equivalent to c_k(E(u, v)) ≤ c_k(X) for all k, because every c_k(X) is an integer (lattice-path formula): take T = c_k(X).

**4. Lemma Z (the form of CGHMP Theorem 1.13 that is used).** If z∞ ≥ 1 is a limit of singular points of c_X, then z∞ = a0 and c_X(z∞) = √(a0/vol). This is CGHMP §4, Step 0 (a limit of singular points lies on the volume curve) and Step 4 (any such limit equals a0). CGHMP omit the right-hand limit as "completely analogous", and their argument does not use irrationality of a0. Theorem P(iii), Theorem Q and Theorem F(iv) use exactly this: an infinite staircase gives, by packing stability (CGHMP Prop. 2.1(4)), a limit point of singular points, which must be a0. If c_X is affine on both sides of a0, there is none.

**5. The left side in Theorem 8.** Theorem F(iii) treats the left side "the same" as the right. Theorem 8 does not need that construction. Theorem T(2) gives κ_− = 0, so Theorem F(i) gives c_X(a0 − s) ≥ 1/2q, and monotonicity gives c_X(a0 − s) ≤ c_X(a0) = 1/2q. So c_X is constant just left of a0. (T(2) uses Theorem F(ii), which uses only F(i) and monotonicity, so this is not circular.) The right side uses Theorem F(iii) with Theorem T(1).

**6. What Theorem 8 rests on.**
- Our proofs, refereed only by AI instances:
  - PROOF.md (Conjecture 6.16 for non-integer r);
  - PROOF_integer.md (Theorem 3), refereed by one Claude and one Gemini instance;
  - this file, §1–§3h, with PROOF_T.md.
- Computer verification:
  - Theorem C's two exact enumerations (§3f), which give "exactly 18 polygons";
  - the certificates for those 18. The weight route is exact arithmetic; the weight-free route uses a floating-point Fincke–Pohst bound with a safety margin.
- Published results:
  - CGHMP (Theorem 1.13 as Lemma Z, Propositions 2.1(4) and 2.8, formula (2.7)), and Buse–Hind–Opshtein inside Proposition 2.1(4);
  - [CG1] (Theorems 1.2, 2.1, A.1, A.5, Corollary A.3);
  - Karshon–Kessler (with Li–Li and Li–Liu), McDuff–Schlenk, and McDuff's ball-packing sharpness;
  - Haase–Schicho (Amer. Math. Monthly 116 (2009), arXiv:math/0406224, Lemma 11: B(P) ≤ B(P⁽¹⁾) + 9 when P⁽¹⁾ is 2-dimensional), which makes Theorem C finite. The second referee read it in the paper and checked its use (review/opus-critical.md).

**The critical path of Theorem 8, in one place.**
1. §1: Lemma E and the reduction.
2. Theorem 4, with PROOF.md and PROOF_integer.md: a staircase forces a reflexive polygon (up to scaling) or a residual class.
3. Theorem 6 (§3f), for integer a0. It needs Theorems C and H, Proposition CB and the 18 certificates.
4. For a0 = p/q with q ≥ 2:
   - if (6.3) fails, CGHMP Theorem 1.13 and Proposition 2.8 rule out a staircase;
   - otherwise use Lemma F, Theorem F(i)–(iii) on the right, Theorem T(1) and T(2), item 5 above on the left, and Lemma Z.

## 3j. The converse: exactly CGHMP's twelve polygons

*Added 2026-12-15. Refereed by Gemini (gemini-4-neon-xhigh): MINOR REVISION, no mathematical gap; fixes applied (review/gemini-3j.md).* After Conjecture 1.23, CGHMP note that the conjecture would identify the domains with a staircase as those of their Theorem 1.19, once the four remaining reflexive polygons (their Figure 5.22) are ruled out. Their Remark 5.21 rules out one of the four by Theorem 1.13 and only sketches the rest ("we omit the modified argument for brevity"). This section gives a complete version. Script: `scripts/experiments/conj123/twelve/twelve.py` (about 3 s, verify.py §16).

**Lemma AG (placement does not matter).** Let X_Ω and X_Ω′ be convex toric domains with Ω′ = AΩ + c for some A ∈ GL(2, Z) and c ∈ R². Then c_k(X_Ω) = c_k(X_Ω′) for every k, so c_{X_Ω} = c_{X_Ω′}.

*Proof.*
1. By CGHMP Theorem 2.15 ([CG1] Cor. A.12 in the arXiv version; CGHMP cite it as Cor. A.5), for every real t ≥ 0, cap_X(t) is the largest number of lattice points of a convex lattice polygon P with 0 ∈ P ⊂ R²≥0 and ℓ_Ω(P) ≤ t. Here P may be degenerate: a point or a segment, the latter with two opposite edges. Here ℓ_Ω(P) = Σ_e h_Ω(n_e), the sum over the edges e of P, where n_e is the outward normal of e with the same lattice length and h_Ω is the support function of Ω.
2. The condition 0 ∈ P ⊂ R²≥0 can be dropped. ℓ_Ω(P) depends only on the edge vectors of P, so it does not change when P is translated by a lattice vector. So translate P into the quadrant, touching both axes. Then conv(P ∪ {0}) has at least as many lattice points as P. It replaces the chain of ∂P facing the origin, which runs from the y-axis down to the x-axis, by axis segments, possibly extending existing axis edges. The edges of that chain go right and down, so their outward normals lie in the closed third quadrant, and so do those of the axis edges. There h_Ω = 0, because 0 ∈ Ω ⊂ R²≥0. So ℓ_Ω is unchanged.
3. So cap_X(t) is a maximum over all convex lattice polygons. For A ∈ GL(2, Z), AP has as many lattice points as P, and the outward normals of AP are A^(−T)n_e, with the same lattice lengths. This holds for det A = −1 too, since ⟨A^(−T)n, Ap⟩ = ⟨n, p⟩ for every p, so A^(−T) maps the outward normal of P at an edge to the outward normal of AP there. Since h_{AΩ+c}(A^(−T)n) = h_Ω(n) + ⟨A^(−T)n, c⟩, and the second terms sum to 0 over the edges (Σ_e n_e = 0), ℓ_{AΩ+c}(AP) = ℓ_Ω(P). ∎

**Lemma R16 (which reflexive polygons occur).**
- Up to AGL(2, Z) there are 16 reflexive polygons. This is classical; twelve.py re-enumerates them and finds B = 3, 4, 4, 4, 5, 5, 6, 6, 6, 6, 7, 7, 8, 8, 8, 9.
- A moment polygon of a convex toric domain has a smooth vertex. CGHMP require Ω to contain the origin in its interior relative to R²≥0 ([CG1] Def. 1.1: Ω is bounded by the axes and a curve from (a, 0) to (0, b) with a, b > 0). So near 0, Ω is the quadrant, and 0 is a vertex whose edge directions (1, 0) and (0, 1) form a basis. Scaling does not change vertex cones.
- Exactly 13 of the 16 have a smooth vertex: the twelve with B ≥ 5 (CGHMP Figure 1.10), and one with B = 4,

  Ω₄ = conv{(0,0), (1,0), (2,2), (0,1)},

  which is unique up to AGL(2, Z). It has a single smooth vertex and is symmetric under (x, y) ↦ (y, x), so it is the only moment polygon in its AGL(2, Z) class at a given scale.
- The B = 3 triangle and the other two B = 4 polygons have vertex determinants (3, 3, 3), (2, 2, 4) and (2, 2, 2, 2). So no convex toric domain has them as moment polygon, at any scale. (The B = 3 triangle is CGHMP's (3;1,1,1,1,1,1). It is also excluded by Theorem 1.13, since r = 1 < 2.)

**Proposition 9 (Ω₄ has no staircase).** Let X = X_{Ω₄}. Then c_X(z) = (z + 1)/4 on [1, 2], and X has no infinite staircase.

*Proof.*
1. **Invariants.** per = vol = 4, so r = 2, and the only root of (1.14) is a0 = 1. Ω₄ is non-monotone. Its [CG1] expansion is (4; 2,2,1,1,1,1); CGHMP's is (3;1,1,1,1,1).
2. **Theorem P at p = 1.** The proofs of Lemmas A–D and of Theorem P (i)–(ii) do not use p ≥ 2. For Lemma D at p = 1: for z ∈ (1, 2], the values 0, 1, 2 and z lie below z + 1, and the next value is z + 1, so N₄(z) = z + 1. twelve.py brute-forces Lemma A and its sharp form at p = 1.
3. **The hypotheses hold.**
   - (L) cap_X ≤ H₁ for all t. This is checked by the argument of Corollary G′, which is stated for p ≥ 2 but uses only Theorem G and Lemma B, both valid at p = 1. The Theorem G onset is t1 = 10, the period is 4, and (L) is checked on [0, 64). In fact cap_X = H₁ there.
   - (R) c₄(X) = 4.
   - Two cross-checks: the weight-free lattice-polygon DP (`residual/lp_general.py`) gives the same cap_X for t ≤ 40, and CGHMP's footnote 9 formula cap_X(T) = T²/8 + T/2 + Γ_(T mod 4) (Γ = 1, 3/8, 1/2, 3/8) holds for T < 65.
4. **Conclusion.** Theorem P gives c_X(z) = (z + 1)/4 on [1, 2]; at z = 1 this uses monotonicity and the volume bound. c_X is defined on [1, ∞), so a limit of singular points at a0 = 1 would have to come from the right. But c_X has no singular point in (1, 2), so a0 = 1 is not such a limit. An infinite staircase would have such a limit point (packing stability, CGHMP Prop. 2.1(4)), and by Lemma Z (§3i) it would equal a0. ∎

This is the statement CGHMP's Remark 5.21 sketches: c_X(a) = (a + 1)/4 for a ≥ 1 close to 1.

**The twelve, in every placement.**
- CGHMP's Theorem 1.19 is stated by negative weight expansion: (3), (3;1), (3;1,1), (3;1,1,1), (3;1,1,1,1) and (4;2,2).
- For eleven of the twelve polygons P, some smooth-vertex placement of P has the matching vector v_P as its [CG1] expansion. So Theorem 1.19 applies to that placement as stated, and Lemma AG carries it to every placement. twelve.py checks this, and that all placements of P have the same cap up to t = 60, as Lemma AG predicts.
- The exception is the hexagon. Every placement of it is non-monotone, with [CG1] expansion (4;2,2,1,1) (audit issue 1).
  - The B = 6 triangle conv{(0,0), (2,0), (0,3)} (or its swap) has [CG1] expansion (3;1,1,1), so Theorem 1.19 applies to it as stated.
  - The hexagon has the same ECH capacities as this triangle: both equal the (2.7) values of (3;1,1,1), for every t. For the hexagon this is the one place Theorem G is needed. (4;2,2,1,1) and (3;1,1,1) are both primitive with per = vol = 6, so both counting functions are S plus a 6-periodic function from their Theorem G onsets on. They agree on [0, 19), which covers the larger onset plus a period. The true cap of the hexagon comes from its [CG1] expansion, by [CG1] Thm A.1.
  - Since c_X is a function of the ECH capacities of X (CGHMP Prop. 2.8, [CG1] Thm 1.2), the hexagon has the triangle's ellipsoid embedding function, staircase included.
  - All four B = 6 polygons share this function.

**Corollary 10 (classification).** Assume PROOF.md and PROOF_integer.md. A rational convex toric domain (CGHMP Def. 1.9) has an infinite staircase if and only if its moment polygon is, up to positive scaling and AGL(2, Z), one of the twelve reflexive polygons of CGHMP Figure 1.10, the ones with B ≥ 5.

*Proof.*
- (⇒) By Theorem 8, Ω is a scaling of a reflexive polygon. By Lemma R16 that polygon is one of the twelve or Ω₄. Proposition 9 excludes Ω₄, in its only placement (Lemma R16) and at every scale.
- (⇐) Use CGHMP Theorem 1.19, with the paragraph above for the other placements and the hexagon. Scaling preserves staircases, since c_{λX} = λ⁻¹c_X for λ > 0. ∎

So Conjecture 1.23, together with this section, gives what CGHMP say it would ("the only rational convex toric domains whose ellipsoid embedding function has an infinite staircase are indeed the ones from Theorem 1.19 or any scaling of those"). The (⇐) direction is CGHMP's own theorem; we add only the placement and hexagon remarks.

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
