# Referee report on GALOIS_v2.md (exact symmetry for all Galois pairs)

> Repo note: the scripts named here are in scripts/experiments/symmetry/galois/ (the referee ran them against copies of the repo engine in an engine/ folder; in the repo they import the engine from scripts/ directly), with logs in results/symmetry/galois/. The certify.py rate bug of Issue 9 is fixed in the repo (rho_exact = 1/scale); engine_rates.log shows the old, buggy rates. The 349-row table is unaffected (verify.py checks rho = 1/eps0 for every row).

*Referee: Claude Opus (independent instance), 2026-12-15. Supporting files (PROOF.md Step 7, framework.md, selfsimilarity.md, bridge.md, coboundary.md) were taken as given. I checked that their hypotheses hold where GALOIS_v2.md uses them. Scripts and logs are in this folder.*

## Verdicts

| Item | Verdict | One-line reason |
|---|---|---|
| **Theorem 2** (block size, coboundary, power of a unit, reduction to coboundary.md) | **MINOR** (presentation only) | Checked line by line. I found no mathematical gap: it proves c₋ = −c₊ for every Galois pair. Three steps are compressed and should be written out (Issues 1–4). |
| **Theorem 1** (direct proof on Ω^(n₀), both signs σ) | **MINOR** | I checked Lemmas 0–4 and the trace assembly on their main lines and found no error. Some "verbatim" transfers were not re-derived line by line (listed below). Small wording fixes (Issues 6–8). |
| **Corollary 1.1** (non-Galois τ-duality) | **MINOR** | Follows provided the proof of Theorem 1 uses only (A1′) and (A2_Λ). Spot checks found no Galois-specific step. Not tested by me numerically. |
| **§6 computer checks** | **MINOR** | The characteristic-polynomial symmetry reproduces (343/343). The claim in §6.5 that "\|c₊* − c₊^orig\| = 0.0" cannot be reproduced as stated, and the repo engine's rate output is wrong by a factor P when the sums need lengthening (Issue 9). Symmetry is unaffected. |

**Bottom line.** Theorem 2 alone establishes c₋ = −c₊ (hence λ₋ = −λ₊) for every real quadratic α whose trace is a non-integer rational. This holds for any norm and either ordering of α, ᾱ, given the refereed coboundary.md Theorem 3. I verified every hypothesis of that theorem for the reduced system, by hand and by exact computation on 12 pairs. Those pairs include non-ring lattices, H₀ < 0 at level 0, failure of (A5), and norms −1, 3, 1/64 and 1/400.

---

## 1. Theorem 2: detailed check (critical path)

**(a) Block size Q = Mq preserves the rates exactly.** Put s(k) = {kα} + {kᾱ} − 1 ∈ (−1, 1). Write k = Qt + j and u = {tQα} = R^t_{δ_M}(0). Since Qtᾱ = Mtp − Qtα, we get s(k) = {u + jα} − {u − jᾱ}. This equals h_{{jᾱ}}(u) − h_{{−jα}}(u) and vanishes when q | j. Hence S(Qm) = Σ_{t<m} F_M(R^t 0) exactly, and |S(n) − S(Q⌊n/Q⌋)| < Q. Then

max_{n≤N} S(n) = max_{m≤N/Q} S(Qm) + O(1), and log(N/Q) = log N + O(1).

So c₊ and c₋ are unchanged exactly, not just up to constants. I also checked the identity by brute force from the definition of S (exact, 40 blocks, 12 pairs).

**(b) (A1) for δ_M.** ⌊Qα⌋ − Qᾱ > Q(α − ᾱ) − 1 > 1 when M > 2/(q(α − ᾱ)). Also m₀ = Mp − 2⌊Qα⌋ ∈ ℤ. Correct.

**(c) Λ-separation for F_M.** I re-derived it. A difference x_j⁺ − x_{j′}⁻ ≡ jp/q + (j′ − j)α lies in ℤ + ℤQα only if Q | (j′ − j), forcing j = j′ and q | j, which is excluded. Correct. It is needed so that the pushed points x_i* stay pairwise distinct.

**(d) The cohomologous F*.**
- **x_i* is the right point.** T(u, v) = (u, v) + Ψ(δ − ν(u)), so T^r Ψ(x) = Ψ(R^r x).
- **r_{i′} = r_i.** Three facts give this:
  - τ̂Ψ(x_i) = Ψ(x_{i′}). This holds even when x̄_i < 0, because n_i = ⌈x̄_i⌉ ≤ 0 is allowed.
  - τ̂T = Tτ̂ on V (framework Lemma 2.4(b)). Its proof is general: τ̂TY and Tτ̂Y lie in the same coset ρY + Ψ(δ + ℤ), which meets V once.
  - τ̂Ψ(x_i*) ∈ Ω. This follows from coboundary Lemma 2(1), since Ψ(x_i*) ∈ Ω₀: x̄_i* > 0 and x_i* ≠ A.
  So x_{i′}* = {τx_i*}.
- **The transfer function ψ.** I verified the identity h_{x*}(u) − h_x(u − rδ) = {u} − {u − rδ}. Its sum over the pairs (i, i′) cancels, and the telescoping formula for ψ is correct in both cases r > 0 and r < 0. ψ is bounded by Σ|r_i|, so S*(m) − S(Qm) = ψ(R^m 0) − ψ(0) = O(1). The max and min rates are therefore unchanged. The identity checks exactly (see §5).
- **(A5) and values.** (A5) holds because Ψ(x_i*) ∈ Ω and x_i* ∉ Λ (so x̄_i* ≠ 0 and x_i* ≠ A). F*(0) = F_M(0) − Σw_i k_i, using Σw_i r_i = 0. The computation F_M(0) ≡ pM²(q − 1)/2 (mod ℤ) is correct, and only rationality is used later.

**(e) The power ε = ε₀^k.**
- **Existence.** R = ℤ + ℤA₀δ_M is the multiplier ring. Totally positive units have norm +1. The image of ε₀ in (R/QR)^× has finite order k, so ε ≡ 1 mod QR exists.
- **ε fixes every marked point.** x_i* ∈ (1/Q)Λ, since (1/Q)Λ = (1/Q)ℤ + ℤα. So (ε⁻¹ − 1)x_i* ∈ QR·(1/Q)Λ = Λ, and D_ε fixes every m_i.
- **Return-map half of (A3).** This needs only εΛ = Λ, N(ε) = 1 (so D_εΨ = Ψ(ε·) and D_εΓ = Γ) and framework Lemma 2.1. D_ε maps the T-orbit in V order-preservingly onto the orbit in the strip [0, ε) × ℝ. **Any** totally positive unit ε < 1 of R is a valid renormalisation scale in the sense of (A3); ε₀ itself is never needed.
- **Excursion-sum half of (A3).** The pair (y, k) with R^k(εy) = x_i* and 0 ≤ k < h(εy) is unique (Kakutani tower). Via D_ε⁻¹ it corresponds to the orbit point of Ψ(x_i*) with v in [εx̄_i*, εx̄_i* + H). With π = id and (A5), m = 0 is the only solution: x̄_i* > εx̄_i* and x̄_i* − H < 0. So the jumps of R_εF* are exactly those of F*, plus possibly one at A.
  - The rationality step is valid. G = R_εF* − F* is constant on [0, A) and on [A, 1), with ∫G = 0. So (1 − δ)C₀ + δC₁ = 0 with C₀, C₁ ∈ ℚ, which forces C₀ = C₁ = 0.
  - This replaces selfsimilarity.md Lemma 3.3(1), which used S(qY) = 0 and is specific to norm 1. I checked the replacement; it is correct.

**(f) Does coboundary.md secretly use the norm-1 structure?** I read Proposition 0, Lemma 1, Corollary 1.1, Lemmas 2, A, B, and Theorems 1–3. Everything used is derived from (A1)–(A3):
- ε ∈ O, εO = O, N(ε) = 1, b < 0 and R^{|b|}(ε) = 0 come from Proposition 0.
- M = −m₀ ≥ 1, H₀ > 1 and the case analyses come from (A1).
- (A5) comes from Lemma 1.

Proposition 0's remark explicitly treats non-ring O. Nothing uses that O is a ring, that ε is fundamental, the special form of F, or q-torsion. I found no hidden dependency. Lemma B is also available here, because (A5) holds for F*.

**(g) From A*(y) back to S\*.** Theorem 2(4) needs the coboundary/framework matrix A*(y) (framework Lemma 2.3: floors T^m(εI_c) ⊂ I_{d_m}, weights φ_m = Σ_{i<m} s_{d_i}) to be the Dumont–Thomas prefix-sum matrix of the self-similar tower {ε^j I_c*}. It is. Level-0 excursions have length 1, so S*(t) is exactly a path weight for t < H_j, and H_j = Θ(ε^{−j}) by primitivity (coboundary Theorem 2). I rebuilt A*(y) independently from floors and checked det/trace symmetry, λ*₋ = −λ*₊, and that c*₊ = λ*₊/log(1/ε) equals the true rate (§5).

---

## 2. Theorem 1 and Lemmas 0–4: what I checked

**Checked by hand, no error found:**
- **Lemma 0.** The pairing {τx_j⁻} = x_j⁺ for either σ, and x_i ∉ Λ₀. The rationality pairing w_i x_i + w_{i′}x_{i′} ∈ ℚ, and Λ₀-separation.
- **Lemma 1.** εΛ₀ = Λ₀ and N(ε) = 1 from M ∈ SL₂(ℤ). All entries of M are ≥ 1 because both M_A and M_B occur. The sign separation σL̄₀ > 0 > σL̄₁, and the fundamental domain and its area.
- **Lemma 2.**
  - h₀ = m₁₁ + m₂₁ and h₁ = m₁₂ + m₂₂ (I re-derived M⁻¹).
  - The jump bijection Φ_{n₀} on S^(n₀), and the inequalities σ(ū_{r+1} − ū_r) = −H(u_r) for both signs.
  - Interiority, and uniqueness of the representative in the closure of Ω^(n₀).
- **Lemma 3(1).** ∂C^(n₀) = −μ, including the two connector terms. The coefficient of δ₀ is F(ℓ⁻) − F(0⁺) − Δ₀ = Σw_i = 0. The horizontal-jump computation on T_h^(n₀) uses R_εF^(n₀) = F^(n₀), and (J4) closes the argument.
- **Lemma 3(2).** The abstract route (J2), antisymmetrisation, and κ′ = 0. For σ = +1 this uses Q₄ ∩ B_r, which ρ₊₁ maps to itself, with Up(L₀ + s) = 0. For σ = −1 it uses Q₁ ∩ B_r, which ρ₋₁ maps to itself, with Up(s) = F(u) − F(εu) = 0 because u and εu both lie in the leftmost cell. The algebraic cancellation giving (H) uses Dρ_σD = ρ_σ.
- **Lemma 4.**
  - Classification of Γ ∩ closure(Ω^(n₀)). I re-derived aΔ = H₀u + L₁v (Case 1) and bΔ = H₁u − L₀v (Case 2), and the bounds.
  - W ≡ 0 on all four quadrants.
  - Case 1: T^{h₀}(εL₀, 0) = (εℓ, −H₀/ε) via the Ψ(L₁)-coordinate; h₁ > h₀; T^{h₁−h₀}(εℓ) = 0; T^k(0) ∈ (εℓ, ℓ) for 1 ≤ k < h₀.
  - Case 2: T^{h₁−1}(εL₀, H₁/ε) = (L₀, H₁), and W(P) = R_εF(L₀⁺) − F(L₀⁺) = 0.
  - Branch count 3 in both cases, including the coincidences c_A⁺ = c₁ and c₀ = c_A⁻.
- **Theorem 1.** Local constancy of W^(n₀) near m_i is argued directly (Up is constant near y_j because T^r(y_j) ∉ Λ₀ ∪ S for r ≥ 1). This is simpler than coboundary's argument and correct. Multiplicity 2, the pairing ω(m_{i′}) = −ω(m_i) for both signs, generic fixed points, and Newton's identities. |Fix(Dⁿ)| = |N(1 − εⁿ)|.

**Not re-derived line by line (accepted as plausible "verbatim" transfers):**
- coboundary.md Theorem 2 Step 1 (n-step strip induction) and Theorem 3 Step 1 on (Ω^(n₀), f_{n₀}).
- framework Lemmas 2.3/2.5 on Ω^(n₀).
- The claim that PROOF.md's A(y) for the admissible (n₀, L), including the lengthening by P, equals the W^(n₀)-weighted transition matrix. I checked that floors and prefix sums match the definitions, not the bookkeeping for P > 1.

---

## 3. Corollary 1.1

The proof is "every step was under (A1′) + (A2_Λ)". I looked for Galois-specific inputs in Lemmas 0(2)–4 and Theorem 1 and found none. Rational weights enter only through discreteness in PROOF.md Lemma 3, and the bridge.md Lemma 7.2(1) cell count needs only x_i ∉ Λ₀ and Λ₀-separation. Positivity c > 0 is correctly excluded. I did not run the non-Galois examples of §6.6.

---

## 4. Numbered issues

**1. Theorem 2(3): citation of selfsimilarity.md Theorem 2.2 (⇐) "verbatim" (MINOR).** That theorem and Lemma 2.1 are stated for the ring O. They use ε = u − Yδ, X² − DY² = 4, and the explicit formula for h_ε, which relies on δ² = m₀δ − k₀ with k₀ ∈ ℤ. For non-ring Λ the "iff" statement is not literally meaningful. Only the first paragraph of the (⇐) proof is used, and it needs only εΛ = Λ, N(ε) = 1 and framework Lemma 2.1.
*Fix:* say so, or insert the four-line argument directly: D_ε maps (P + Γ) ∩ V order-preservingly onto (D_εP + Γ) ∩ ([0, ε) × ℝ). Do the same for the citation of Lemma 3.3(2): state that P* := Ψ(x_i*), that D_ε⁻¹Ψ(x_i*) ≡ Ψ(x_i*) mod Γ, and that γ′ = ε⁻¹γ ∈ Λ uses εΛ = Λ.

**2. Theorem 2(3), last paragraph: why G is constant on [0, A) and on [A, 1) (MINOR).** The text goes straight from "m = 0 is the unique solution" to "G is constant on [0, A_M) and [A_M, 1)". Three facts are missing:
- By Kakutani uniqueness each x_i* occurs for exactly one pair (y, k), and that pair has y = x_i*. So R_εF* jumps by w_i at x_i* and nowhere else in (0, 1) \ {A}.
- F* has zero jump at 0, because Σw_i = 0. So orbit points crossing 0 contribute nothing.
- h(εy) is constant on [0, A) and on [A, 1), by the return-map identity.

*Fix:* add these three sentences, as in coboundary.md Lemma 1 Step 2. Also say that ∫₀¹ R_εF* = ε⁻¹∫F* = 0 uses the Kakutani partition of measure ε(h₀(1 − δ) + h₁δ) = 1.

**3. Theorem 2(4): identification of A*(y) with the Dumont–Thomas matrix (MINOR).** The text applies "PROOF.md Steps 3–4" to the cells ε^j I_c* but never says that coboundary's A*(y) (framework Lemma 2.3, weights φ_m) is exactly the Dumont–Thomas prefix-sum matrix of that tower. That identification is what lets the det symmetry of A*(y) control S\*.
*Fix:* add the identification explicitly. Also note that the level-0 excursion lengths are all 1, so W_d ≡ 0. Spell out the sandwich H_j ≤ N < H_{j+1}, which uses H_{j+1}/H_j = O(1). Optionally, get λ*₋ = −λ*₊ directly from the closed-walk weight multisets (PROOF.md Step 7, item 4) instead of framework Lemma 5.1.

**4. Theorem 2: make the transfer of rates explicit (MINOR, trivial).** Add the chain

max_{n≤N} S(n) = max_{m≤N/Q} S(Qm) + O(Q) = max_{m≤N/Q} S*(m) + O(1 + ‖ψ‖) = c*₊ log N + O(1),

and the same for min, so that c₊ = c*₊ and c₋ = c*₋ = −c*₊. Also note that any totally positive unit ε ≡ 1 (mod QR) works, and so does any power fixing all m_i.
- In my runs the least such power k_fix can be smaller than the manuscript's k. For α = 1/4 + √2/8 (M = 3), k_fix = 2 while k = 6. This is harmless.
- Note that D_ε here fixes each m_i, so coboundary Lemma 1's permutation is the identity.

**5. Remark after Theorem 2 (not on the critical path; UNVERIFIED by me).**
- *The part I checked.* The jump-bijection part is correct: R_{ε^N}F = F* holds when ε^N x̄_i ≤ x̄_i* and x̄_i > 0. The condition x̄_i > 0 holds for α > ᾱ (coboundary Lemma 1 Step 5), and the same rationality argument applies.
- *The part I did not check.* The claim that the proof of selfsimilarity.md Theorem 4.1(1)–(2) "uses only ε₀Λ = Λ, N = 1, H₀ > 1" was not verified. That proof works with continued fractions of δ and the ring structure in its statement, and Rauzy induction must actually visit [0, ε₀).

*Fix:* either prove it, or mark the bound n₀ ≤ NkL_R as a remark supported by the §6.5 example only.

**6. Theorem 1, marked points (a) (MINOR, wording).** The list "T^r(y_j) ∉ {0, L₀, εℓ} ∪ S^(n₀)" should also include εL₀ and the other tower-boundary points. Simplest: "T^r(y_j) ∉ Λ₀ ∪ S^(n₀) for r ≥ 1". This covers every discontinuity of J^(n₀) and of F^(n₀) along the orbit.

**7. Lemma 3(1): "Repeating coboundary.md Lemma A Steps 1–2 verbatim" (MINOR).** At level n₀, U^(n₀) has extra vertical discontinuities that coboundary's Step 1 enumeration does not have. They come from the jump Δ₀ of F^(n₀) at L₀, and from the jump F(ℓ⁻) − F(0⁺) at 0 on the circle, propagated backwards. All of them lie on W^u(0), since L₀ ∈ Λ₀, so (J4) absorbs them and the argument is sound.
*Fix:* say this explicitly; the wording "verbatim" hides it.

**8. Lemma 2 / Theorem 1: lengthening by P (MINOR).** "Admissible (n₀, L)" should state explicitly that L already includes the factor P from PROOF.md Lemma 3. Otherwise s^(n₀+L) = s^(n₀) fails. Then ε = ℓ_{n₀+L}/ℓ_{n₀} is the scale of the lengthened period, and ρ(A(1)) = 1/ε. This matters for the numerics; see Issue 9.

**9. §6: rate comparisons, and a bug in the repo engine's `certify` (MINOR for this manuscript; worth fixing in the repo).**
- *The bug.* In `scripts/certify.py`, `scale` is accumulated over all L·P steps of the lengthened period. The code then sets `rho_exact = scale^(-P)`. So the reported `rho` is ρ_true^P and `rate_plus` / `rate_minus` are too small by the factor P whenever P ≥ 2. The fix is `rho_exact = 1/scale`.
- *Evidence 1: an independent reduction.* My Theorem 2 reduction (`thm2_check.py`, a different block size and scale) gives c*₊ equal to the engine's rate in all 4 checked cases with P = 1, to 1e-14. In all 4 cases with P = 2 it gives exactly 2 × the engine's rate: √3: 0.18983 vs 0.09492; √2: 0.28365 vs 0.14182; √5: 0.69270 vs 0.34635; √7: 0.63207 vs 0.31604.
- *Evidence 2: brute force.* Exact walks to N = 10⁸ (`brute_growth.py`) settle which is right. For α = (1 + √3)/4:
  - max S(n) − c log N stays within [0.00, 0.44] using c = 0.18983.
  - With the engine's c = 0.09492 it drifts from 0.56 to 1.97.
  - α = 1/4 + √2/8 behaves the same way.
- *Effect on the symmetry claims.* None: λ₋ = −λ₊ and c₋ = −c₊ do not depend on ρ. The PROOF.md 349-row table seems to have P = 1 ("no lengthening is needed"), so it is probably unaffected.
- *Effect on this manuscript.* The claim in §6.5 that "|c₊* − c₊^orig| = 0.0 (in float64) on all 12/12" is suspicious as written. With the engine, a reduced system with P = 1 and an original with P = 2 would disagree by a factor 2. The authors should say how c was computed.
- *Other repo outputs.* Any logged Galois rates (e.g. `results/galois.log`) with P = 2 should be recomputed.

**10. Exposition (optional).**
- §0 point 2 and Theorem 2(4) say "primitive transfer matrix … ρ(A*(1)) = ε⁻¹". Cite coboundary Theorem 2 for primitivity and framework Lemma 2.3(a) for the eigenvector.
- §7's "zero internal mathematical gaps" is stronger than what a referee can certify, given the "verbatim" transfers listed in §2 above. Suggest "no gaps found by referees".

---

## 5. What I verified by computation

All scripts are in this folder. They use exact ℚ(√D) arithmetic: `engine/qd.py`, copied unmodified from the repo. Every run took under 10 minutes and under 100 MB.

**`thm2_check.py` → `thm2_check.log`: independent implementation of Theorem 2.**

*Test pairs (12, all with α > ᾱ):*

| √D | Pairs (u, v) |
|---|---|
| √2 | (3/8, 1/4), (1/4, 1/8), (1/6, 1/9), (1/3, 1/5) |
| √3 | (1/3, 1/6), (1/4, 1/4) |
| √5 | (1/4, 1/10), (1/3, 1/8) |
| √6 | (1/4, 1/10) |
| √7 | (1/4, 1/12) |
| √13 | (11/6, 1/6) |
| √17 | (1/4, 1/4) |

They cover:
- M ∈ {1, 2, 3};
- level-0 H₀ ranging from −0.146 to 3.56;
- 9 non-ring lattices;
- norms −1, 3, −1/8, 1/64, 1/400 and others.

*Algebraic checks, 12/12 pass:*
- S(Qm) = Σ F_M(R^t 0), against brute-force S, for m ≤ 40.
- Λ-separation.
- (A5) for x_i*.
- r_{i′} = r_i and x_{i′}* = {τx_i*}.
- F*(0) ∈ ½ℤ.
- S*(m) − S(Qm) = ψ(R^m 0) − ψ(0) exactly for m ≤ 40, with max |S* − S(Qm)| ≤ 2.
- ε₀^k ≡ 1 mod QR fixes all m_i.
- k_fix | k.

*Dynamical checks, 8/12 pass:* the 4 skipped pairs have 1/ε ≥ 1.3·10⁶.
- (A3) exactly at the cell midpoints and left endpoints (y = 0, A, x_i*): R^h(εy) = εR(y) and R_εF*(y) = F*(y).
- A*(y) built from floors satisfies tr A*(y)ⁿ = tr A*(1/y)ⁿ mod 2⁶¹ − 1 for n ≤ #cells, and A*(y) ≠ A*(1/y).
- Karp gives λ*₋ = −λ*₊ in all 8.

**`engine_rates.py` → `engine_rates.log`.** The repo engine's (λ±, ρ, rate) for the original pairs; all are symmetric. Comparing with c*: equal for P = 1 and off by exactly a factor 2 for P = 2 (Issue 9).

**`brute_growth.py` → `brute_growth.log`.** Exact int64 walks of q·S(n) to N = 10⁸ for 5 pairs of norms −1, 3, 19/576, −1/8 and 1/32.
- max_{n≤N} S + min_{n≤N} S stays in [−7/3, 1/2] at every decade.
- max S − c* log N stays bounded (Issue 9).
- Negative control: golden α with t = 1/2, which is not the trace. There min = 0 and max grows 2 → 13/2, so the test detects one-sidedness.

**`gal_sym_local.py` → `gal_sym_local.log` and `gal_sym_local2.log`.** The main session's `files/gal_sym.py` re-run with a local copy of the engine. Its only change is the per-case alarm (30 s): **343/343 pass**, with 0 failures and 0 timeouts. These are trace power sums mod 2⁶¹ − 1 at 2 random y, for all D ∈ {2, 3, 5, 6, 7, 10, 13}. This reproduces `files/gal_sym.log` (343 ok).

**Not run.** The §6.4 Lemma 3 crossing test, the §6.6 non-Galois examples, and the exact Laurent palindromicity of §6.3.
