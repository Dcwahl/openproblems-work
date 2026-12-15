# The integer case of CGHMP Conjecture 6.14

*Claude (main session), 2026-12-13.*
- Refereed by a separate Claude (Opus) instance: correct, with minor gaps. The fixes are applied here; the report is in [`review/opus-integer.md`](review/opus-integer.md).
- Refereed again on 2026-12-15 by Gemini (gemini-4-neon-xhigh), independently: MINOR REVISION, "Theorem 3 is true and its proof architecture is sound". It found two wrong justifications (the claims are true) and some imprecisions; the fixes are applied here. The report is in [`review/gemini-integer.md`](review/gemini-integer.md).
- Not refereed by humans.

## Setting

CGHMP §6 (arXiv:2004.13062) reduces Conjecture 1.23 to the lattice-point discrepancy of a triangle. The domain is X_Ω, scaled so that its negative weight expansion (b; b₁, …, b_n) is integral with gcd 1. Its invariants are:
- per = 3b − Σbᵢ ∈ N, the lattice perimeter, including the two edges on the axes;
- vol = b² − Σbᵢ² = 2·area;
- r = per²/vol − 2.

Put u = √(vol/a₀) and v = √(a₀ vol), where a₀ > 1 solves a² − r a + 1 = 0. Then u + v = per and uv = vol. Define, for T ∈ N,

  d(T) = #{(m, n) ∈ Z²_{≥0} : m u + n v ≤ T} − (T² + per·T)/(2 vol).

**What the reduction gives.** Suppose X_Ω has an infinite staircase, and Ω is scaled to primitive integral weights. Then d(T) ≥ −C for all large T ∈ N. This is [PROOF_rational.md](PROOF_rational.md) §1. It combines (6.3), which follows from CGHMP Theorem 1.13 and Proposition 2.8, with Lemma E there. Lemma E is a one-sided form of (6.4), derived from CGHMP's sequence-subtraction formula (2.7), and it holds for every rational convex toric domain. Wormleighton's Theorem 5.11 gives all of (6.4), but only for domains with a non-increasing boundary.

**The two cases (a₀ irrational).**
- **Non-integer r.** Here d(n·per) = 1 − S(n) with S = C_{a₀} + C_{1/a₀}. PROOF.md shows S is unbounded above, so d is unbounded below.
- **Integer r.** Then a₀ is irrational exactly when r ≥ 3.
  - If β := per/vol ∈ N, CGHMP's Pick argument shows that Ω is a scaling of a reflexive polygon.
  - CGHMP footnote 12 leaves open the remaining case, r ∈ Z and β ∉ N. That case is the subject here.

**Theorem 3.** Let per ∈ N and let vol > 0 with r = per²/vol − 2 ∈ Z, r ≥ 3. Suppose β = per/vol ∉ Z. Then there is c > 0 with

  min_{T ≤ X} d(T) ≤ −c log X  and  max_{T ≤ X} d(T) ≥ c log X  for all large X (T ranging over the positive integers).

Here per·β = per²/vol = r + 2 ∈ Z, so β = (r + 2)/per is a positive rational, and β ∉ Z forces per ≥ 2.

**Remarks on Theorem 3.**
- d(T) = O(log T) by Hardy–Littlewood (it also follows from (4) below), so d is optimally ±O(log T) on the integers.
- This is CGHMP Conjecture 6.14 in this case, for the normalisation u + v = per ∈ N that §6 uses. The conjecture as stated also allows u + v ∉ N; that is not treated here.

**Corollary.** Let X_Ω be a rational convex toric domain with an infinite staircase whose accumulation point a₀ is irrational. Then its moment polygon is a scaling of a reflexive polygon. The proof:
- Scale Ω to primitive integral weights; staircases are invariant under scaling.
- Apply the reduction above, [PROOF.md](PROOF.md) (r ∉ Z) and Theorem 3 (r ∈ Z, β ∉ N) at that scale. Theorem 3 needs only per ∈ N.
- What remains is r ∈ Z with β ∈ N. Then βΩ is a lattice polygon (Ω is one at the primitive scale) with area per²/(2vol) and per²/vol boundary lattice points, so by Pick's theorem it has exactly one interior lattice point: it is reflexive.

It depends on PROOF.md, which, like this file, has been refereed only by AI instances, and on PROOF_rational.md §1 (Lemma E), which replaces Wormleighton's theorem for non-monotone domains.

This is Conjecture 1.23 for irrational a₀. Rational a₀, which CGHMP set aside in Assumption 6.5, is treated in [PROOF_rational.md](PROOF_rational.md).

## Notation

- a = a₀ = v/u. So a + 1/a = r, ⌊a⌋ = r − 1, and δ := {a} = 1 − 1/a.
- 𝕂 = Q(√D), with D = r² − 4.
- u = per/(1 + a) and v = a·u; both lie in 𝕂.
- ψ(x) = {x} − 1/2.
- For irrational y, C_y(N) = Σ_{k=1}^{N} ψ(ky) and A_y(M) = (1/M) Σ_{N=1}^{M} C_y(N).

## Step I. Each residue class is a Birkhoff sum of the rotation by δ

Fix j ∈ {0, …, per − 1} and write T = n·per + j. Put γ = j(1 + a)/per = j/u and η = γ/a = j/v.

**Lemma I.1 (counting formula).** With K_n = ⌊n/a + η⌋,

  #{(m, n′) ≥ 0 : m u + n′ v ≤ T} = Σ_{k = −K_n}^{n} (1 + n + ⌊k a + γ⌋).

*Proof.*
1. Count by n′: the count is Σ_{n′=0}^{⌊T/v⌋} (1 + ⌊T/u − n′a⌋).
2. Substitute: T/u = n(1 + a) + γ, and k = n − n′. Then ⌊T/u − n′a⌋ = n + ⌊k a + γ⌋.
3. The range: n′ ≤ T/v = n(1 + 1/a) + η is equivalent to k ≥ −(n/a + η). ∎

**Lemma I.2 (the step function).** Let y = {n a}, x = {y + δ}, w = [y + δ ≥ 1], and

  ε = 1 − w + ⌊η − x⌋ − ⌊η − y⌋ ∈ {0, 1}.

Then d((n+1)·per + j) − d(n·per + j) = F_j(y), where

  F_j(y) = w + ⌊η − y⌋ + ⌊x + γ⌋ + ε·(1 + ⌊a·{η − x}⌋) − jβ.

*Proof.* Take the difference of Lemma I.1 at n + 1 and n.
- The difference of the sums is (n + 1 + K_n) + (2 + n + ⌊(n+1)a + γ⌋) + ε·(2 + n + ⌊γ − K_{n+1}a⌋).
  - The first term: each old term gains 1.
  - The second: the new top term k = n + 1.
  - The third: the new bottom term k = −K_{n+1}, present when ε = K_{n+1} − K_n = 1.
- Use these identities:
  - K_n = nr − ⌊na⌋ + ⌊η − y⌋, because n/a = nr − na;
  - ⌊(n+1)a⌋ − ⌊na⌋ = a + y − x;
  - γ − K_{n+1}a = −(n+1) + a{η − x};
  - 1 − r + ⌊a⌋ = 0.
- The smooth part of d changes by per·((n+1)·per + j)/vol = (r + 2)(n + 1) + jβ, since per²/vol = r + 2.

This leaves exactly F_j. ∎

So d(n·per + j) = d(j) + Σ_{t<n} F_j({t a}): a Birkhoff sum of the rotation R(y) = y + δ, started at 0.

**The class j = 0.** For integer r, S ≡ 0: {ka} + {kr − ka} = 1 for k ≥ 1. So d(n·per) = 1 − S(n) = 1 for all n, and μ₀ := 0. From now on, 1 ≤ j ≤ per − 1.

The properties of F_j for 1 ≤ j ≤ per − 1:
- **Values.** F_j takes values in Z − jβ.
- **Discontinuities.** They lie in the finite set X_j ⊂ 𝕂 ∩ [0, 1), consisting of 1 − δ, {η}, {−γ − δ}, {η − δ}, and {η − i/a − δ} for 1 ≤ i ≤ r − 1.
  - F_j is continuous at 0 on the circle: the jumps of w and ⌊η − y⌋ cancel there.
  - Some jumps are left-continuous. These come from the floors of η − y, η − x and a{η − x}.
  - Let F_j⁺ be the right-continuous version. It takes values in Z − jβ and agrees with F_j off X_j.
- **Orbit of 0.** For t ≥ 0 the point {t a} never meets X_j. Write points of 𝕂 as x + y·a with x, y ∈ Q. Since η = (j/per)(r + 1) − (j/per)a and γ = j/per + (j/per)a, and 1/a = r − a, every point of X_j other than 1 − δ has a-coefficient ≡ −j/per (mod 1), which is not an integer for 1 ≤ j ≤ per − 1; {ta} has integer a-coefficient t, so the two differ by an irrational number. For 1 − δ = r − a ≡ −a: {ta} = {−a} would need (t + 1)a ∈ Z, which is impossible. (For j = 0 this fails: {(i − 1)a} ∈ X₀.) Hence F_j({ta}) = F_j⁺({ta}) for all t ≥ 0. In what follows F_j means F_j⁺.
- **Mean zero.** F_j is Riemann integrable and the rotation is uniquely ergodic (Weyl). So the Birkhoff averages along the orbit of 0 converge to ∫F_j. These averages equal (d(n·per + j) − d(j))/n, which tends to 0 since d(T) = o(T) (Cristofaro-Gardiner–Li–Stanley, Lemma 2.1; or Hardy–Littlewood). Hence ∫F_j = 0. It is also checked exactly in `intcase.py`.

## Step II. Renormalisation (PROOF.md Steps 1–4)

Let X = {0} ∪ ⋃_{j≥1} X_j and apply PROOF.md Steps 1–4 to the rotation by δ with marked set X, so that there is one graph G for all j. The functions F_j⁺ are right-continuous with discontinuities in X, as PROOF.md Step 1 assumes.
- Lemma 1 (finitely many normalised states) and Lemma 2 (primitivity) use only X ⊂ 𝕂 and δ ∈ 𝕂 of bounded type.
- **Lemma 3.** Excursion sums of F_j over an excursion of length h lie in Z − hjβ ⊂ (1/den β)·Z. This is a discrete set, and the sums are bounded (Denjoy–Koksma, using ∫F_j = 0, and Slater). So they are eventually periodic. Advance n₀ past the common preperiod and lengthen the period to a common one for all j, so that every s_j repeats.
- Lemmas 4–6 do not depend on the particular F.

Then, for each j, Lemmas 4, 5 and 6 hold with:
- prefix weights φ_j on the common graph G;
- the common return times H_k of the leftmost cell;
- the common Parry measure;
- starting offsets d(j) = O(1).

In particular:
- (4) max_{n<H_k} d(n·per + j) = λ₊^{(j)} k + O(1), and similarly for the minimum with λ₋^{(j)};
- (5) (1/H_k) Σ_{n<H_k} d(n·per + j) = μ_j k + O(1);
- (6) λ₋^{(j)} ≤ μ_j ≤ λ₊^{(j)}. Suppose μ_j equals λ₊^{(j)} or λ₋^{(j)}, and call that common value λ.
  - By Lemma 6 every path weight is λk + O(1).
  - The path of N = 0 consists of first edges, whose weights are φ = 0, so it has weight 0 for every k. Hence λ = 0.
  - So every Dumont–Thomas sum is O(1), and the walk d(n·per + j), n ≥ 0, is bounded (as in PROOF.md Step 6).

## Step III. The average over all T: Σ_j μ_j = 0

**Lemma III.1.** Let X ∈ N be large (so that M₂ ≥ 1), M₁ = ⌊X/u⌋ and M₂ = ⌊X/v⌋. Then

  Σ_{T=0}^{X} d(T) = (X/per)·(A_u(M₁) − A_u(M₂)) + O(X).

*Proof.* Let P_X = {p = (m, n) ≥ 0 : z_p := m u + n v ≤ X}.

1. **Swap the sums.** Σ_{T=0}^{X} #{p : z_p ≤ T} = Σ_{p∈P_X} (X + 1 − ⌈z_p⌉).
2. **Split by k = m − n.**
   - Either z_p = n·per + k u (k ≥ 0, with m = n + k), or z_p = m·per + l v (l = −k ≥ 1, with n = m + l).
   - Since per ∈ Z and v = per − u, ψ(z_p) = ψ(k u) on the first family and ψ(z_p) = ψ(l v) = −ψ(l u) on the second. This is where the minus sign below comes from.
   - For k ≠ 0, z_p is irrational, and X + 1 − ⌈z_p⌉ = X − z_p + 1/2 + ψ(z_p).
   - On the line k = 0 (z_p = n·per) the true weight X + 1 − n·per differs from X − n·per + 1/2 by 1/2. There are O(X/per) such points, so this costs O(X).
3. **Smooth part.** For k ≥ 0 the inner sum over n is G(X − k u), and for l ≥ 1 it is G(X − l v). Here
   - G(Y) := Σ_{n=0}^{⌊Y/per⌋} (Y − n·per + 1/2);
   - G(Y) = P(Y) + b({Y/per}), with P(Y) = Y²/(2·per) + Y(1/(2·per) + 1/2) and b bounded. The dependence of the linear term on the fractional part cancels exactly.

   Apply Euler–Maclaurin in k and in l, with the sums ending at k = M₁ and l = M₂.
   - The integrals give (1/u + 1/v) ∫_0^X P(y) dy. Since 1/u + 1/v = per/vol, this is X³/(6 vol) + (1 + per)X²/(4 vol) + O(X), which equals Σ_{T≤X} (T² + per·T)/(2 vol) + O(X).
   - The near endpoints: the k-sum starts at k = 0 and contributes +P(X)/2. The l-sum starts at l = 1 and contributes −P(X)/2. These cancel.
   - At the far endpoints, P(X − M₁u) and P(X − M₂v) are O(1).
   - The derivative corrections are O(X), and the b-terms are O(X/u + X/v).
4. **Fluctuating part.** Write w_k = ⌊(X − k u)/per⌋ + 1 = (X − k u)/per + 1/2 − ψ((X − k u)/per), and w′_l likewise with X − l v. Then Σ_{k≥1} w_k ψ(ku) − Σ_{l≥1} w′_l ψ(lu) splits into three pieces.
   - The ψ·ψ cross terms are O(X).
   - The (1/2)·C_u terms are O(log X).
   - The main terms are (1/per)[Σ_{k≤M₁} (X − k u)ψ(k u) − Σ_{l≤M₂} (X − l v)ψ(l u)]. Note u·M₁ = X + O(1) and v·M₂ = X + O(1).
     - Σ_{k≤M} (M − k)ψ(ku) = Σ_{N<M} C_u(N) = M·A_u(M) − C_u(M).
     - Hence the main terms equal (X/per)(A_u(M₁) − A_u(M₂)) + O(log X). This uses |C_u(M)|, |A_u(M)| = O(log M), which holds because u is a quadratic irrational, so of bounded type. ∎

C_u depends only on {u}, so u > 1 is harmless.

**Corollary III.2.** Σ_{T≤X} d(T) = O(X).

*Proof.* Theorem B of PROOF.md applies to y = {u}, which is quadratic, hence of bounded type. It gives A_u(M) = (1/12) Σ_{ℓ≤k(M)} (−1)^ℓ a_ℓ + O(1). The ratio M₁/M₂ → a is fixed, and q_{k+2} ≥ 2q_k, so k(M₁) − k(M₂) = O(1). Hence A_u(M₁) − A_u(M₂) = O(1). ∎

Numerically, A_u(M₁) and A_u(M₂) each drift like log X, but their difference stays bounded. The cancellation is genuinely needed.

**Lemma III.3.** Σ_{j=1}^{per−1} μ_j = 0.

*Proof.* Recall d(n·per) = 1. By (5), Σ_{T<per·H_k} d(T) = Σ_{j≥1} Σ_{n<H_k} d(n·per + j) + H_k = H_k (Σ_j μ_j) k + O(H_k). By Corollary III.2 the left side is O(per·H_k). Divide by H_k k and let k → ∞. ∎

## Step IV. Classes with jβ ∉ Z are not coboundaries

**Lemma IV.1.** If jβ ∉ Z, the walk n ↦ d(n·per + j) is unbounded.

*Proof.* Suppose it is bounded.

1. **The Cantor model.** Pass to the Cantor (Sturmian) model of the rotation: double each point of the full Z-orbits of X under R, giving a compact metric space Ω̂. On it:
   - the rotation R̂ is a minimal homeomorphism;
   - F_j lifts to a continuous F̂_j;
   - the orbit of 0⁺ realises the walk: R̂^t(0⁺) = {ta}⁺ for t ≥ 0, and at a doubled point p the lift satisfies F̂_j(p⁺) = F_j⁺(p). Since {ta} ∉ X_j for t ≥ 0 (Step I), F̂_j(R̂^t(0⁺)) = F_j⁺({ta}) = F_j({ta}). (The orbit of 0 is itself doubled, because 0 ∈ X; this does not matter.)
2. **A continuous coboundary.** Use the Gottschalk–Hedlund theorem in its forward-sum form (Katok–Hasselblatt, Theorem 2.9.4): for a minimal homeomorphism of a compact metric space, if the forward Birkhoff sums of a continuous function are bounded at one point, the function is a continuous coboundary. Sketch: take a minimal set of the skew product (x, s) ↦ (R̂x, s + F̂_j(x)) inside the compact closure of the forward orbit of (0⁺, 0). Translation invariance in s forces this minimal set to be the graph of a continuous function. So F̂_j = ĝ − ĝ∘R̂ with ĝ continuous.
3. **Push down.** This gives F_j = g − g∘R with g bounded and measurable, defined off a countable set.
4. **The eigenvalue.** Then e(g)∘R = e(g)·e(−F_j) = e(g)·e(jβ), where e(t) = exp(2πit) and we used F_j ∈ Z − jβ. So e(jβ) is an L² eigenvalue of the irrational rotation by δ.
   - Such eigenvalues are exactly e(kδ), k ∈ Z.
   - Then jβ − kδ ∈ Z, which forces k = 0 and jβ ∈ Z, a contradiction. ∎

## Step V. Proof of Theorem 3

By Lemma III.3 there are two cases.

1. **Not all μ_j = 0.** Since Σ_j μ_j = 0 (Lemma III.3), some μ_j < 0 (and some μ_j′ > 0, which is used for the upper bound). Then λ₋^{(j)} ≤ μ_j < 0. By (4), min_{n<H_k} d(n·per + j) ≤ λ₋^{(j)} k + O(1) → −∞.
2. **All μ_j = 0.** Take j = 1; then jβ = β ∉ Z. Suppose λ₋^{(1)} = μ_1. Then by (6) the walk is bounded, which contradicts Lemma IV.1. So λ₋^{(1)} < 0, and we conclude as in case 1.

The same argument with max gives the upper bound. Logarithmic rates follow from H_k = Θ(ρ^k), as in PROOF.md Step 6.

## Checks

**scripts/intcase.py, and CI (`verify.py` section 7).** F_j and the exact certificates.
- Lemma I.2 is checked exactly against brute-force counts, for all j.
- For every j, ∫F_j = 0 exactly, and F_j ≡ 0 exactly when jβ ∈ Z.
- Two certificates are recomputed.

**scripts/experiments/int_table.py → results/int_table44.jsonl.** An exact certificate table over all 70 Pick-admissible (per, vol) with per ≤ 44, r ∈ Z, r ≥ 3 and β ∉ Z. Pick-admissible means vol ≡ per (mod 2) and vol ≥ per − 2.
- 1510 non-flat classes, every one certified.
- λ₋ = −λ₊ exactly in every class, and |μ_j| < 10⁻⁹.
- F_j ≡ 0 exactly when jβ ∈ Z.
- d is unbounded below for every pair.

**scripts/experiments/tau_check.py.** F_j^τ = −F_j exactly, for τ(x) = −x̄. This is the same Galois antisymmetry as for C_a + C_{1/a}, and would explain λ₋ = −λ₊ and μ_j = 0 for each j. Not needed for Theorem 3.

**scripts/experiments/exact_d.py and lemma31.py (written by the referee).**
- exact_d.py computes d(T) exactly in O(X) time, using integer square roots.
- lemma31.py checks Lemma III.1 and Corollary III.2, and the class means.
- There is no lower drift when β ∈ N (controls (9, 9) and (13, 13)).

**Referee's other independent checks** (not in the repo):
- Exact d(T) in O(X) time, using integer square roots.
- Lemma I.2 for n < 120 on 8 pairs, 4 of them with per > 30.
- Lemma III.1 for X up to 3·10⁶ on 6 pairs.
- d(T) up to 10⁷: for (35, 49), min −8.59 and max +12.12; for (6, 4), min −3.875 and max +5.125. The slopes are consistent with the certified rates.
