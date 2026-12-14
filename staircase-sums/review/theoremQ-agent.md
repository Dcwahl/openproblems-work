*Condensed by the main session from the final report of the Claude Opus agent that found Theorem Q, 2026-12-14. The full proof, with the referee's fixes, is in PROOF_rational.md §3e.*

# Theorem Q (right-side pivot for q >= 2) and the per <= 26 census: agent report, 2026-12-14

The main session checked the Lemma 2 pairing: OK.

## Setting
- a0 = p/q. The line is λ(z) = (m' + n'z)/c, with c = 2(qm' + pn'), δ = pn' − qm' ≥ 0, and λ(a0) = 1/(2q).
- ehr_z(t) = #{m + nz ≤ tλ(z)}. Rows: x_z(n) = x_0(n) + s(n* − n), with n* = tn'/c and s = z − a0.
- L0(t) = #{n ∈ Z : n* < n ≤ t/2p, x_0(n) ∈ Z}, and H = ehr_{E(2q,2p)} − L0.
- For q = 1 and (m',n') = (p,1), H = H_p of Theorem P.

## Lemmas
**Lemma 1. PROVED.** ehr_z(t) → H(t) as z → a0+, so (L) is necessary.

**Lemma 2 (pivot). PROVED.** Assume δ ≥ 0. Then ehr_z(t) ≥ H(t) in each of these cases:
- (i) q = 1;
- (ii) m' = 0;
- (iii) q ≥ 2, δ ≥ 1 and t ≥ t1 = cp(q−1)/δ;
- (iv) q ≥ 2, δ ≥ 1, m' ≥ 1 and s ≤ s0 = δ/(2q²(q−1)m').

Proof:
- Pair loss row n with gain row N − n, where N is the largest integer ≤ 2n* with N ≡ p̄t (mod q).
- The fractional parts of the pair are (0,0) or (f, 1−f).
- Unpaired loss rows have x_0 ≤ 0 once t ≥ t1. In case (iv) they are empty for t < t1.

**Lemma 3. PROVED.** (H − S)(t + 4pq) − (H − S)(t) = 0 for odd t, and is in {0,1} for even t.

**Lemma 4 (= Lemma C). PROVED.** Integer t suffices.

## Theorem Q. PROVED
Hypotheses:
- (L) cap_X ≤ H;
- (R) c_k(X) ≤ c at the index with N_k(z) = m' + n'z;
- (Lt) as in Proposition 5(a).

Conclusions:
- c_X = λ on [a0, a0 + min(s0, ε1)];
- c_X ≡ 1/(2q) just left of a0;
- X has no infinite staircase.

**Corollary Q'.** The finite check via Wormleighton (doubled reading). It could now use Theorem G instead.

## Results
**(11;7,2,2,2,2), a0 = 7/2. PROVED, computer-assisted.**
- c_X = (3+z)/26 on [7/2, 4] (range_scan exact sweep), and c_X ≡ 1/4 on the left. So there is no staircase.
- k = 10, c_10 = 26, δ = 1, t1 = 182, s0 = 1/24, x0 = 118. (L) checked on [0, 359].

**Census of all 348 primitive monotone residual classes with per ≤ 26 (classes26.json): none has a staircase.**

| Outcome | Classes |
|---|---|
| Fail (6.3) | 230 |
| Proposition 5 | 62 |
| Theorem P | 51 |
| Theorem Q | 5 |
| Open | 0 |

- The Theorem Q classes are (11;7,2,2,2,2), (13;9,2,2,2,2), (15;11,2,2,2,2), (17;13,4,2,2,2,2) and (16;10,3,3,3,3). All have δ = 1.
- Non-monotone classes with per 22–26 were not enumerated.

**Family (p+4; p, 2^4), p odd ≥ 7.**
- The line is ((p−1)/2 + z)/(4p−2).
- Certified for p = 7, …, 23. CONJECTURE for all odd p.

## What failed
- For tangent lines with q ≥ 2 (δ = 0), H is not a uniform bound (counterexamples in delta0.log). No class with per ≤ 26 needs this case.
- The bare Lemma 2 fails beyond s0 for t < t1. The full intervals use an exact sweep against cap_X.

## Scripts (stair5/q2/)
pivq.py, certq.py, case7_2.py, range_scan.py, census.py, table.py, pivot_test.py, sanity_pivot_test.py, delta0.py, cremona_range.py, famsearch*.py, family*.py, each with its logs.
