# Conjecture T: agent report, second run (2026-12-14 night)

> Repo note: the scripts named here are in scripts/experiments/residual/fibre/ (the referee's in fibre/ref/), with logs in results/residual/fibre/. Extracted literature texts (cg1/, lit/) and the generated class files (ext/) are not in the repo. All referee fixes are applied in PROOF_rational.md §3g.

Saved by the main session from the agent's final message. Not refereed. Labels: PROVED, CHECKED (exact integer/Fraction computation, scope stated), CONJECTURED. Notation as in REPORT_final.md.

## 0. Summary
- **(A) PROVED.** κ+ > 1/4p ⟺ some head index i ≠ i1 has Y_i ∉ [0, 4pq], with Y = PA + 4p·PB+. Left: κ− > −1/4p ⟺ some Z_i ∉ [−4pq, 0], with Z = PA − 4p·PB−. Also Z = Y − 4pq·G, G = Φ(E_last), an exceptional 2-section (G·F = 2).
- **(B) PROVED; CHECKED 127/127.** Σ_{i≠i1} Y_i(4pq − Y_i) = 4pq(4pq + 2p − 2q + 1) and Σ_{i≠i1} (−Z_i)(4pq + Z_i) = 4pq(4pq − 2p + 2q + 1).
- **(C) PROVED. Second-order flip lemma.** In the bad case κ+ = 1/4p, c_X(a0 + s) ≤ 1/2q + s/4p + νs² for small s, explicit ν. Left analogue c_X(a0 − σ) ≤ 1/2q − σ/4p + νσ².
- **(D) PROVED. Proposition T-L (lattice form of T).** U^±(t) = #{(m,n) ≥ 0 : 2qm + 2pn = t, pn > qm (+) or pn < qm (−)}, H_T^±(t) = ehr0(t) − U^±(t). If cap_X(t) > H_T^+(t) for some t ∈ N then κ+ > 1/4p; if cap_X(t) > H_T^−(t) for some t then κ− > −1/4p.
- Consequences of D (PROVED): Prop 5(b) (any n) ⇒ T_R; Prop 5(a) (any m) ⇒ T_L; lattice width 2q ⇒ T_L.
- **CHECKED:** lattice witnesses on both sides for all 127 classes with per ≤ 32 (exact lp.dp capacities, t ≤ 8pq).
- **CHECKED:** T for all primitive monotone q ≥ 2 classes with per ≤ 42, capacity-free (Lemma F + F-frame). per 34–42 adds 255 classes with (6.3) out of 5119; with the 127 at per ≤ 32, 382 in all. T holds for all 382, κ− = 0 for all, min(κ+ − 1/4p) = 1/2812.
- **CONJECTURED (open):** T in general, i.e. lattice witnesses Λ± for every residual Ω satisfying (6.3): lattice polygons Λ± with #Λ± > ehr0(ℓ_Ω(Λ±)) − U^±(ℓ_Ω(Λ±)). With Theorems F, 6 and 4 this would finish Conjecture 1.23 for rational convex toric domains.

## 1. The reformulation (A, B)
(A). A row (c_μ, c_s) beats the tangent exactly when c_μ + 4p·c_s < 0. The E_i row gives Y_i < 0; the F − E_i row gives Y_i > 4pq; rows with c_μ = 0 have c_s ≥ 0 and never beat the tangent. F·Y = 4pq since PB+·F = B+·W = 0; the tail row is exactly at the threshold. Left side with Z = PA − 4p·PB−: Z_i > 0 (E_i rows) or Z_i < −4pq (F − E_i rows), F·Z = −4pq. Since B+ + B− = q·E_last as classes, Z = Y − 4pq·G with G = Φ(E_last) exceptional and G·F = E_last·W = 2. With G_i ≥ 0: both sides bad simultaneously ⇒ every i ≠ i1 has (G_i = 0, Y_i = 0), or G_i = 1, or (G_i = 2, Y_i = 4pq).
(B). R(s) = tail pair length (R = 1/q + R′s), h′ = head derivative. From |head|² = z − R|ε|: ⟨w0, h′+⟩ = 0, ⟨w0, h′−⟩ = 1, |h′±|² = −qR′±. From Σw = z + 1 − 1/Q: Σh′+ = 1 − q − R′+. Hence Y² = 4pq + 16p²qR′ and c_1(Y) = 4pq + 2q − 2p + 4pR′. In the F-frame Y² = 4pq(2Y_0 − 4pq) − ΣY_i², c_1(Y) = 2Y_0 + 4pq − ΣY_i; eliminating Y_0, R′ cancels, giving the identity. Left identity: same computation. The crude bound is not enough (each term ≤ 4p²q², so the bad case only needs ≥ 5 interior coordinates).

## 2. Second-order flip lemma (C, PROVED)
Bad right case: all Y_i ∈ [0, 4pq]. Take μ = s/4p + νs².
1. Head entries x_i = sY_i/4p + νs²·PA_i ∈ [0, φ], φ = qs + 4pqνs² (uses 0 ≤ PA_i ≤ 4pq).
2. Tail entries qs ∈ (φ/2, φ].
3. Enlarge the tail as in Theorem F and flip all big entries in pairs: β_f ≥ s(2pν/q − C) − O(νs²), C = C_1 + |R′|/2 + 3q/2 + Nq explicit; so β_f ≥ φ/2 once ν is large.
4. U_head² = s + 4pνs² + qs²/4p + qR′s² + O(s³); the enlarged tail contributes ≤ s + qR′s² + 3q²s²; so U_enl² ≥ s²(4pν + q/4p − 3q²) > 0.
5. The final vector is reduced and non-negative, hence in C̄, and c_X(a0 + s) ≤ λ_T(s) + νs².
Left case identical (φ = qσ + 4pqνσ², x_i = −σZ_i/4p + νσ²PA_i).
Heuristic remark: in the bad case the problem is genuinely second order, with data depending on the deep tail r′ = R − ⌊R/qs⌋qs (a sawtooth in 1/s), which is where a staircase could live; T must use residual structure.

## 3. Proposition T-L (D, PROVED)
Lemma Q1 for any line, including the tangent λ_T = (p + qz)/4pq: as z → a0±, #{(m,n) : m + nz ≤ t·λ_T(z)} → ehr0(t) − U^±(t) = H_T^±(t) (a boundary point stays in on the right iff n ≤ t/4p, i.e. pn ≤ qm; on the left iff pn ≥ qm).
Right half: suppose cap_X(t) > H_T^+(t), k = cap_X(t) − 1, so c_k(X) ≤ t. By (6.3) and continuity N_k(a0) = t/2q. For small s > 0, N_k(z) = m″ + n″z > t·λ_T(z), hence n″ > t/4p. So c_X(a0 + s) ≥ N_k/t = 1/2q + (n″/t)s with n″/t > 1/4p, contradicting (C). Left half the same. Prop 5(b) at value n·a0 gives cap_X(2pn) = ehr0(2pn) > H_T^+(2pn) ((0,n) is a hypotenuse point with pn > qm); Prop 5(a) analogously with (m,0). The converse is not proved (not needed).
Witness statistics (tlattice.py, 127/127): right — smallest witness at value v = a0 in 102 classes (Prop 5(b), n = 1); otherwise v − a0 ∈ {3, 7/3, 4, 9/2, 10/3, 5, 6, 13/3}. Left — values 1 (100), 2 (10), 3 (10), 4 (6), 5 (1, (17;8,4,4,4,1)). No universal witness shape. Lattice width 2q (100 of 127) gives T_L; a Prop-CB-type Riemann–Roch on the 2q-fibred toric surface looks like the route to T_R there.

## 4. Literature (all opened as arXiv PDFs; texts in cg1/, lit/)
- [CG1] Cristofaro-Gardiner, JDG 112 (2019), arXiv:1409.4378: Thm 1.2 (int-to-int sharpness); Thm 2.1 (embedding ⟺ open-ball packing; "only if" by Traynor); Thm A.1 (= CGHMP (2.7)); Thm A.5 = Choi–CG–Frenkel–Hutchings–Ramos [J. Topol. 7 (2014)] Thm 1.4: c_k(concave X_Ω) = c_k(⊔B(a_i)); its introduction states ECH capacities are sharp for ball packings of a ball, citing McDuff, JDG 88 (2011) (not opened).
- Karshon–Kessler, arXiv:1407.5312: Def 1.2 (reduced vectors); Thm 1.9 (reduced, positive entries, λ² − Σδ² > 0 ⇒ blowup form, k ≥ 3); Lemma 2.12 / Def 2.13 (exceptional ⟺ c_1 = 1, E² = −1, GW ≠ 0 ⟺ represented by a −1 sphere for every blowup form); Lemma 2.15 (GW(L), GW(E_i), GW(L − E_i), … nonzero: positivity d_E ≥ 0, a_i ≥ 0); Lemma 2.16 and proof (Cremona transformation induced by a diffeomorphism (Wall): preserves blowup forms and exceptional classes); 2.17 (reduction algorithm); Lemma 3.10 (reduced with positive entries ⇒ ⟨Ω, E⟩ ≥ δ_k > 0 for every exceptional E); §6 facts (1), (2) attributed to Li–Li (Asian J. Math. 6 (2002)) and Li–Liu (JDG 58 (2001)) as explained in McDuff–Schlenk §1.2; Remark 6.1: those papers assume the standard canonical class; notions agree by Li–Liu Lemma 3.5 part 2.
- McDuff–Schlenk, Annals 175 (2012), arXiv:0912.0532: Def 1.2.1 (E_M); C_K = {α² > 0, α(E) > 0 ∀E}; Thm 1.2.2 (McDuff): closed E(1,a) embeds in the interior of B(μ) iff μℓ − Σw_i e_i ∈ C_K (open cone); Cor 1.2.3: c(a) = sup(√a, μ_E(a)).
- Fine print (PROVED by the agent): upper bounds — for v ∈ C̄ with positive entries, v_n = (v_0(1 + 1/n); v) ∈ C_K; KK §6 (1) + blowing down gives packings; ECH monotonicity, n → ∞, disjoint-union formula, [CG1] Thm A.5, A.1, 1.2 give int E(1,z) ↪ int(λX). Lower bounds — [CG1] Thm 2.1, blow up slightly shrunk closed balls inside int B (a line survives, giving a blowup form), KK Lemma 2.12(c), limit: V·E ≥ 0. Neither direction needs a closure version of the packing theorem.

## 5. Files
tdata.py (asserts A, B, Z = Y − 4pqG, Y-box ⟺ κ+ on 127 classes); tcheck.py (capacity-free T check; ext/t34.jsonl, ext/t36_42.jsonl, ext/t36_42.log); ext/ (classes34–42.json from census30/classes_ext.py; per 42 peaked at 3.1 GB RSS; enum.log); tlattice.py, tlattice.log (smallest lattice witnesses, exact lp.dp, 127/127); lit/kk.txt, lit/ms.txt, cg1/cg1.txt.

## 6. Suggested next steps
1. T_R for lattice width 2q (100 of 127 classes; T_L already holds there): strip of height 2q, D_Ω·F = 2q, a Prop-CB-style Riemann–Roch witness at t = 2p or t = 2(qk0 + p).
2. Non-width-2q polygons: a Haase–Schicho-type bound showing residual polygons of lattice width > 2q satisfying (6.3) are rare (27 of 127 in the census).
3. Lift Prop FAM's Euclidean recursion to general W (every reduction seen uses ≤ 11 moves at per ≤ 42).
