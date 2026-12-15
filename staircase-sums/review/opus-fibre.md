# Referee report: fibre frame for residual classes (REPORT_final.md, REPORT_T.md)

> Repo note: the scripts named here are in scripts/experiments/residual/fibre/ (the referee's in fibre/ref/), with logs in results/residual/fibre/. Extracted literature texts (cg1/, lit/) and the generated class files (ext/) are not in the repo. All referee fixes are applied in PROOF_rational.md §3g.

Referee: independent Claude (Opus) instance, 2026-12-14. I read both reports, the scripts, the extracted literature, and PROOF_rational.md §3–§3f. All my code is new and lives in this folder. It does not import frame.py, flipcheck.py or tcheck.py. Everything is exact integer/Fraction arithmetic.

## Verdicts

| Item | Verdict | Overall |
|---|---|---|
| Lemma F | CORRECT (small fixes to the write-up) | MINOR |
| Theorem F (with Lemmas H, O) | CORRECT WITH FIXES (none affects the logic) | MINOR |
| Proposition FAM | CORRECT (one proof step to write out) | MINOR |
| (C) second-order flip lemma + (D) Proposition T-L | CORRECT | MINOR (only for the "lattice width 2q" corollary; the core is ACCEPT) |
| Literature | CORRECT: every cited number checked in the texts | — |

I found no FATAL and no MAJOR problems. Every implication I was asked to scrutinise holds. The issues below are all wording or presentation gaps, each with a one-line fix.

---

## 1. Lemma F

Checked, line by line:
- W is integral, W² = vol − 4q²·a0 = 0, and c_1(W) = 2(p+q) − 2q(a0 + 1 − 1/q) = 2.
- **(a)⇒(b).** (6.3) is c_k(E(2q,2p)) ≤ c_k(X) for all k. Since c_k(int) = c_k for these domains (CG1, remark after Thm A.1), [CG1] Thm 1.2 gives int E(2q,2p) ↪ int X. [CG1] Thm 2.1 (both domains rational) then gives an open-ball packing. Shrink the balls, blow up, and apply KK Lemma 2.12(c). This gives W·E > −ε for every exceptional E; let ε → 0. Volume gives W² ≥ 0. Correct.
- **(b)⇒(c).** C̄ is preserved by reflections in the (−2)-classes. These preserve E_K (KK Lemma 2.16, MS §1.2) and the forward cone. So d ≥ 0 and v_i ≥ 0 along the algorithm. Each move changes d by d − m_1 − m_2 − m_3 ≤ −1, so the algorithm terminates.
- **Endpoint lemma.** Verified:
  - If m_3 > 0, then Σ_{i≥3} m_i² ≤ m_3(3d − 2 − s).
  - f(d) = d² − 3m_3·d is increasing for d ≥ s + m_3 ≥ 3m_3. This gives (s + m_3)(s − 2m_3) ≤ m_1² + m_2² − 2m_3 − m_3·s, i.e. m_1m_2 + m_3 ≤ m_3² ≤ m_1m_2. Contradiction.
  - So m_3 = 0. Then (m_1 + m_2)² ≤ d² = m_1² + m_2² forces m_2 = 0, and c_1 = 2d = 2 gives F. Correct.
- **(c)⇒(b).** F = L − E_1 is nef (KK Lemma 2.15: GW(L − E_i) ≠ 0, plus positivity), and F² = 0. Correct.
- **(b)⇒(a).** Correct, by the ECH route of REPORT_T §4 (see F3).

Minor fixes:
- **F1 (MINOR).** "(6.3) fails iff the reduction hits a negative entry" needs one more sentence. If no negative entry ever appears, then either:
  - d stays ≥ 0, and the algorithm stops at a reduced non-negative vector with v² = 0, which is in C̄ by the step-4 lemma of Theorem F; or
  - d would go negative, and c_1-invariance (Σm = 3d − 2) then forces a negative entry.
- **F2 (MINOR).** REPORT_final §1 still says "(PC) from memory, theorem numbers NOT verified". REPORT_T §4 replaces this with verified citations. Merge them. Note that [CG1] Cor. A.3 is exactly the step "c_k(⊔B(w) ⊔ ⊔B(λb_i)) ≤ c_k(B(λb)) ⇒ c_k(E(1,z)) ≤ c_k(λX)".
- **F3 (MINOR).** REPORT_final writes (b)⇒(a) as "(PC) and [CG1] Thm 2.1".
  - From v_n ∈ C_K you only get closed balls in int B(v_0(1 + 1/n)), for each n. That does not directly give an open-ball packing of int B(v_0).
  - Use REPORT_T's route instead: ECH monotonicity for each n, then n → ∞, then A.5 + A.3/A.1, then Thm 1.2. That route is valid. (Alternatively, cite the open-ball sharpness statement, McDuff JDG 2011, as quoted in CG1 §5.3.)
- **Cosmetic.** C̄ is defined by inequalities and only ever used through them. Calling it "the closure of C_K" is unproved and unnecessary.

## 2. Theorem F

Checked:
- **Lemma H.**
  - For z near a0 = [k_0; …, k_m] (m ≥ 1, k_m ≥ 2), the partial quotients k_0…k_{m−1} persist.
  - On the side with ε > 0: head = (x_0^{k_0}, …, x_m^{k_m}) and tail = WE(x_m, qs).
  - On the other side: head = (…, x_m^{k_m − 1}, y) with y = x_m + ε (y occurs once because y > x_m/2), and tail = WE(y, qs).
  - Head and R are exactly affine in s. |head|² = z − R·qs is an exact quadratic. Comparing O(s) terms gives ⟨w0, B+⟩ = 0 and ⟨w0, B−⟩ = −1. Hence U·F = V·W = 4pqμ (right) and 4pqμ + 2qs (left).
  - My code confirms "first tail entry = qs" on both sides and the affinity (c_s identical at s = 1/(10⁶+3) and 1/(10⁷+19)) for every class.
- **Lemma O.** This is a pure lattice computation (E·F = 0 forces a_{i1} = d, then exactly one other a_i = ±1). It is correct, including for tail indices.
- **(i)** Valid lower bound. Use E·V(z,λ) ≥ 0 for λ > c_X(z). Also c_μ = E·A ≥ 0, since A ∈ C̄ (or A = lim V/λ).
- **(ii)** κ+ ≤ 1/2p and κ− ≤ 0 follow from scaling and monotonicity, given c_X(a0) = 1/2q.
- **(iii), right side.** Rows give 0 ≤ x_i ≤ φ; the tail row gives qs ≤ φ.
  - Enlarging the tail is legitimate: ⊔B(WE(qs, r′)) has the capacities of E(r′, qs) ⊂ B(qs) (A.5), and dropping balls lowers capacities.
  - The flip formula (a, b) ↦ (φ − b, φ − a), β ↦ β + φ − a − b is correct.
  - β_f ≥ β − (N−1)φ/2 − (R/qs + 3)(qs − φ/2) = (4pκ − 1)/2q − O(s).
  - U_enl² = 4pμ + 4pq·μ² + qR′s² − n·q²s² ≥ (4pκ − 1)s − O(s²).
  - The decomposition v = Σ(m_k − m_{k+1})G_k + (d − m_1 − m_2 − m_3)L is correct.
- **(iii), left side.** I checked it separately: φ = 2qs(1 + 2pκ), β_f ≥ (1 + 4pκ)/2q − O(s), U² = (1 + 4pκ)s + O(s²). Correct.
- **Only these rows matter.** This is right in the strict case: the rows give the lower bound and the certificate gives the matching upper bound, so no completeness of the row list is needed.
- **(iv)** Feeds Theorem P(iii) correctly. c_X is affine on (a0 − η, a0) and on (a0, a0 + η). Packing stability (CGHMP Prop 2.1(4)) puts the singular points in a bounded set. The proof of Thm 1.13 forces any limit point to be a0, and a0 is not a limit point.

Fixes:
- **T1 (MINOR).** Lemma O's "Any other class is slack by O(1)" is not proved as stated, and it is not uniform.
  - Example: exceptional classes Φ⁻¹(dL − (d−1)E_{i1} − E_{t_1} − … − E_{t_{2d}}), with 2d tail entries and d ≈ n_t/2, have E·V ≈ β − d(2qs − φ) ≈ (4pκ − 1)/2q.
  - That is O(1) only because κ > 1/4p, and it tends to 0 in the bad case.
  - The statement is not used, since the certificate supplies the upper bound. Delete it or restate it as a consequence of (iii).
- **T2 (MINOR, but it concerns the most common case).** Step 3 says "pair all entries > φ/2 … an even number by the choice of n".
  - When κ+ = 1/2p, every tail entry equals φ/2 exactly and is not big. This covers every Prop 5(b) class: 117 at per ≤ 32 and 230 at per 34–42.
  - Then the choice of n cannot fix the parity of the head bigs.
  - Fix: pair an odd head big a with a tail entry φ/2, (a, φ/2) ↦ (φ/2, φ − a). β drops by a − φ/2 ≤ φ/2 = O(s).
  - flipcheck.py already does exactly this; the written proof does not. Also, n_t + 3 is unnecessary (n_t + 1 or n_t + 2 suffices).
- **T3 (MINOR).** Step 4 says "G_k·E ≥ 3d_E − Σa = 1". This holds only for k ≥ 3. For G_1 = L − E_1 and G_2 = (L − E_1) + (L − E_2), use nefness of L − E_i (KK Lemma 2.15). Alternatively, for positive entries cite KK Lemma 3.10.
- **T4 (MINOR).** Run the argument for rational z, where w(z) is finite, then extend to all z by continuity of c_X.
- **T5 (MINOR).**
  - §0 says "each class is decided by an exact finite computation". That holds only when both inequalities are strict; if κ+ = 1/4p or κ− = −1/4p, Theorem F decides nothing.
  - "2N + 1 linear forms" should be 2N − 1.
  - Lemma O lists only W − E_tail. Strictly, every E_{t_j} and W − E_{t_j} is tight at s = 0; harmless.

## 3. Proposition FAM

Checked:
- **Polygon.** Ω = (0,0), (0,2q), (p−3q,2q), (p+q,q), (p+q,0) has weights (p+2q; p, q⁴). b = p + 2q is attained at (p+q, q). The lower-right corner is a triangle of size q. The upper corner is a size-p triangle plus the triangle with vertices (p−3q,2q), (p,2q), (p+q,q), which is affinely E(3q, q) and has weights q, q, q. Confirmed with repo ech.convex_weights for 129 members.
- **Recursion.**
  - φ = d − (p-entry) = 2q is invariant.
  - (2q, 2q) ↦ (0, 0). For M odd, (2q, q) ↦ (q, 0), which keeps four q's.
  - Both parities reach W0 = (r + 2q; r, q⁴, 2·WE(q, r)).
  - The three-q reflection gives (q + 2r; q, r⁴, 2·WE(r, q)) = W(q, r), with no p > 3q requirement.
  - Base: W(k,1) → (2; 0, 1⁴) → F.
- **E_R.** E_R² = −1, c_1 = 1, E_R·W = 2p − 2qM − 2r = 0. For z ∈ [M, M+1], E_R·V = 2(qM + p)λ − (M + z). Its slope is 1/(2(qM+p)), which is > 1/4p because qM < p.
- **E_L.** E_L·V = 2qλ − 1, so c_X ≥ 1/2q on [1, ∞). Monotonicity then gives c_X ≡ 1/2q on [1, a0]. This side does not need Theorem F.
- **Conclusion.** By Lemma O, E_R and E_L are F-frame rows, so κ+ ≥ slope(E_R) > 1/4p and κ− ≥ 0. Theorem F(iii)–(iv) then applies.

Fix:
- **P1 (MINOR).** The report asserts that E_R is exceptional ("Cremona-reduces to an E_i") but gives no argument for general M. Add the induction:
  - The reflection in L − E_(M-entry) − E_(2) − E_(2) has E·C = −2. It sends (M+2; M, 1⁴, 2^M, 1) to (M; M−2, 1⁴, 2^{M−2}, 1).
  - Base cases: M = 0 gives (2; 1⁵), and M = 1 gives (3; 2, 1⁶) ~ (2; 1⁵).

Remarks:
- FAM settles the conjecture in PROOF_rational §3e ("Family (p+4; p, 2⁴), p odd ≥ 7": q = 2, and the line matches ((p−1)/2 + z)/(4p − 2)).
- 7 of the 10 Theorem Q classes are FAM members.
- The open claim κ+ = slope(E_R) held in all 129 further members I tested (q up to 61, M up to 200).

## 4. (C) and (D)

- **(C).** Re-derived:
  - x_i = sY_i/4p + νs²·PA_i ∈ [0, φ]. This uses 0 ≤ PA_i ≤ 4pq, i.e. A·Φ⁻¹(E_i) ≥ 0 and A·Φ⁻¹(F − E_i) ≥ 0.
  - φ = qs + 4pqνs².
  - Bounding the tail sum by n_max(qs/2 − 2pqνs²) is valid, because the factor is positive. It gives β_f ≥ s(2pν/q − C) − O(νs²), with C = |Y_{i1}|/4p + |R′|/2 + 3q/2 + Nq (generous).
  - U_head² = s + 4pνs² + qs²/4p + qR′s² + O(s³), and the enlarged tail contributes ≤ s + qR′s² + 3q²s².
  - All constants are correct. The bound holds for 0 < s < s_1(ν).
- **(D).**
  - The boundary analysis of the tangent count is right (n ≤ t/4p ⟺ pn ≤ qm).
  - In the proof: k = cap_X(t) − 1 ≥ 1, since H ≥ 1. N_k(z) > tλ_T(z) for small s > 0. Continuity plus (6.3) give N_k(a0) = t/2q, and N_k is affine on (a0, a0 + ε) with slope n″ > t/4p.
  - Then c_X ≥ N_k/t contradicts (C). Correct.
  - The Prop 5(a)/(b) ⇒ T_L/T_R corollaries are correct.
- **D1 (MINOR).** "Lattice width 2q ⇒ T_L" needs c_1(X) ≤ 2q to be justified. For monotone Ω, X ⊂ P(x_0, y_0) gives c_1 ≤ min(x_0, y_0). In general, use a two-point degenerate lattice polygon in the lattice-path formula.
- The witness statistics are CHECKED, not PROVED; label them so.
- (A) and (B): I re-checked both identities on 127/127 classes with my own rows (see below), plus Z = Y − 4pq·G with G_j ≥ 0.

## 5. Literature (checked against cg1.txt, kk.txt, ms.txt)

- [CG1] Thm 1.2 (int-to-int sharpness) and Thm 2.1 ("only if" by Traynor), verbatim.
- [CG1] Thm A.1, Cor. A.3, and Thm A.5 = [3, Thm 1.4].
- The Li–Li citation in [CG1] §4.
- KK Def 1.2, Thm 1.9, Lemma 2.12 (a)–(c), Lemma 2.15, Lemma 2.16, 2.17, Lemma 3.10, §6 facts (1)–(2), and Remark 6.1 (standard canonical class; Li–Liu JDG 58 (2001) Lemma 3.5 part 2).
- MS Def 1.2.1, the description of C_K, Thm 1.2.2 (closed E(1,a) in int B(μ) ⟺ open cone C_K), Cor 1.2.3, Prop 1.2.12.

All match what the agent says. The agent's closure argument (REPORT_T §4) is valid in both directions and needs no closed-cone packing theorem.

## 6. Independent computations (own code in fibre_ref/)

- **refcore.py, kappa.py.**
  - Own weight expansions, reflections and reduction. Ties are broken the opposite way to frame.py.
  - Rows are computed in ORIGINAL coordinates: C_j = Φ⁻¹(E_j), W − C_j and W − E_tail are paired with V(z,λ) built from the true weight expansion of z.
  - Every row class is certified exceptional by reducing it to an E_j.
- **run_kappa.py (census, per ≤ 32, 817 q ≥ 2 classes).**
  - Lemma F against the capacity-based census: the reduction hits a negative entry for exactly the 690 "fails63" classes and ends at F for exactly the 127 others. No class ended reduced ≠ F.
  - κ+ equals the census slope in 127/127 (1/2p for Prop 5; n′/c for the 10 Theorem Q classes).
  - κ− = 0 in 127/127. min(κ+ − 1/4p) = 1/1300 and min(κ− + 1/4p) = 1/52, matching the agent.
- **run_ech.py (10 Theorem Q classes + 20 random Prop 5 classes).**
  - Exact capacities via repo lp.dp for T = 600, with 1213–4606 capacities per class.
  - The second polygon of each class gives identical capacities.
  - On both sides at s = 1/1009, 1/10007 and 1/100003, the ECH lower bound max_k N_k(z)/c_k equals 1/2q + κ± s exactly, and never exceeds it (180/180).
  - Cremona packing, with both repo cremona.packs and my own implementation, passes at λ_pred and fails at λ_pred − s²/1000 (120/120).
- **run_ext.py (all 5119 q ≥ 2 classes at per 34–42, agent's enumeration).**
  - 255 classes reduce to F, matching the agent.
  - All 255 have κ+ > 1/4p and κ− = 0. min(κ+ − 1/4p) = 1/2812 at (33;29,4,4,4,4,4,2,2,2,2), and min(κ− + 1/4p) = 1/76.
  - I did not verify that the enumeration itself is complete. It is repo residual.domains with the same filter as classes.py.
- **run_lemF_ext.py.** Lemma F against exact capacities (lp.dp, t ≤ 300) on 24 random per 34/38 classes. All 12 "neg" classes violate (6.3) (first t between 7 and 18), and all 12 "F" classes have no violation.
- **run_fam.py.** 129 FAM members with q ∈ {13, …, 61} and M up to 200, outside the agent's ranges. For every member:
  - the polygon has weights (p+2q; p, q⁴) with per = 2(p+q) and vol = 4pq;
  - the explicit reflection chain of step 1 lands on F, for both parities and down to the base case;
  - the standard reduction also lands on F;
  - E_R is exceptional, E_R·W = 0, and the E_R·V formula holds at 4 values of z;
  - κ+ = 1/(2(qM+p)) exactly and κ− = 0.
- **run_fam_ech.py.** 5 large members ((40,13), (109,13), (95,22), (163,29), (127,41)). ECH bound = prediction, and the packing passes at λ_pred and fails just below it, on both sides at s = 1/10007 and 1/100003.
- **run_BD.py, run_G.py.**
  - (B) identities hold on 127/127, and the (A) equivalences on 127/127.
  - Z = Y − 4pq·G with G_j ≥ 0 holds on 127/127.
  - Prop T-L witnesses exist on both sides for the 10 Theorem Q classes and 5 Prop 5 classes. Right witnesses are at t = c of the line (e.g. (26, cap 11 > H 10) for (11;7,2⁴)); left witnesses at t = 2q.

## 7. Bottom line

- **Lemma F (MINOR):** a correct, useful finite criterion for (6.3).
- **Theorem F (MINOR):** correct. Fix the parity sentence (T2), the G_1/G_2 nefness line (T3), and the overstated "slack O(1)" and "decided" phrases.
- **Proposition FAM (MINOR):** a genuine infinite family with no staircase. Write out the E_R induction.
- **(C)+(D) (MINOR):** correct.
- **Conjecture T** remains open, as the agent says. Theorem F decides nothing when κ+ = 1/4p or κ− = −1/4p.
