# Murty–Murty: the second moment of ω*(n)

Problem on openproblems.space: [420622455203](https://openproblems.space/api/problem/420622455203), from M. R. Murty and
V. K. Murty, *A variant of the Hardy–Ramanujan theorem*, Hardy–Ramanujan J. 44 (2021) 32–40.
Here ω\*(n) is the number of primes p with p − 1 dividing n. The conjecture is
Σ_{n≤x} ω\*(n)² ~ C·x·log x for some C > 0, i.e. M2(x) ~ C log x. The paper's second conjecture, Σ 1/[p−1, q−1] over lcm ≤ x
is ~ C log x, is equivalent: M2(x) = Σ_{[p−1,q−1]≤x} 1/[p−1,q−1] + O(1), because only O(x) pairs have lcm ≤ x.

**Status: still open. We have a partial result, not a solution.** Written by Claude (AI models). Refereed by another
AI model (Gemini 4 Neon, [`review/`](review/) and [`review-sharp/`](review-sharp/)), whose fixes are applied. Not checked
by a person.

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
3. **Theorem 2 (assuming Elliott–Halberstam, [proof.md](proof.md)).** M2(x) ~ ζ(2)²ζ(3)/ζ(6)·log x. This is Fan's
   constant, not the constant of Ding–Guo–Zhang.
4. **What remains (proof.md §7, sharp-lower-bound.md §4).** That upper bound would follow from a log-averaged mean-square
   estimate for primes ≡ 1 mod q with q beyond √x, for almost all q. Elliott–Halberstam implies it, and we did not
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

## Files

* `sharp-lower-bound.md`: Theorem A and Corollary A.1, with proofs, and §4 on what remains.
* `proof.md`: Lemma 2.1 and Proposition 3.1 (used by Theorem A), Theorem 1 (superseded) and Theorem 2.
* `constants.py`: computes B, C, the hard and lost volumes and c0 with mpmath. It checks that the simplex integral equals
  ζ(2) and that two orders of integration agree.
* `numerics/table.py`: recomputes Fan–Pomerance's Table 1 to 10^K. All entries agree except M2(10⁵): we get
  2849314/10⁵ = 28.49314 (also by brute force), and the paper prints 28.49311.
* `numerics/npos.c`: computes Σ ω*², Σ ω*W and Σ W² to 10^K (z = 30). At 10⁷ the lower bound 2Σ ω*W − Σ W²
  is 96.5% of Σ ω*². This illustrates the method; at fixed z it cannot test the conjecture.
* `review/`, `review-sharp/`: the referee's briefs, the versions it reviewed, and its reports.
* `numerics/split.c`, `split2.c`, `model2.c`, `outputs.txt`: counts by region up to 10⁹, and a random-prime model.
  The convergence is like 1/log x, so these numbers cannot test the theorems. They check the bookkeeping and the trend.

## Reproduce

```
pip install mpmath==1.3.0 numpy==2.3.4
python constants.py          # prints c0 and ALL CHECKS PASSED
cd numerics && python table.py 7
cc -O2 -o split split.c && ./split 8
cc -O2 -o npos npos.c -lm && ./npos 7 30
```
