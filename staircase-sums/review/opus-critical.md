# Second-referee report: Theorem F(iii) right side, the reduction lemma with Theorem H / Proposition CB, and Haase–Schicho

> Repo note: second referee of three critical-path steps flagged by review/opus-chain-audit.md. Fixes applied in place in PROOF_rational.md (§3g Theorem F(iii), §3f reduction lemma and Theorem H step 6, §3f/§3i Haase–Schicho citation). Scripts are in scripts/experiments/conj123/audit/ (flip_ref.py, redlemma_check.py), logs in results/audit/. The Haase–Schicho PDF the referee read (arXiv:math/0406224) is not in the repo.

Referee: independent Claude (Opus) instance, 2026-12-15.

**What I read.**
- PROOF_rational.md: §1–§3c, §3f, §3g, §3h and §3i. PROOF_T.md was not needed beyond §3h.
- opus-chain-audit.md, opus-fibre.md, frame.py and flipcheck.py.
- [CG1]: Thm 1.2, Thm 2.1, Thm A.1, Cor. A.3, Thm A.5.
- Haase–Schicho (arXiv:math/0406224v3), §1 and §3.

**My code.** It is in this folder and imports nothing from the repo. Everything is exact (Fractions and integers).

| Item | Verdict |
|---|---|
| 1. Theorem F(iii), right side (flip certificate) | **ACCEPT** (MINOR presentation fixes F1–F6 below) |
| 2. Reduction lemma before Theorem H; Theorem H; Proposition CB | **ACCEPT** (MINOR: the sketch's wording is slightly wrong but the idea is right; complete proof below) |
| 3. Haase–Schicho in Theorem C | **ACCEPT** (MINOR: citation details) |

I found no gap of substance. Where the text is a sketch, the full argument is written out below.

---

## Item 1. Theorem F(iii), right side

### 1.1 Set-up

**The vectors.** z = a0 + s with s > 0 rational and small, and λ = 1/2q + μ.
- V(z, λ) = (λb; λb_i, head(z), tail(z)).
- W = (b; b_i, 2q·w(a0)).
- A = (b; b_i, 0, …).
- B_cls = (0; 0, B_+), where head(z) = w(a0) + s·B_+ exactly (Lemma H).

**Decomposition and frame.** On the head coordinates, V = W/2q + μA + s·B_cls. Φ is linear, so

U := Φ(head V) = F/2q + μ·PA + s·PB.

Put β := U·E_{i1} and φ := U·F = U·L − β. Then U·F = V·W = 4pqλ − 2q⟨head(z), w(a0)⟩ = 4pqμ.

**The rows.** The row classes are Φ⁻¹(E_i), Φ⁻¹(F − E_i) (i ≠ i1) and W − E_tail.
- Each is exceptional: images of E_i, L − E_{i1} − E_i and L − E_{i1} − E_tail under Cremona moves (KK Lemma 2.16).
- Their pairings with V are x_i := U·E_i, φ − x_i and φ − qs.

I checked each table entry, including (4pq, −q) for the tail row on the right.

### 1.2 Complete proof of (iii), right side

Assume κ := κ+ > 1/4p. Put μ = κs, so φ = 4pqκs.

**Step 0 (all rows hold at μ = κs).**
- c_μ ≥ 0 for every row. A ∈ C̄ by Traynor, so c_μ = A·(row class) ≥ 0. Lemma T2(a) gives 0 ≤ PA_i ≤ 4pq independently.
- A row with c_μ = 0 has c_s ≥ 0. Otherwise E·V(z, λ) = c_s·s < 0 for every λ. But V(z, λ) ∈ C̄ once λ > c_X(z), by Lemma F's (a)⇒(b) applied to E(1, z) ↪ λX.
- A row with c_μ > 0 has c_μκs + c_s·s ≥ 0, by the definition of κ.

Hence 0 ≤ x_i ≤ φ for every head index i ≠ i1, and qs ≤ φ.

**Step 1 (the tail entry).** Part (ii) gives κ ≤ 1/2p. Its proof: c_X(z)/z is non-increasing and c_X(a0) = 1/2q, so c_X(a0 + s) ≤ 1/2q + s/2p; combine with (i). Hence φ ≤ 2qs, i.e. qs ≥ φ/2. With Step 0, qs ∈ [φ/2, φ].

**Step 2 (the tail and its enlargement).**
- The tail is exactly WE(R, qs), where R = the last head entry = 1/q + c_R·s with c_R constant on (0, s_1).
  - This holds on both parities of m: when (−1)^m = 1, R = r_m(z); otherwise R = r_m(z) − qs.
  - So tail = (qs)^{n_t} ⧺ WE(qs, r′), with n_t = ⌊R/qs⌋, r′ = R − n_t·qs ∈ [0, qs), and Σ tail² = R·qs.
- Define the enlarged vector V_enl := (λb; λb_i, head(z), (qs)^n), with n = n_t + 1, or n_t + 2 if that is needed to make the number of entries > φ/2 even. This parity choice only matters when qs > φ/2.
- The comparison V_enl versus V is used only through packings (Step 6). There:
  - one of the n balls B(qs) is replaced by the open balls of WE(qs, r′), which embed in int E(qs, r′) ⊂ int B(qs) (Traynor; the "only if" of [CG1] Thm 2.1);
  - any surplus ball B(qs) is discarded.
  So a packing for V_enl gives a packing for V.

**Step 3 (flips).**
- *The reflection.* Let C = L − E_{i1} − E_a − E_b, with C² = −2 and c_1(C) = 0. Write v = (β + φ; β, …, a, …, b, …). Then v·C = φ − a − b, and R_C(v) = v + (v·C)C has:
  - d′ = β + 2φ − a − b;
  - β′ = β + φ − a − b;
  - a′ = φ − b and b′ = φ − a.
  So d′ − β′ = φ: φ is fixed. This confirms the stated action.
- *Pairing.* Apply this to disjoint pairs of entries > φ/2 ("bigs"). Each flip turns two entries in (φ/2, φ] into two entries in [0, φ/2), and lowers β by (a − φ/2) + (b − φ/2).
- *Odd case.* Suppose the number of bigs is odd. Then the tail entries are not big, since otherwise n fixes the parity. By Step 1 this means qs = φ/2, i.e. κ = 1/2p. Flip the last big a with a tail entry φ/2: (a, φ/2) ↦ (φ/2, φ − a), and β drops by a − φ/2.
- *Total drop.* In all cases it is exactly Δ := Σ_{bigs e} (e − φ/2).

**Step 4 (the O(s) bookkeeping, written out).**
- *Constants.* Let c_β := κ·PA_{i1} + PB_{i1}, so β_0 = 1/2q + c_β·s exactly.
- *Bound on the drop.* Head bigs contribute at most (N − 1)·φ/2. The tail contributes n(qs − φ/2) = n·qs·(1 − 2pκ), which is ≥ 0. Here n ≤ R/qs + 2, so n·qs ≤ R + 2qs ≤ 1/q + (|c_R| + 2q)s.
- *Final β.* Therefore

  β_f ≥ (4pκ − 1)/2q − K·s,  K := −c_β + 2(N − 1)pqκ + (|c_R| + 2q)(1 − 2pκ).
- *Square, before enlargement.* The head square is exact:

  U² = λ²·vol − |head(z)|² = 4pqλ² − (a0 + s − Rqs) = 4pμ + 4pqμ² − s + Rqs.
- *Square, after enlargement.* Using n·q²s² ≤ Rqs + 2q²s²,

  U_enl² = U² − n·q²s² ≥ s(4pκ − 1) + s²(4pqκ² − 2q²).
- *Threshold.* Let g := (4pκ − 1)/2q > 0. Then β_f > φ/2 = 2pqκs and U_enl² ≥ 0 hold for all

  0 < s < s_0 := min( g/(max(K, 0) + 2pqκ), g/q ),

  and also s < s_1 (head affine).
- *Uniformity.* K depends only on the class: N, PA_{i1}, PB_{i1}, c_R and κ. It does not depend on s, and it does not depend on the tail length n_t ~ 1/(q²s). This uniformity is what Step 7 needs.
- *The mechanism.* The tail flips cost O(1) in total: about R(1 − 2pκ) ≈ (1 − 2pκ)/q. That is exactly why the threshold is κ = 1/4p.

**Step 5 (reduced, non-negative, square ≥ 0 ⇒ C̄).** After the flips, every entry other than β_f lies in [0, φ/2], and β_f > φ/2. So the vector v_f = (β_f + φ; β_f, …) is non-negative, β_f is its largest entry, and d − m_1 − m_2 − m_3 ≥ φ − φ/2 − φ/2 = 0: it is reduced.

For any reduced v (sorted m_1 ≥ … ≥ m_k ≥ 0, d ≥ m_1 + m_2 + m_3):

v = Σ_{j≥1} (m_j − m_{j+1})·G_j + (d − m_1 − m_2 − m_3)·L,

with G_1 = L − E_1, G_2 = 2L − E_1 − E_2 and G_j = 3L − E_1 − … − E_j for j ≥ 3. I verified the telescoping: the E_j-coefficient is m_j, and the L-coefficient is (m_1 − m_2) + 2(m_2 − m_3) + 3m_3 + (d − m_1 − m_2 − m_3) = d. All coefficients are ≥ 0.

Now take an exceptional class E ∈ E_K (KK's sense), E = aL − Σa_iE_i.
- *Case E = E_i.* Then v·E_i = m_i ≥ 0.
- *Case E ≠ E_i.* Positivity of intersections with the E_i and with the line give a_i = E·E_i ≥ 0 and a ≥ 1 (a = 0 is incompatible with c_1 = 1 and a_i ≥ 0). Then, term by term:
  - L·E = a ≥ 0;
  - for j ≥ 3, G_j·E = 3a − Σ_{i≤j} a_i ≥ 3a − Σa_i = c_1(E) = 1, using a_i ≥ 0;
  - G_1 = L − E_1 and G_2 = (L − E_1) + (L − E_2) are nef, because L − E_i is nef (KK Lemma 2.15 / 3.10).

So v·E ≥ 0 for all E. With d ≥ 0 and v² ≥ 0, v ∈ C̄ as C̄ is defined in §3g. This uses a_i ≥ 0 for E ≠ E_i, so "exceptional class" must mean E_K, not merely E² = −1 and c_1 = 1 (F5).

**Step 6 (upper bound on c_X; closedness and limits).**
- *Back to V_enl.* C̄ is invariant under the reflections (they permute E_K, preserve the square, and keep d ≥ 0, since d′ = v·(2L − E_i − E_j − E_k) = v·(L − E_j − E_k) + v·(L − E_i) ≥ 0). So V_enl = (Φ ⊕ id)⁻¹ ∘ flips⁻¹(v_f) ∈ C̄.
- *Open cone.* Every entry of V_enl is strictly positive. So for each ε > 0, v_ε := V_enl + ε·d·L satisfies:
  - v_ε² > 0;
  - v_ε·E_i = m_i > 0;
  - v_ε·E ≥ εda > 0 for every other E ∈ E_K.

  Hence v_ε is in the open cone C_K, and no coordinate needs deleting.
- *Packing.* By KK §6 fact (1) and blowing down, as in Lemma F (b)⇒(a), the closed balls B(λb_i), B(head_j) and n × B(qs) pack into int B((1 + ε)λb). By Step 2, so do ⊔ int B(λb_i) ⊔ int B(w(z)).
- *ECH capacities.* Monotonicity, plus linearity of c_k(B(r)) in r with ε → 0, give c_k(⊔B(w(z)) ⊔ ⊔B(λb_i)) ≤ c_k(B(λb)) for every k.
- *Conclusion.* [CG1] Thm A.5 gives c_k(E(1, z)) = c_k(⊔B(w(z))). The Disjoint Union axiom with Cor. A.3 (X := E(1, z), and the weights of λX) gives c_k(E(1, z)) ≤ c_k(λX) for all k. Then CGHMP (2.10), i.e. [CG1] Thm 1.2, gives c_X(z) ≤ λ = 1/2q + κs.

Every limit here is taken for fixed k, with the inequality closed. So working in C̄ rather than the open cone costs nothing, and λ itself, not only λ + ε, is admissible. With (i), c_X(a0 + s) = 1/2q + κs for rational s ∈ (0, s_0).

**Step 7 (rational z, then continuity).** c_X is non-decreasing and c_X(z)/z is non-increasing, so 0 ≤ c_X(z′) − c_X(z) ≤ c_X(z)(z′/z − 1) for z < z′. Hence c_X is continuous. Both sides of the identity are continuous in s, and s_0 does not depend on s or on rationality (Step 4). So the identity holds on all of (0, s_0). This is legitimate. ∎

**Left side.** It is not on the critical path: §3i item 5 replaces it with T(2) (κ− = 0), F(i) and monotonicity. I checked that this bypass is valid and non-circular (T(2) uses only F(i), F(ii) and monotonicity).

The left-side certificate also works (φ = 2qs(1 + 2pκ), β_f ≥ (1 + 4pκ)/2q − K_L·s, U_enl² ≥ s(1 + 4pκ) − 2q²s²; constants in flip_ref.py), and my code checks it.

### 1.3 Issues (all MINOR, presentation only)

- **F1.** Step 1 of the text asserts qs ∈ [φ/2, φ] without saying why. qs ≤ φ is the tail row. qs ≥ φ/2 is κ+ ≤ 1/2p, i.e. part (ii), which needs c_X(a0) = 1/2q. Say so. The odd case depends on it.
- **F2.** "this happens exactly when κ+ = 1/2p" should read "this can only happen when κ+ = 1/2p". When κ+ = 1/2p, the number of head bigs may be even. My run has 286 abstract classes with κ+ = 1/2p, and many never use the odd pairing, e.g. (14; 6,6,6,2,1,1,1,1) with p = 5, q = 4. The clause "i.e. in every class settled by Proposition 5(b)" should be dropped or softened likewise.
- **F3.** Step 2 should say which ball is replaced and that the comparison is used through packings (Step 6 above). C̄-membership of the true V is never needed.
- **F4.** "β_f ≥ (4pκ − 1)/2q − O(s)" and "square s(4pκ − 1) + O(s²)" are correct. Replace them with the explicit K and s_0 of Step 4 and say that s_0 is independent of the tail length n_t ~ 1/(q²s). That independence is the non-obvious point, and it is what makes "rational z, then continuity" valid.
- **F5.** In step 4 of the text, "G_k·E ≥ 3d_E − Σa_i = 1" silently uses a_i ≥ 0. State that exceptional means E_K (KK), so E ≠ E_i has a ≥ 1 and a_i ≥ 0.
- **F6.** In step 5 of the text, note that V_enl has only positive entries, so V_enl + εdL is in the open cone C_K directly. Lemma F's (b)⇒(a) argument, as written, implicitly needs this; for vectors with zero entries one must first delete those coordinates.

### 1.4 Computation (flip_ref.py, flip_ref_20.log)

**Classes.** I enumerated every abstract residual class (b; b_1 ≥ … ≥ b_n ≥ 1) with q ≥ 2, coprime p > q, per = 2(p + q) ≤ 20 and vol = 4pq, plus six members of (p + 2q; p, q⁴) up to (26; 16, 5⁴). For each:
- I checked A ∈ C̄ (A reduces to a reduced non-negative vector);
- I Cremona-reduced W and kept the 323 classes with W ~ F.

The a0 values covered include m = 1 and m = 2 (5/3, 11/3).

**Per class:**
- rows built from my own reduction;
- checked c_μ ≥ 0 everywhere and c_s ≥ 0 when c_μ = 0;
- κ+ ∈ [1/4p, 1/2p] and κ− ∈ [−1/4p, 0].

Results: κ+ > 1/4p in 323/323, κ− = 0 in 323/323, and κ+ = 1/2p in 286.

**Per side and per s** (s ∈ {1/1009, 3/10007, 1/4003, and two values below the explicit s_0}): 3230 certificates. In each I:
- built V(z, λ) exactly from w(z);
- checked that the head is w(a0) + sB exactly, that the tail equals WE(R, qs) with R = the last head entry, and Σ tail² = Rqs;
- checked U = F/2q + μPA + sPB exactly, φ = 4pqκs (right side) or 2qs(1 + 2pκ) (left side), x_i ∈ [0, φ] and qs ∈ [φ/2, φ];
- enlarged the tail and performed every flip as an actual reflection, asserting the formula (a, b) ↦ (φ − b, φ − a), β ↦ β + φ − a − b at each flip;
- checked the final vector is reduced, non-negative, with square ≥ 0 and β_f > φ/2;
- checked β_f and the square against the explicit lower bounds of Step 4, and asserted that the certificate holds whenever s < s_0.

The odd pairing occurred 525 times. **0 failures.** The only non-certificate was (26; 16, 5⁴) at s = 1/1009, which exceeds its s_0 = 1/13095, as Step 4 predicts.

**Cross-check.** I also ran an independent standard Cremona packing test on the true vector V(z, λ), which passes, and on V(z, λ − s²/1000), which fails. Both hold in all 3230 cases. Runtime: 29 s.

---

## Item 2. The reduction lemma; its use in Theorem H and Proposition CB

### 2.1 Statement and complete proof

**Lemma.** Let Σ be a smooth complete fan in R² containing the rays (0, ±1). Then:
- Y_Σ is obtained from some F_a (a ≥ 0) by a sequence of blow-ups at torus-fixed points.
- The projection π(x, y) = x induces a toric P¹-fibration Y_Σ → P¹, which is the composite of the blow-downs and the ruling of F_a.
- In particular the fibre class of Y_Σ is the pull-back of that of F_a.

*Proof.*
1. **Sides.** Rays other than (0, ±1) lie in the open right half-plane (the right side) or the open left half-plane (the left side).
   - Each side contains at least one ray. Otherwise cone((0, −1), (0, 1)) would have to be a cone of the fan, and it is not strictly convex.
   - List the right side counter-clockwise: v_0 = (0, −1), v_1, …, v_k, v_{k+1} = (0, 1), with k ≥ 1 and det(v_{i−1}, v_i) = 1 (smoothness).
   - Write x_i ≥ 1 for the first coordinate of v_i (1 ≤ i ≤ k), with x_0 = x_{k+1} = 0.
2. **The relation.** Since det(v_i, v_{i+1}) = det(v_i, −v_{i−1}) = 1, the vector v_{i−1} + v_{i+1} is parallel to the primitive vector v_i. So v_{i−1} + v_{i+1} = b_i·v_i with b_i ∈ Z, and D_i² = −b_i. Taking first coordinates gives

   x_{i−1} + x_{i+1} = b_i·x_i  (1 ≤ i ≤ k).
3. **One ray (edge case).** If k = 1, then det((0, −1), v_1) = x_1 = 1, so v_1 = (1, c). Nothing is blown down on that side.
4. **k ≥ 2: finding a (−1)-curve.** Let M = max_{1≤i≤k} x_i, and let j be the **last** index in {1, …, k} with x_j = M.
   - Then x_{j+1} < M: either j + 1 = k + 1 and x_{k+1} = 0, or x_{j+1} < M by the choice of j.
   - Hence b_j·M = x_{j−1} + x_{j+1} < 2M, so b_j ≤ 1.
   - Also x_{j−1} + x_{j+1} > 0. If j ≥ 2 then x_{j−1} ≥ 1; if j = 1 then j + 1 ≤ k because k ≥ 2, so x_{j+1} ≥ 1.
   - So b_j = 1, i.e. v_j = v_{j−1} + v_{j+1}, and D_j is a torus-invariant (−1)-curve.
   - This is the sketch's "end of a maximal run". An arbitrary ray of maximal first coordinate can have b = 2: in the half-fan (0,−1), (1,0), (1,1), (1,2), (0,1), the middle ray has b = 2.
5. **All b_i = 2 on a side.** This is impossible for k ≥ 2. The x_i would then form an arithmetic progression with x_0 = x_{k+1} = 0, which forces x ≡ 0.
6. **Blowing down.** Delete v_j.
   - The new cone cone(v_{j−1}, v_{j+1}) has det(v_{j−1}, v_{j+1}) = det(v_{j−1}, b_jv_j − v_{j−1}) = b_j = 1. So it is smooth and strictly convex, and the new fan is smooth and complete.
   - This is the inverse of the toric blow-up of the fixed point of that cone.
   - The deleted ray has x_j ≥ 1, so (0, ±1) survive, and π still maps cones into cones.
   - The left side is the same with x replaced by −x (mirror).
7. **Termination.** The number of rays drops by one each time. So after finitely many steps both sides have exactly one ray: (1, c) and (−1, c′).
8. **Normal form.** The shear (x, y) ↦ (x, y − cx) fixes (0, ±1) and π, and gives (1, 0), (0, 1), (−1, a′), (0, −1) with a′ = c + c′. If a′ < 0, apply the reflection y ↦ −y, which swaps (0, 1) and (0, −1) and also commutes with π. The result is the standard fan of F_a with a = |a′|.
9. **The fibration.** All maps commute with π. So the fibration of Y by π is the pull-back of the ruling of F_a, and every blown-up point lies on a fibre. ∎

**Consequences used by Proposition CB.**
- With S the pull-back of the (−a)-section D_{(0,1)} (its neighbours sum to a·(0, 1)), F the fibre, and E_i the total transforms of the successive exceptional curves, Pic Y = ZS ⊕ ZF ⊕ ⊕ZE_i, with the stated intersection form.
- K_Y = π*K_{F_a} + ΣE_i = −2S − (a + 2)F + ΣE_i.
- F − E_i is effective: the fibre through the blown-up point has multiplicity ≥ 1 there.

**Checks.**
- redlemma_check.py enumerates all 2413 smooth half-fans with k ≤ 8 and coordinates ≤ 9.
- It runs the rule "last index of maximal x; assert b_j = 1; delete".
- Every half-fan reduces to a single ray (1, c), in 14976 blow-downs, with no assertion failure.

### 2.2 Theorem H and Proposition CB (main line)

**Theorem H, step by step.**
- *Step 1.* A smooth common refinement containing (0, ±1) exists (refine, add (0, ±1), resolve). The lemma applies.
- *Step 2.*
  - w·F = Σ_{x(ρ)>0} x(ρ)·len_ρ(Ω) is the total vertical extent of one boundary chain, i.e. the height, which is 2. This holds with either the inner or the outer normal convention.
  - w² = 2Area = 4p and −K·w = B = 2p + 2.
  - 0 ≤ β_i = w·E_i ≤ w·F = 2, because w is nef and E_i, F − E_i are effective.
  - So w = 2S + kF − Σβ_iE_i.
- *Step 3.* χ is used only as the Riemann–Roch polynomial. Pick gives χ(D_Λ) = |Λ ∩ Z²|, also for segments and points (D² = 0, −K·D = 2·len). No vanishing theorem is used, correctly.
- *Step 4.* Lemma F gives cap_X(t) = max{|Λ ∩ Z²| : ℓ_Ω(Λ) ≤ t}. This is ≤ max_{L≤t} H_p(L) = H_p(t), by Proposition CB and monotonicity of H_p.
- *Steps 5–6.*
  - (R): Λ = Ω has 3p + 2 points and ℓ = 4p.
  - (Lt): for p ≥ 2, the last index with N_k(p) = 1 is k = 1, and c_1 ≤ 2 = 2q·1 is the hypothesis of Proposition 5(a) with m = 1.

**Proposition CB.** I re-derived all of it.
- *Step 1.* w² = −4a + 4k − n_1 − 4n_2 and −K·w = −2a + 2k + 4 − n_1 − 2n_2. Hence n_1 = 4 and k = p + 1 + a + n_2.
- *Steps 2–6.* A·w and χ(A) are correct; the per-coordinate maxima 0, x(x+1)/2, ⌊x²/4⌋/2 hold for all x ∈ Z (negative x included); ε = 1/2 unless x and L are both even; the bracket collapses to (x + 1)(L − px) + x; both identities with P_ℓ(x) − [L even]⌈x/2⌉ hold.
- *Lemma W1.* The increments ℓ + 1 − pk − [L even][k odd] strictly decrease (p ≥ 2), so the maximum over k ∈ Z is at M. Also D − δ = ⌈M/2⌉ for L even, in both parities of M.

**End-to-end check** (redlemma_check.py).
- 60 random width-2 lattice polygons Ω with B = 2p + 2 and 2Area = 4p (p = 2…10).
- 300 random lattice polygons Λ each (segments and points included).
- ℓ_Ω(Λ) computed from the edge formula, and the lattice points counted directly.
- 18000 tests, **0 violations** of |Λ ∩ Z²| ≤ H_p(ℓ_Ω(Λ)), 2800 equalities.

### 2.3 Issues (MINOR)

- **R1.** The sketch says "take a ray u_i with maximal first coordinate … b_i ∈ {1, 2}, and b_i = 1 at the end of a maximal run". The ray to blow down is the end of the run, not an arbitrary maximiser (see the example in step 4). Replace the sketch with the proof in 2.1: take the last index of maximal |x|.
- **R2.** State the left side as the mirror case, the k = 1 case, and the normalisation to F_a with a ≥ 0 by a shear and possibly y ↦ −y.
- **R3.** Add that the blow-downs commute with π. This is what makes F on Y the pull-back fibre class, and what makes E_i "points in fibres" in Proposition CB.
- **R4.** (Lt) wording: "a primitive lattice segment orthogonal to the width direction" means a segment parallel to the lines y = const, e.g. [(0,0), (1,0)]. Its Ω-length is h_Ω(0,1) + h_Ω(0,−1) = 2. A vertical segment would give the horizontal width instead.

---

## Item 3. Haase–Schicho

**Source.**
- The paper is C. Haase and J. Schicho, "Lattice polygons and the number 2i + 7", **arXiv:math/0406224** (v3, 5 Mar 2007, "to appear in the American Mathematical Monthly"); Amer. Math. Monthly 116 (2009) 151–165.
- **arXiv:0711.4393 is a different paper**: Haase–Nill–Paffenholz–Santos, "Lattice points in Minkowski sums".
- I read v3 (extracted text in dl_hs/). I could not see the printed Monthly version, so the lemma number there is unverified.

**The lemma (v3, §3.1, p. 14), verbatim:** "Lemma 11. Let b(1) denote the number of lattice points on the boundary of P(1). Then b ≤ b(1) + 9, with equality if and only if P is a multiple of ∆. This immediately shows that b ≤ b(1) + 9 ≤ i + 9 if P(1) is 2-dimensional."

§1 says the same: "Under the additional assumption that the interior points are not collinear, the inequality can be strengthened to b ≤ i + 9 (see the remark after Lemma 11)."

**Hypotheses.**
- The statement does not repeat it, but the proof needs P(1) to be 2-dimensional.
- It uses Lemma 10 (Q(−1) has integral vertices), which rests on Lemma 9, whose hypothesis is "P(1) is 2-dimensional".
- It also applies Poonen–Rodriguez-Villegas to the polygon v_k − v_k^(1), which requires Q = P(1) to be a genuine polygon.
- So the safe reading is: for P(1) 2-dimensional, b ≤ b(1) + 9 ≤ i + 9, with equality in the first inequality iff P ≅ kΔ.

**Theorem C uses exactly this.**
- *Non-collinear case.* Non-collinear interior points ⇒ P(1) is 2-dimensional ⇒ B ≤ B(P(1)) + 9 ≤ I + 9, since the boundary points of P(1) are interior points of P.
  - With B = 2I + 2 this gives I ≤ 7.
  - At I = 7 both inequalities are equalities, so P ≅ kΔ. But kΔ has I = (k−1)(k−2)/2 ≠ 7. (Equivalently, B = 3k = 2I + 2 would need k² − 6k + 4 = 0.)
  - So I ≤ 6, and 2Area = 4I ≤ 24, matching the enumeration bound.
- *Collinear case (width 2).* Lemma 11 is never applied there. That case goes through Lemma S and Theorem H. I checked Lemma S:
  - The ≥ 2 interior points of a convex P on a line are consecutive lattice points, so they can be placed at (1,0), (2,0).
  - A vertex with |v_y| ≥ 2 gives a triangle of area ≥ 1, hence, by Pick, a 4th lattice point.
  - That point is not v. It has positive weight on the interior points (1,0), (2,0), so it lies in int P. Its y ≠ 0, since the triangle meets y = 0 only in [(1,0), (2,0)].
  - So P ⊂ {|y| ≤ 1}. Since interior points exist, the lattice width is exactly 2.
  - The converse is immediate. I = p ≥ 2 makes Lemma S applicable, and I = 2 is always collinear.
- *Growth lemma.* The agent's enumeration (enum2.py) uses Haase–Schicho Lemma 8 (P ⊆ Q(−1) for Q = P(1)) only for 2-dimensional Q, which is within its hypotheses. The referee's strip enumeration uses no growth lemma.

**Issue (MINOR).**
- **H1.** Cite arXiv:math/0406224, "Lemma 11 and the remark following it", with the hypothesis "P(1) 2-dimensional" stated explicitly. The §3i dependency list may then mark Haase–Schicho as checked against the paper. The use in Theorem C is correct.

---

## Scripts and outputs (this folder)

- `flip_ref.py` → `flip_ref_20.log`: Item 1.
  - 323 classes with W ~ F (per ≤ 20 abstract, plus 6 members of (p + 2q; p, q⁴)).
  - 3230 exact certificates on both sides, with explicit s_0, plus the independent Cremona packing cross-check.
  - 0 failures. Run: `python3 -I flip_ref.py 20` (29 s).
- `redlemma_check.py` → `redlemma.log`: Item 2.
  - Every smooth half-fan with k ≤ 8 and coordinates ≤ 9 (2413) reduces by the b_j = 1 rule.
  - Theorem H inequality: 18000 random tests, 0 violations. Under 1 s.
- `dl_hs/`: the downloaded Haase–Schicho PDF and its extracted text. These are untrusted data and were only read.
