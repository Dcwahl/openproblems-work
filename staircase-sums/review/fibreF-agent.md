# Fibre frame for residual classes (q >= 2): agent report (2026-12-14 night)

> Repo note: the scripts named here are in scripts/experiments/residual/fibre/ (the referee's in fibre/ref/), with logs in results/residual/fibre/. Extracted literature texts (cg1/, lit/) and the generated class files (ext/) are not in the repo. All referee fixes are applied in PROOF_rational.md §3g.

Saved by the main session from the agent's final message (the agent could not write this file). Not refereed. Labels: PROVED (proof given here, modulo the literature in §1), CHECKED (exact Fraction/integer computation, scope stated), CONJECTURED.

Notation as in PROOF_rational.md: A = (b; b_1..b_n), a0 = p/q, vol = 4pq; W = (b; b_i, 2q·w(a0)) ∈ Z^{1+N}; F = (1; 1, 0, …, 0); (d; m) = dL − Σ m_i E_i, pairing dd' − Σ m m', c_1 = 3d − Σ m.

## 0. Summary
- **Lemma F (PROVED).** (6.3) ⇔ W ∈ C̄ ⇔ the Cremona reduction of W ends at F. (6.3) fails iff the reduction hits a negative entry.
- **Lemma O / Lemma H (PROVED).** The only exceptional classes tight at (a0, 1/2q) are finitely many fibre-orthogonal ones. The tail of w(z) is WE(R, q|z − a0|) with R = 1/q + O(s). In the F-frame, U·F = 4pq·μ (right) and 4pq·μ + 2q·s (left).
- **Theorem F (PROVED).** Two finitely computable slopes κ± with c_X(a0 ± s) ≥ 1/2q + κ± s, κ+ ≥ 1/4p, κ− ≥ −1/4p. If κ+ > 1/4p then c_X = 1/2q + κ+(z − a0) on a right neighbourhood; if κ− > −1/4p, likewise on the left (and then κ− ≤ 0). If both are strict, X has no infinite staircase. So each class is decided by an exact finite computation with no capacities: reduce W, then evaluate 2N + 1 integer linear forms. This replaces Theorem Q's lattice certificates.
- **Census (CHECKED, 127/127; all classes with (6.3), per ≤ 32, census32 as written at the time).** κ− = 0 in every class; κ+ equals the census line slope (1/2p for Prop 5(b), n′/c for the 10 Theorem Q classes); min(κ+ − 1/4p) = 1/1300, min(κ− + 1/4p) = 1/52.
- **Proposition FAM (PROVED).** The family (p+2q; p, q⁴), all coprime p > 3q, q ≥ 2, has no infinite staircase: c_X ≡ 1/2q on [1, a0]; c_X(z) ≥ (M+z)/(2(qM+p)) on [M, M+1], M = ⌊p/q⌋; c_X affine just right of a0. Equality with (M+z)/(2(qM+p)) there is CHECKED for 901 members (2 ≤ q ≤ 12, p ≤ 160), CONJECTURED in general.
- **Conjecture T (open, 127/127 checked).** For every residual class with (6.3), κ+ > 1/4p and κ− > −1/4p (in fact κ− = 0 always). With Theorem F, Theorem 6 and Theorem 4 this completes Conjecture 1.23 for rational convex toric domains (subject to PROOF.md and PROOF_integer.md, as before).

## 1. Literature
- **[CG1] (read).** Cristofaro-Gardiner, Symplectic embeddings from concave toric domains into convex ones, J. Differential Geom. 112 (2019) 199–232, arXiv:1409.4378 (text in fibre/cg1/cg1.txt).
  - Thm 1.2 (verbatim): "Let X_Ω1 be a concave toric domain and let X_Ω2 be a convex toric domain. Then there exists a symplectic embedding int(X_Ω1)→int(X_Ω2) if and only if c_k(int(X_Ω1)) ≤ c_k(int(X_Ω2)) for all nonnegative integers k."
  - Thm 2.1: for X_Ω1 rational concave and X_Ω2 rational convex with head b, int(X_Ω1) ↪ int(X_Ω2) iff int(B(Ω1)) ⊔ int(B̂(Ω2)) ↪ int(B(b)) ("only if" = Traynor trick).
  - [CG1] §4 cites Li–Li (Asian J. Math. 6 (2002) 123–144): every exceptional class of CP²#kCP̄² is exceptional for every symplectic form with the standard canonical class.
- **Packing criterion (PC) — from memory, standard, theorem numbers NOT verified.** For v with v_i ≥ 0: ⊔ int B(v_i) ↪ int B(v_0) iff v ∈ C̄ := {v² ≥ 0, v_0 ≥ 0, v·E ≥ 0 ∀E ∈ E_K}. Sources: McDuff–Polterovich (Invent. Math. 1994), Biran (GAFA 1997), Li–Liu (JDG 2001). "Packing ⇒ C̄" is [CG1]'s blow-up argument plus Li–Li, then a limit; the converse is used only to bound c_X from above.
- **Cremona reflections and positivity — from memory.** Reflections in L − E_i − E_j − E_k preserve E_K and C̄. Every E ∈ E_K other than an E_i has d ≥ 1 and all a_i ≥ 0. Existence checked (arXiv abstracts): Karshon–Kessler arXiv:1407.5312; Buse–Pinsonnault, J. Symplectic Geom. 11 (2013), arXiv:1104.3362.
- **CGHMP** Prop 2.1(4) and Thm 1.13, for the "no staircase" step, exactly as in Theorem P(iii).

## 2. Lemma F (PROVED)
W is integral, W² = 0, c_1(W) = 2. Equivalent: (a) (6.3); (b) W ∈ C̄; (c) the reduction algorithm ends at F.
- (a)⇒(b): [CG1] Thm 1.2 gives int E(2q,2p) ↪ int X; [CG1] Thm 2.1 gives the open-ball packing; (PC, easy direction) gives W ∈ C̄.
- (b)⇒(c): C̄ is Cremona-invariant; along the algorithm d = v·L ≥ 0 and v_i = v·E_i ≥ 0; each move lowers the integer d by ≥ 1, so it terminates at a reduced non-negative integral vector with v² = 0, c_1 = 2. Endpoint: suppose m_3 > 0, s = m_1 + m_2. Then Σ_{i≥3} m_i² ≤ m_3(3d − 2 − s) and d(d − 3m_3) ≥ (s + m_3)(s − 2m_3), giving m_1m_2 + m_3 ≤ m_3² ≤ m_1m_2, impossible. So m_3 = 0; d ≥ m_1 + m_2 and d² = m_1² + m_2² force m_2 = 0, d = m_1; c_1 = 2 gives F.
- (c)⇒(b): F = L − E_1 is nef, F² = 0, so F ∈ C̄; C̄ is Cremona-invariant.
- (b)⇒(a): as in Theorem F(iii) step 4 with z = a0 and the vector W/2q: (PC) and [CG1] Thm 2.1 give int E(1,a0) ↪ int((1/2q)X); ECH monotonicity gives (6.3).
Fine print: open domains and the closure C̄ throughout; W lies on its boundary; reflections are integral.

## 3. The F-frame
Fix Φ (product of Cremona reflections and permutations) with Φ(W) = F = L − E_{i1}, extended by the identity on tail coordinates. λ = 1/2q + μ, s = |z − a0|. The head part of V(z,λ) is W/2q + μA + (head(z) − w(a0)).

**Lemma H (PROVED).** a0 = [k_0; …, k_m], m ≥ 1, r_{j+1} = r_{j−1} − k_j r_j.
1. r_{j+1}(z) = (−1)^j(Q_j z − P_j), so ε := r_{m+1} = (−1)^m(qz − p), |ε| = qs.
2. For small s, w(z) = head(z) ⧺ WE(R, qs); head(z) has length len w(a0) and is affine on each side; R = r_m or r_m + ε, so R = 1/q + O(s).
3. Σ w(z)² = z and Σ WE(R,e)² = Re give |head(z)|² = z − |z − a0| + O(s²); hence ⟨head(z), w(a0)⟩ = a0 on the right and z on the left.

So U := Φ(V_head) = F/2q + μ·PA + s·PB±, PA = Φ(A), PB± integral. φ := U·F = V·W = 4pqμ (right), 4pqμ + 2qs (left); the first tail entry is exactly qs on both sides.

**Lemma O (PROVED).** If E² = −1, c_1(E) = 1, E·F = 0, then E = E_i or F − E_i with i ≠ i1. So the only exceptional obstructions tight at (a0, 1/2q) are the 2(N−1) classes Φ⁻¹(E_i), Φ⁻¹(F − E_i), together with W − E_tail. Any other class is slack by O(1). Sections with large tail multiplicity are handled by Theorem F(iii).

## 4. Theorem F (PROVED)
Rows (0 < s < η0), each with E·V = c_μ μ + c_s s exactly (φ_s = 0 right, 2q left):

| Row | (c_μ, c_s) |
|---|---|
| E_i | (PA_i, PB_i) |
| F − E_i | (4pq − PA_i, φ_s − PB_i) |
| F − E_tail | (4pq, φ_s − q) |

κ± := max(−c_s/c_μ) over rows with c_μ > 0, on the given side.
- (i) c_X(a0 ± s) ≥ 1/2q + κ± s.
- (ii) κ+ ∈ [1/4p, 1/2p], κ− ∈ [−1/4p, 0].
- (iii) If κ+ > 1/4p, c_X = 1/2q + κ+ s on a right neighbourhood; if κ− > −1/4p, c_X = 1/2q + κ− s on a left neighbourhood.
- (iv) If both inequalities in (iii) hold, X has no staircase.

Proof of (i): each row comes from a class in E_K (Cremona invariance); c_μ = A·E ≥ 0 since A ∈ C̄ (Traynor trick); a row with c_μ = 0 has c_s ≥ 0 (otherwise no λ works).
Proof of (ii): the F − E_tail row gives the outer bounds ±1/4p; 1/2p and 0 from scaling and monotonicity with c_X(a0) = 1/2q.
Proof of (iii), right side, μ = κs. U = (β+φ; β, x_i), φ = 4pqκs, β = 1/2q + O(s).
1. Bounds: x_i ∈ [0, φ], qs ∈ [φ/2, φ].
2. Enlarge the tail to (qs)^n, n ∈ {n_t+1, n_t+2, n_t+3} for parity. Suffices: dropping balls only makes packing easier; ⊔ int B(WE(qs, r′)) ↪ int E(r′, qs) ⊂ int B(qs) (Traynor).
3. Flips: the reflection in L − E_{i1} − E_a − E_b acts by (a, b) ↦ (φ − b, φ − a), β ↦ β + φ − a − b, fixes φ. Pair all entries > φ/2 (head bigs and tail entries; an even number by the choice of n). Then all entries ≤ φ/2, and β_f ≥ 1/2q − R(1 − φ/2qs) − O(s) = (4pκ − 1)/2q − O(s).
4. The final vector is reduced and non-negative, with square s(4pκ − 1) + O(s²) > 0. A reduced non-negative vector with v² ≥ 0 lies in C̄: write v = Σ(m_k − m_{k+1})G_k + (d − m_1 − m_2 − m_3)L with G_k ∈ {L − E_1, 2L − E_1 − E_2, 3L − E_1 − … − E_k}; G_k·E ≥ 3d_E − Σa = 1. So, by (PC) and [CG1] Thm 2.1, c_X(a0 + s) ≤ 1/2q + κs.
Left side: same, with φ = 2qs(1 + 2pκ); β_f ≥ (1 + 4pκ)/2q − O(s), U² = s(1 + 4pκ) + O(s²).
Proof of (iv): the argument of Theorem P(iii).
Geometric picture: the F-frame target is a ruled surface (base ≈ 1/2q, fibres O(s), small blow-ups). The tail is a ribbon E(qs, ≈ 2·base), a 2-section; the flips fold it. This is Theorem H's conic bundle through a Cremona frame. The method fails only for the volume tangent (slope 1/4p), the δ = 0 obstruction of Theorem Q.

## 5. Checks (exact arithmetic)
- run_frame.py / run_frame.log: on all 127 classes κ− = 0 and κ+ = census slope; e.g. (11;7,2⁴) 1/26, (16;10,3⁴) 1/38, (17;11,3⁴) 1/40, (19;13,3⁴) 1/50. binding.py pulls binding classes back: for (11;7,2⁴), right (5; 3,1⁴ | 2,2,2,1,0), left (1; 1,0⁴ | 1,0,0,0,0).
- flipcheck.py (127/127), both sides at s = 1/7003, 1/70003, 1/700003: Φ(V_head) as predicted, tail starts with qs, the flip certificate passes, cremona.packs passes at λ_pred; at s = 1/7003 it fails at λ_pred(1 − 10⁻⁶).
- leftblock.py: 126/127 classes have a left-flat class supported on X plus the ⌊a0⌋ unit weights; exception (17;8,4,4,4,1), a0 = 11/4.
- family.py: 901 family members: W ~ F, κ+ = 1/(2(qM+p)), κ− = 0, binding class E_R.
- family_W0.py: flip identity W ~ W0 for q ≤ 8, M ≤ 8; W0(q,r) reduces to F for all 19,023 coprime r < q ≤ 250.
- family_rec.py: recursion step for 4,385 pairs q ≤ 120; base case reduces to F.

## 6. Proposition FAM (PROVED)
Ω = (0,0), (0,2q), (p−3q,2q), (p+q,q), (p+q,0); M = ⌊p/q⌋, r = p − qM.
1. W ~ F for all coprime p > q: in W = (p+2q; p, q⁴, (2q)^M, 2·WE(q,r)), d minus the p-entry = 2q. Flip pairs (2q,2q) ↦ (0,0) (if M odd also (2q,q) ↦ (q,0)), giving W ~ W0(q,r) = (r+2q; r, q⁴, 2·WE(q,r)). The reflection on three q-entries gives (q+2r; q, r⁴, 2·WE(q,r)) = W(q,r). Follow the Euclidean algorithm: W ~ … ~ (2; 0, 1⁴) ~ F.
2. κ+ > 1/4p: E_R = (M+2; M, 1⁴ | 2^M, 1) ∈ E_K (E_R² = −1, c_1 = 1, Cremona-reduces to an E_i); E_R·W = 2p − 2qM − 2r = 0; for z ∈ [M, M+1], E_R·V = 2(qM+p)λ − (M+z). So κ+ ≥ 1/(2(qM+p)) > 1/4p.
3. κ− ≥ 0: E_L = L − E_{b_1} − E_{w_1}, E_L·W = 0, E_L·V = 2qλ − 1; c_X ≡ 1/2q on [1, a0].
4. Theorem F.
Open for the family: κ+ = slope(E_R) for all members.

## 7. What remains
Conjecture T: show some fibre-orthogonal exceptional class (from the finite set Φ⁻¹(E_i), Φ⁻¹(F − E_i)) has δ = pn′ − qm′ ≥ 1 on the right, and one beats −1/4p on the left (in practice one is flat). Leads: B− + B+ = q·E_last as classes and Φ(E_last) is a 2-section (E_last·W = 2); the Euclidean recursion of the family might generalise; or exclude κ+ = 1/4p by a second-order (volume) analysis of the flips.
Caveats: (PC), Cremona invariance and positivity cited from memory without theorem numbers; census32 was incomplete when the checks ran.

## 8. Files (this folder; exact arithmetic; repo's cremona.py and ech.py imported read-only)
frame.py (library), run_frame.py/.log, binding.py, show.py, flipcheck.py, leftblock.py, family.py, family_W0.py, family_rec.py, cg1/, fibre.py, famq.py.
