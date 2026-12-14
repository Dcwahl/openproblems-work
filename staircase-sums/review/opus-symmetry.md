# Referee report: the symmetry lambda_- = -lambda_+ for a + 1/a = r

*Claude (Opus) referee of the current versions of symmetry/*.md. Verdict MINOR; Issues 1-5 are addressed in PROOF.md Step 7 and the file headers. File names have changed since: A3_v2.md -> selfsimilarity.md; REPORT3.md -> coboundary.md (earlier version); REPORT4.md -> coboundary.md; report1_full.txt -> framework.md.*


*Referee: Claude (Opus), an AI model, acting as an independent sceptical referee, 2026-12-14. Not checked by a person.*

**Documents refereed** (all in `symmetry/`):
- `report1_full.txt`
- `A3_v2_neon.md`
- `REPORT4_neon.md`
- `BRIDGE_neon.md`

**Reference.** `PROOF.md`, Steps 0-6. The repo was not edited.

## Verdict: MINOR

**TL;DR.**
- The chain BRIDGE + A3_v2 + REPORT4 proves that lambda_- = -lambda_+, and hence c_- = -c_+, for every non-integer r = p/q > 2 with D = p^2 - 4q^2 non-square.
- I found no mathematical error on the critical path. I checked every step of that path by hand. Two items have computational support only for representative r:
  - the exact-arithmetic identity A_P(y) = A_R4(y), checked for 82 r;
  - the trace formula, checked for all 349 table r.
- The computer checks agree with every claim I tested:
  - **Characteristic-polynomial symmetry.** det(xI - A_P(y)) = det(xI - A_P(1/y)) holds for all 349 table r and for 13 further r with q up to 30.
  - **Controls.** The same test correctly fails on two one-sided contrast sums and passes on a Galois pair.
  - **The bridge.** PROOF.md's A_P(y) equals REPORT4's A(y) exactly, entry by entry as Laurent polynomials, in 82 cases.
- The issues are editorial and structural:
  - stale cross-references;
  - a "D squarefree" hypothesis that is never used;
  - lemmas outside the critical path that are labelled as if they were on it;
  - two places where a shorter argument is available.
- None of them affects correctness.
- I recommend MINOR rather than ACCEPT for three reasons:
  - the fixes below should be made before this goes into PROOF.md;
  - REPORT4's jump-chain formalism is long and non-standard;
  - so far only AI referees have read it.

---

## 1. The critical path, as I reconstructed it

Notation: eps0 is the fundamental totally positive unit < 1 of O = Z + Z delta. L_R is the Rauzy period of A3_v2 Theorem 4.1.

1. **PROOF.md Steps 0-4 and 6** (already refereed). For *any* admissible pair (n0, L), max_{n<=N} S(n) = (lambda_+^P / log rho_P) log N + O(1), and likewise for the min.
   - The ratio c_+ = lambda_+^P / log rho_P is intrinsic: it equals lim max_{n<=N} S(n) / log N. So it does not depend on which admissible (n0, L) is used.
2. **A3_v2, Theorems 2.2, 3.4 and 4.1.**
   - Additive right Rauzy induction returns at level L_R to I_{L_R} = [0, eps0).
   - The rescaled induced map there is R_delta.
   - The rescaled excursion sums equal F pointwise.
   - Hence (n0, L) = (0, L_R) is admissible in PROOF.md's Steps 1-3, with s periodic at once (P = 1).
3. **BRIDGE Lemma 7.3(3).** For that choice, A_P(y) = A_R4(y). Here A_R4(y) is the W-weighted first-return matrix of report1 Lemma 2.3 and REPORT4. Hence rho_P = 1/eps0 and lambda_pm^P = lambda_pm^R4.
4. **REPORT4, under (A1)-(A3).**
   - The inputs are Proposition 0, Lemma 1 with Corollary 1.1, Lemma 2, Lemma A and Lemma B, Theorem 1 Steps 1-2, and the strip induction of Theorem 2 Step 1.
   - These give tr A(y)^n = tr A(1/y)^n for every n (Theorem 3).
5. **Trace symmetry implies lambda_- = -lambda_+.** REPORT4 and BRIDGE go through Newton's identities, the determinant and the tropical limit (report1 Lemma 5.1). Issue 5 gives a one-line alternative.
6. **Conclusion.** c_- = lambda_-^R4 / log(1/eps0) = -c_+.

Nothing else is needed. The following are *not* on the critical path:
- report1 Lemma 4.2 (which report1 calls "proved up to routine boundary bookkeeping");
- report1 Theorem 4.3 and the intertwiner K;
- REPORT4's "upgrade to exact equality on every component of C v f^{-1}C";
- REPORT4 Theorem 2 Step 2 (primitivity);
- BRIDGE Lemma 7.2(3);
- BRIDGE Proposition 7.4(1)-(2).

---

## 2. Weakest link 1: BRIDGE (A_P versus A_R4)

**Verdict: correct.** A_P is exactly A_R4 for (n0, L) = (0, L_R). It is not a power of A_R4 and not a conjugate of it. For any other admissible (n0, L), A_P is similar to A_R4^k with L = k L_R (Prop. 7.4). I checked each point the task asked about.

- **Cell normalisation.**
  - PROOF.md's level-0 cells are the half-open intervals between consecutive points of {0, A = 1 - delta} ∪ {jumps}. They are exactly report1/REPORT4's open cells, up to endpoints.
  - The level-L_R cells are eps0 times the level-0 cells.
    - The excursion of eps0*y hits a jump x_i iff y = x_{pi(i)} (A3_v2 Lemma 3.3(2)). So the level-L_R cell boundaries are exactly eps0 times the level-0 boundaries.
    - The left-to-right order is preserved.
  - There are exactly 2q cells at every level. The 2(q-1) jump points are pairwise incongruent mod O and lie outside O, so their first-entrance points into I_n are distinct and avoid {0, L_0^(n)}, which lie in O.
- **Period grouping.**
  - The repo engine (`renorm.py`, `certify.py`) finds the first repeat of the normalised state at n0 = 0, L = L_R in all 349 table rows. It never needs lengthening (P = 1).
  - This is predicted by A3_v2 Theorem 4.1: L_R = Σa_j for even CF period of delta, and 2Σa_j for odd period.
  - Prop. 7.4(1) proves that *every* admissible L is a multiple of L_R. I checked the argument:
    - normalised exchange points evolve deterministically;
    - the necessity half of A3_v2 Thm 2.2 then applies;
    - ell_n is strictly decreasing.
- **Weights.**
  - In both constructions the weight of an occurrence of d in w_c is the prefix sum of the level-0 cell sums s_d = F|_{I_d}.
  - The level-0 sums coincide (PROOF.md Step 0 and A3_v2 Lemma 1.2 describe the same mean-zero step function with the same jumps).
  - The level-L_R sums equal the level-0 sums by A3_v2 Theorem 3.4.
- **F versus -F.**
  - PROOF.md, A3_v2 and BRIDGE all use +1 at {j/a} and -1 at {-ja}. REPORT4 Lemma 1 Step 5 uses the opposite sign.
  - F -> -F replaces A(y) by A(1/y). It preserves (A1)-(A3) and leaves the symmetric statement unchanged, so the difference is harmless.
- **Rho.** rho_P = rho(A_R4(1)) = 1/eps0. The roof vector H is a positive eigenvector (report1 Lemma 2.3(a)). This agrees with `rho_exact` in all 349 rows.
- **Prop. 7.4(3).** Sylvester's identity det(xI - PQ) = det(xI - QP) is enough. The invertibility in Lemma 7.2(3) is not needed. The lemma is true in the four cases I tested (`onestep_det.py`), but its triangularity argument is terse.

**Computer check of the identification** (`opus_ref/bridge_exact.py`). The script builds A_R4(y) straight from its definition, with no engine:
- take the midpoint of each level-0 cell;
- follow the orbit of eps0 * midpoint under R_delta in exact Q(√D) arithmetic until it returns to [0, eps0);
- record the cell and the prefix sum at each step.

It compares the result with A_P(y) from the repo engine, entry by entry as exact Laurent polynomials. They agree in 82 of 82 cases: every table r with rho < 3000 and at most 14 cells (q <= 7). This set includes 7/2, 9/4, 11/5, 13/5 and 17/5. In every case:
- the return point equals eps0 * R_delta(y), and the excursion sum equals F(y), at all cell midpoints;
- tr A(y)^n is palindromic for n <= 2q;
- Karp's max/min cycle means of A_P equal the table's lambda_pm.

---

## 3. Weakest link 2: A3_v2 (self-similarity (A3))

**Verdict: correct.** I checked every step of the following by hand.

**Lemma 1.1(5): (A5), 1 < conj(x_i) < H(x_i).**
- The two floor identities are right.
- The key inequality k/a < k < ka for 1 <= k <= q-1 is exactly what uses a > 1 > 1/a.

**Lemma 2.1(3): H_1 <= 1/eps.**
- Case Y = 1: delta = 1 - eps, so H_1 = 1/eps exactly.
- Case Y >= 2: H_1 < 2√D <= Y√D < (X + Y√D)/2.

**Theorem 2.2.**
- (⇐): the no-intermediate-return argument via D_eps Γ = Γ and the strict monotonicity of v along T-orbits is right. The return times b_0 = u - Y m_0 and b_1 = b_0 + Y are the delta-coefficients of eps(delta - m).
- (⇒):
  - eps*delta ∈ O, and eps(1 - delta) ∈ O.
  - The Kakutani tower has measure 1, so 1/eps = b_0(1 - delta) + b_1 delta ∈ O, and eps is a unit.
  - N(eps) = -1 would conjugate the induced map to R_{1-delta}.

**Lemma 3.1 (no small approximations).**
- Put w = eps^{-1} z = A_1 + B_1 a. Then w and conj(w) = A_1 + B_1/a both lie in (0,1).
- If B_1 ≠ 0, the integer A_1 + B_1 lies strictly between them, which is a contradiction.
- The palindromic identity s(k) + s(qY - k) = 1[{ka} > 1 - eps] - 1[{k/a} < eps] = 0 is right. Hence S(qY) = 0.

**Lemma 3.2.** c(c - Yp) ≡ 1 mod q follows from N(eps) = 1. Multiplication by eps^{-1} permutes the jump classes mod O within each sign.

**Lemma 3.3(2), the excursion-sum identity.** This is the crux.
- The pairs (y, k) with R^k(eps y) = x_i, 0 <= k < h(y), correspond to gamma' ∈ O with y = x_i/eps + gamma' ∈ [0,1) and 0 <= conj(gamma') < H(y). I checked the v-monotonicity both ways.
- These gamma' correspond to the points T^m P* with P* = Psi(x_{pi(i)}) ∈ Ω.
  - m = 0 works.
  - m >= 1 fails because v(T^m P*) < 0 < eps conj(x_i).
  - m <= -1 fails because v(T^m P*) >= conj(x_{pi(i)}) + H > eps conj(x_i) + H.
  - Both strict inequalities come from eps conj(x_i) < 1 < conj(x_{pi(i)}), which is Lemmas 1.1(5) and 2.1(3).
- At y = A the extra Y terms are the backward orbit {-m delta}, m = 1..Y. They sum to -S(qY) = 0 (Lemma 1.2(2)), so R_eps F does not jump at A.

**Theorem 3.4.**
- G = R_eps F - F is locally constant everywhere on [0,1): at 0, at A, at the jumps (matched one-to-one with equal weight), and elsewhere. So G is constant.
- The constant is 0. The tower integral gives ∫ R_eps F = (1/eps) ∫ F, and ∫ F = 0.
- F is continuous at 0 on the circle (Σ w_i = 0), so the right endpoint causes no trouble.

**Theorem 4.1.**
- M has positive entries (explicit formulas; I re-derived m_11 and m_12).
- Rauzy induction follows the unique M_A/M_B factorisation, because the dominant row determines the step type.
- The CF bookkeeping is right.

**Table check** (`opus_ref/check_table.py`). For all 349 rows:
- cells = 2q;
- n0 = 0;
- L(table) = L_R from the CF of delta;
- rho_exact = the period-matrix eigenvalue lambda_even = 1/eps0.

There are 0 mismatches.

---

## 4. Weakest link 3: REPORT4 Theorems 1 and 3

**Verdict: correct as far as I can check by hand.** The structure is the main reason the proof is shorter than it looks:
- Lemma A (J(U) = D_* C - C) and Lemma B (J(h) = C + rho_* C) only need their *horizontal* parts checked.
- The difference is then a purely vertical chain with zero boundary, which is 0 by (J4): vertical leaves are injectively immersed lines.

I checked the following.

**Lemma A, horizontal part on T_h.** Up(u) - Up(R^{-1}u) is:
- -F(u) on (eps, 1);
- F(u/eps) - F(u) on (0, eps), using (A3).

This matches the horizontal part of D_*C - C.

**Lemma B, horizontal jumps of h.**
- At the heights k - x_i, 1 <= k < n_i, the jump is +w_i on full-width rightward segments.
- At the heights conj(x_{i'}) = n_i - x_i, terms i and i' combine to w_i·1[u >= y_i], on [y_i, 1).
- At integer heights the jump is 0, by the pairing.
- On T_h it is F - c.

These match rho_* of the connectors, after cutting at integer u and translating by k·Psi(1), and the c-term. I also re-derived the vertical seam computation (Step 4), but it is redundant (Issue 7).

**Theorem 1 Step 1.** (J3) with sign sgn det gives J(U∘D + U∘rho) = Z_1 - D^{-1}_* Z_1 = J(h - h∘D). This uses rho D = D^{-1} rho.

**Theorem 1 Step 2 (kappa = 0).** U = 0 and h = 0 on the quadrant (1-r, 1) × (1, 1+r). Both D and rho map the smaller quadrant into it.

**Lemma 2.** It needs W = F(u) - nu(u(fP)) (report1 Lemma 2.5, rechecked) and g = phi - phi∘rho - h a.e.

**Theorem 3, trace formula.** The bookkeeping of fixed points in 3 cases is complete:
- **Generic fixed points.** These are fixed points off W^s(B) ∪ W^u(B). Each lies in exactly one diagonal strip.
- **The origin.** It contributes 3 branches, all of weight 0:
  - Γ ∩ closure(Ω) = {(0,0), (1,1), (A, H_1)}, one branch at each point;
  - W ≡ 0 in all four quadrants near the origin.
- **Fixed marked points.** Each contributes 2 branches of equal weight. W is locally constant near m_i because the two vertical connector segments through m_j cancel (w_i = w_j).

The claim Fix(D^n) ∩ (W^s(B) ∪ W^u(B)) = Fix(D^n) ∩ B is right, because Γ meets neither axis. The pairings X -> rho X and i -> i' then negate weights:
- for generic X, by pointwise (H) off the leaves, telescoped around the orbit;
- for m_i, by evaluating (H) at a generic point in the open quadrant at m_i, where g takes the same value at P and at D^n P.

**Primitivity (Theorem 2).** It is not needed for the symmetry. For A_P it is in any case PROOF.md Lemma 2.

**Computer check of Theorem 3(2)** (`opus_ref/traceformula_all.py`, `bridge_exact.py`). The formula tr A(1)^n = eps^-n + eps^n + k_n, with k_n = 2#{1 <= j < q : j(c^n - 1) ≡ 0 mod q}, holds:
- for all 349 table r at n = 1, 2, 3;
- exactly for n <= 6 in the 82 bridge cases.

---

## 5. Computations (all scripts in `scripts/experiments/symmetry/`)

Python: `python`. Every process stayed under 35 MB RSS. No words were expanded: the weighted matrices are built from composable summaries, as in PROOF.md, carrying a Laurent polynomial per entry, or its value mod p = 2^61 - 1.

| Script | What it checks | Result |
|---|---|---|
| `check_table.py results/table_q12_r10_all.jsonl` | cells = 2q, n0 = 0, L = L_R (CF of delta), rho_exact = 1/eps0 | 349/349, 0 mismatches |
| `symcheck.py` (via `run_all.py`) → `symcheck_all.log` | A_P(y) mod p at y = t^2 and y = t^-2 for 3 random t; tr A^n equal for n = 1..2q, which is equivalent to char-poly equality (Newton, p > 2q); also checks A(y) ≠ A(1/y) | 349/349 symmetric, all nontrivial, all P = 1 |
| `run_extra.py` → `symcheck_extra.log` | the same for r outside the table: 27/13, 41/13, 31/14, 45/16, 37/17, 59/19, 43/20, 43/21, 101/30, 29/14, 33/16, 200/17, 55/27 (up to 60 cells) | 13/13 symmetric |
| `negctl.py` | controls with `renorm.GEN`: golden alpha, t = 1/2 and √2 - 1, t = 1/2 (one-sided contrast sums); 1/4 + √2, t = 1/2 (Galois pair) | the two contrast cases correctly **fail**; the Galois pair passes |
| `bridge_exact.py` (via `run_bridge.py`) → `bridge_exact.log` | A_P(y) (engine) == A_R4(y) (direct orbit following) exactly; (A3) at all midpoints; tr A(y)^n palindromic exactly for n <= 2q; trace formula for n <= 6; Karp lambda_pm == table | 82/82, all checks true |
| `traceformula_all.py` → `traceformula_all.log` | tr A(1)^n = eps^-n + eps^n + k_n, n = 1..3 | 349/349, 0 failures |
| `onestep_det.py 7/2 9/4 13/5 11/5` | BRIDGE Lemma 7.2(3): one-step determinants are ±monomials (12 steps each) | true |

Commands, run from `scripts/experiments/symmetry/`:
```
PY=python
$PY check_table.py results/table_q12_r10_all.jsonl
$PY run_all.py > symcheck_all.log        # about 2.5 minutes
$PY run_extra.py > symcheck_extra.log
$PY negctl.py
$PY bridge_exact.py 7/2 11/5 13/5 9/4 17/5
$PY run_bridge.py > bridge_exact.log     # the 82 selected r in bridge_sel.txt (about 5 minutes)
$PY traceformula_all.py > traceformula_all.log
$PY onestep_det.py 7/2 9/4 13/5 11/5
```

**Caveat on the mod-p test.** It is a Schwartz-Zippel test: 3 random points per r, over a 61-bit prime field. A false positive needs a nonzero Laurent polynomial of modest degree to vanish at all 3 points, which is astronomically unlikely. In the 82 bridge cases the palindromy of tr A(y)^n is checked exactly, not mod p.

---

## 6. Issues

Each issue lists its severity and an exact fix. No issue affects correctness.

**Issue 1 (minor, editorial): stale and broken cross-references.**
- *Problem:*
  - A3_v2 Corollary 4.2 cites "Theorems 1-3 of REPORT3.md". These are superseded: the characteristic-polynomial symmetry is REPORT4 Theorem 3.
  - BRIDGE cites `A3_v2.md` and `REPORT4.md` with `#Lnnn` line anchors. The files are `*_neon.md`, and the anchors will rot.
- *Fix:*
  - Cite results by name (for example "REPORT4, Theorem 3") and drop the line anchors.
  - Replace REPORT3 by REPORT4 throughout A3_v2 §0 item 5, Corollary 4.2 and §6.
  - If the material enters the repo, give the files stable names, for example `SYMMETRY.md` with A3_v2 and REPORT4 as appendices, or under `review/`.

**Issue 2 (minor): REPORT4's Setting assumes "D > 1 squarefree".**
- *Problem:* The family has non-squarefree p^2 - 4q^2 (17/5: 189 = 9·21), and O = Z + Z delta may be a non-maximal order. Nothing in REPORT4 uses squarefreeness or maximality. It uses only:
  - delta irrational;
  - Γ = Psi(Z + Z delta);
  - Proposition 0's eps O = O.
- *Fix:* Replace the Setting line by "K a real quadratic field, delta ∈ (0,1) ∩ K \ Q, O := Z + Z delta (no ring or maximality assumption)". Delete "D squarefree" in the Summary.

**Issue 3 (minor): the dependency labelling claims more than the proof needs.**
- *Problem:* Two statements rely on report1 Lemma 4.2, which its author marked "proved up to routine boundary bookkeeping":
  - REPORT4 Theorem 1's "upgrade to exact equality on every open component of C v f^{-1}C";
  - REPORT4 Theorem 2's "Report 1 Theorem 4.3 and Corollary 4.5 apply unconditionally".

  Neither is used by Theorem 3. Theorem 3 uses (H) a.e. plus local constancy off W^s(B) ∪ W^u(B).
- *Fix:* In the final write-up, state the dependency list of the symmetry theorem explicitly:
  - Proposition 0, Lemma 1 with Corollary 1.1, Lemma 2, Lemma A, Lemma B, Theorem 1 Steps 1-2, Theorem 2 Step 1, Theorem 3;
  - A3_v2 Lemmas 1.1-3.3 and Theorems 2.2, 3.4, 4.1;
  - report1 Lemmas 2.1-2.5.

  Mark the C v f^{-1}C upgrade, report1 Lemma 4.2 and Theorem 4.3, and the intertwiner K as "not used".

**Issue 4 (minor, simplification): the bridge can be shortened, and made more robust, by using that c_pm is intrinsic.**
- *Problem:* Prop. 7.4 treats an arbitrary admissible (n0, L). That is correct but unnecessary. c_pm = lim max/min_{n<=N} S(n) / log N does not depend on the choice. Lemma 7.2(3) (monomial determinants) is not needed either: Sylvester suffices, and the lemma's proof is terse.
- *Fix:* Write Step 7 as follows:
  - By A3_v2 Theorems 3.4 and 4.1, (n0, L) = (0, L_R) is admissible in Steps 1-3, with s^(k) constant.
  - By Lemma 7.3(3), A_P = A_R4 for this choice.
  - Hence c_pm = lambda_pm^R4 / log(1/eps0).

  Keep Prop. 7.4 as a remark ("any other admissible choice gives A_P similar to A_R4^k"). Drop Lemma 7.2(3), or mark it "not used".

**Issue 5 (minor, simplification): from trace symmetry to lambda_- = -lambda_+ in one line.**
- *Problem:* BRIDGE and REPORT4 pass through Newton's identities, the determinant, real-analyticity and the tropical-limit lemma. All of that is correct but heavier than needed.
- *Fix:* Add the following argument. tr A(y)^n = Σ over closed walks of length n of y^{weight}, with nonnegative integer coefficients. So tr A(y)^n = tr A(1/y)^n (REPORT4 Theorem 3, Step 5) says that, for each n, the multiset of closed-walk weights of length n is symmetric about 0. In particular the largest closed-walk weight of length n is minus the smallest one. Since lambda_+ = lim sup_n (max closed n-walk weight)/n and lambda_- = lim inf_n (min closed n-walk weight)/n, we get lambda_- = -lambda_+.

  This needs neither Newton, nor primitivity, nor Lemma 5.1. The determinant identity can stay as the stronger statement.

**Issue 6 (minor, editorial): the sign convention for F is inconsistent across documents.**
- *Problem:* REPORT4 Lemma 1 Step 5 uses +1 at {-k alpha}, while PROOF.md, A3_v2 and BRIDGE use +1 at {j/a}. Each document handles this correctly, but a reader has to check it three times.
- *Fix:* In the final write-up, fix PROOF.md's convention (+1 at {j/a}, -1 at {-ja}). Say once that F -> -F swaps A(y) and A(1/y) and preserves (A1)-(A3). Remove the convention remarks elsewhere.

**Issue 7 (minor, presentation): REPORT4 Lemma B contains redundant steps, and the jump-chain apparatus is larger than needed.**
- *Problem:*
  - In Lemma B, Step 2(a) (vertical jumps at u = x_i) and Step 4 (the vertical seam) are redundant. Step 5 / (J4) forces any purely vertical remainder with zero boundary to vanish, so only the horizontal parts (Steps 2(b)-(d) and 3) need checking.
  - Likewise only the T_h part of Lemma A matters.
  - The converse of (J2) and Theorem 1 Step 3 (the "abstract cohomological version") are not used.
- *Fix:*
  - Say explicitly: "by (J4), it suffices to compare horizontal parts".
  - Move Step 2(a), Step 4 and Theorem 1 Step 3 to remarks.

  This shortens the part a human referee must check to about two pages.

**Issue 8 (scope; it must stay stated).** The symmetry for general Galois pairs (PROOF.md Theorem 2) is **not** proved. BRIDGE's GAP 1 is accurate:
- (A1) can fail;
- A3_v2 uses 1/a < 1 < a;
- (A5) can fail, which forces n0 > 0.

The non-Galois tau-duality is also open. Neither affects the claim for the a + 1/a = r family.

**Issue 9 (very minor).** These are cosmetic:
- A3_v2's "D >= 13" and REPORT4's "D >= 5" (REPORT4 includes q = 1) are both right in context.
- A3_v2 §0 item 5 lists "trace formula" consequences under REPORT3 numbering.

---

## 7. What can honestly be claimed

**Theorem (symmetry).** Let r = p/q > 2 be non-integer, with D = p^2 - 4q^2 not a square. Then lambda_- = -lambda_+ in PROOF.md, and

  max_{n<=N} S(n) = c log N + O(1),  min_{n<=N} S(n) = -c log N + O(1),

with c = lambda_+^R4 / log(1/eps0) > 0. Here eps0 is the fundamental totally positive unit < 1 of Z + Z{qa}. By S_{-r} = -S_r, the same holds for r < -2.

**Stronger statements also proved:**
- det(xI - A(y)) = det(xI - A(1/y)), so the pressure is even and mu = 0. This gives a second proof of Step 5 for this family, without Beck's formula.
- tr A(1)^n = |N(1 - eps0^n)| + 2 + k_n.

**Status line.**
> Proved by Gemini (A3_v2, REPORT4, BRIDGE), building on an earlier Claude report (report1). Refereed by Gemini and by one Claude (Opus) referee, who checked the critical path by hand and found no mathematical error. Supported by exact computation:
> - characteristic-polynomial symmetry for all 349 certified r and 13 further r (q <= 30);
> - the A_P = A_R4 identification for 82 r.
>
> Not checked by a person.

Before this replaces "remains open" in PROOF.md, I recommend making Issues 1-5. Issues 4 and 5 make Step 7 about one page long. Point the reader to REPORT4 Lemmas A and B and Theorem 3 as the part that most needs a human check.

**Not claimed:** the symmetry for general Galois pairs (PROOF.md Theorem 2), or for non-Galois tau-dual pairs.
