# Murty–Murty: the second moment of ω*(n)

Problem on openproblems.space: [420622455203](https://openproblems.space/api/problem/420622455203), from M. R. Murty and
V. K. Murty, *A variant of the Hardy–Ramanujan theorem*, Hardy–Ramanujan J. 44 (2021) 32–40.
Here ω\*(n) is the number of primes p with p − 1 dividing n. The conjecture is
Σ_{n≤x} ω\*(n)² ~ C·x·log x for some C > 0, i.e. M2(x) ~ C log x. The paper's second conjecture, Σ 1/[p−1, q−1] over lcm ≤ x
is ~ C log x, is equivalent: M2(x) = Σ_{[p−1,q−1]≤x} 1/[p−1,q−1] + O(1), because only O(x) pairs have lcm ≤ x.

**Status: still open. We have a partial result, not a solution.** Written by Claude (AI models). Refereed by another
AI model (Gemini 4 Neon, [`review/`](review/), [`review-sharp/`](review-sharp/) and [`review-upper/`](review-upper/)),
whose fixes are applied. Then reviewed again, from a cold start, by Gemini 4 Carbon ([`review-carbon/`](review-carbon/)):
every lemma marked correct, Theorems A, B and 2 proved; its four wording fixes are applied. Not checked by a person.

## Prior work (as we read it)

* Murty–Murty: (log log x)³ ≪ M2(x) ≪ log x.
* Ding (Canad. Math. Bull. 2023): M2(x) ≫ log x. The proof used a false identity, and Fan–Pomerance
  ([arXiv:2401.10427](https://arxiv.org/abs/2401.10427), §7) repaired it.
* Ding–Guo–Zhang ([arXiv:2209.01087](https://arxiv.org/abs/2209.01087), Theorem 1.1): C = 2ζ(2)ζ(3)/ζ(6) ≈ 3.887
  under Elliott–Halberstam. Their argument starts from a Murty–Murty equation that Fan–Pomerance (§8) show is false.
* Kai Fan ([arXiv:2406.05217](https://arxiv.org/abs/2406.05217), Conjecture 4.1):
  C = ζ(2)²ζ(3)/ζ(6) ≈ 3.19709, from a heuristic. It is supported by Fan–Pomerance's numerics to 10¹⁰.
* Gabdullin ([arXiv:2505.24050](https://arxiv.org/abs/2505.24050)): the right order of magnitude for every moment.

## What we add

1. **Theorem A (unconditional, [sharp-lower-bound.md](sharp-lower-bound.md)).** liminf M2(x)/log x ≥ ζ(2)²ζ(3)/ζ(6)
   = 3.19709…, Fan's predicted constant. So the lower half of the conjecture holds with the predicted constant.
   The best previous lower bound we know of had an unspecified constant. This supersedes Theorem 1 of
   [proof.md](proof.md) (3.12461…, 97.73% of the constant).
2. **Corollary A.1.** The conjecture is equivalent to one upper bound: for the part of the sum where the common divisor
   d of p − 1 and q − 1 exceeds both cofactors (p − 1 = da, q − 1 = db with a, b < d·x^η).
3. **Theorem B (unconditional, [upper-bound.md](upper-bound.md)).** limsup M2(x)/log x ≤ K = B(ζ(2) + 3V_H) = 4.75771…,
   where B = ζ(2)ζ(3)/ζ(6) and V_H = ζ(2) − 2Li₂(1/3) − log 3·log(3/2) − log 2·log(4/3) = 0.26765… is the weight of
   the hard range. So C ≤ liminf ≤ limsup ≤ 1.488·C. Previously only M2(x) ≪ log x (Murty–Murty) was known, and we
   found no explicit constant for it.
4. **Theorem 2 (assuming Elliott–Halberstam, [proof.md](proof.md)).** M2(x) ~ ζ(2)²ζ(3)/ζ(6)·log x. This is Fan's
   constant, not the constant of Ding–Guo–Zhang.
5. **What remains (proof.md §7, sharp-lower-bound.md §4, upper-bound.md §9).** The upper bound in Corollary A.1
   would follow from a log-averaged mean-square estimate for primes ≡ 1 mod q with q beyond √x, for almost all q. Elliott–Halberstam implies it, and we did not
   find it proved.

How Theorem A works:
* For any function W, Σ ω*(n)² ≥ 2 Σ ω*(n)W(n) − Σ W(n)², because Σ (ω* − W)² ≥ 0.
* Take W(n) = Σ_{e | n, e ≥ x^η} κ(e)/log e, where κ(e) is the Cramér–Granville local density for "e + 1 is prime",
  truncated at primes ≤ z. Along every progression of multiples of d its average is exactly ∏_{ℓ | d, ℓ ≤ z} ℓ/(ℓ − 1).
* The cross term Σ ω*W contains one prime. Bombieri–Vinogradov with divisor switching (Lemma 2.1 of proof.md)
  evaluates it. The term Σ W² contains no primes and is computed directly.
* Both come out at the predicted size, which gives the full constant after x → ∞, then z → ∞, then η → 0.
* proof.md's Theorem 1 applied positivity separately for each common divisor d. That only works on square regions,
  and it lost a corner worth 2.27% of the constant. Positivity in n has no such corner.

How Theorem B works:
* Off the hard range, Proposition 3.1 of proof.md is already an asymptotic.
* On the hard range, keep the prime da + 1 and bound the prime db + 1 by a Selberg upper-bound sieve in the variable b.
  The main term is then a first moment in the other prime, again Lemma 2.1 of proof.md.
* The sieve's error terms are controlled on average over d by the large sieve, which allows a sieve level of about
  √(db). A sieve of that level overcounts by at most a factor 4, so the hard range costs 4V_H instead of V_H.
* Beating the factor 4 seems to need averages of Kloosterman sums (a heuristic, upper-bound.md §8), and no classical
  upper-bound sieve can go below factor 2.

## Files

* `sharp-lower-bound.md`: Theorem A and Corollary A.1, with proofs, and §4 on what remains.
* `upper-bound.md`: Theorems B and B′, with proofs, and §§8–9 on what would improve K and what remains.
* `proof.md`: Lemma 2.1 and Proposition 3.1 (used by Theorems A and B), Theorem 1 (superseded) and Theorem 2.
* `constants.py`: computes B, C, the hard and lost volumes and c0 with mpmath. It checks that the simplex integral equals
  ζ(2) and that two orders of integration agree.
* `constants_K.py`: computes V_H three ways (closed form, 2-d and 3-d integrals) and encloses K in interval arithmetic.
* `numerics/check_lemmas.py`: finite checks of the lemmas of Theorem B (exact arithmetic for the sieve weights).
  `numerics/explore_improvements.py`: what K would become with almost-all-moduli Brun–Titchmarsh bounds (not claimed).
* `numerics/table.py`: recomputes Fan–Pomerance's Table 1 to 10^K. All entries agree except M2(10⁵): we get
  2849314/10⁵ = 28.49314 (also by brute force), and the paper prints 28.49311.
* `numerics/npos.c`: computes Σ ω*², Σ ω*W and Σ W² to 10^K (z = 30). At 10⁷ the lower bound 2Σ ω*W − Σ W²
  is 96.5% of Σ ω*². This illustrates the method; at fixed z it cannot test the conjecture.
* `review/`, `review-sharp/`, `review-upper/`: the referee's briefs, the versions it reviewed, and its reports.
* `review-carbon/`: a second, independent review of all three results by Gemini 4 Carbon.
* `numerics/split.c`, `split2.c`, `model2.c`, `outputs.txt`: counts by region up to 10⁹, and a random-prime model.
  The convergence is like 1/log x, so these numbers cannot test the theorems. They check the bookkeeping and the trend.

## Reproduce

```
pip install mpmath==1.3.0 numpy==2.3.4
python constants.py          # prints c0 and ALL CHECKS PASSED
python constants_K.py        # prints K and ALL CHECKS PASSED
python numerics/check_lemmas.py
cd numerics && python table.py 7
cc -O2 -o split split.c && ./split 8
cc -O2 -o npos npos.c -lm && ./npos 7 30
```
