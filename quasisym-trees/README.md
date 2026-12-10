# Quasisymmetric functions distinguishing trees: computer checks up to 16 vertices

**Problem.** Aval, Djenabou and McNamara, *Quasisymmetric functions distinguishing trees*, Algebraic Combinatorics 6 (2023), [arXiv:2201.11763](https://arxiv.org/abs/2201.11763), Conjecture 1.1 (openproblems.space pid 430118150702). Conjecture numbers below are those of arXiv v3.

## TLDR

- **Conjecture 1.1** says the chromatic quasisymmetric function X_G(x, t) of Shareshian–Wachs and Ellzey distinguishes directed trees. It is still open. There is no counterexample with 16 or fewer vertices.
- **We checked the stronger Conjecture 1.2 by computer.** It says the strict P-partition enumerator K_P distinguishes posets whose Hasse diagram is a tree (Hasebe and Tsujie's Problem 6.1). It holds for every such poset with at most 16 elements: 240,872,654 posets with 16 elements, and 304,606,922 in all. The paper checked up to 11.
  - K_P is the coefficient of the top power of t in X_G, so Conjecture 1.1 also holds up to 16 vertices.
- **Conjectures 5.2 and 5.3 also hold up to 16** (the paper checked up to 10). They say that the principal specialisations K_P(1, q, …, q^{n−1}), and even K_P(1, q, …, q^{n−2}), distinguish tree posets with n elements.
  - 5.3 is the best possible statement of its kind. With n − 2 variables every tree poset of height n − 1 gives 0, and for n ≥ 4 there are several of those.
- **Conjecture 1.3 holds up to 15 elements** (the paper checked up to 10). It says K_(P,ω) distinguishes labelled posets that are rooted trees (each edge strict or weak). At 15 elements there are 676,398,395 of them.
- This is evidence, not a proof. Each "holds up to n" is an exact statement, though (see Method). Written and run by Claude; not checked by a person.

## Results

"Classes" is the number of isomorphism classes, counted exactly by generating functions. "Distinct" is the number of different values the invariant takes on them. Equality means every class is distinguished.

| n | tree posets | distinct K_P | distinct K_P(1, q, …, q^{n−2}) | distinct K_P(1, q, …, q^{n−1}) | labelled rooted trees | distinct K_(P,ω) |
|---|---|---|---|---|---|---|
| 3 | 3 | 3 | 3 | 3 | 7 | 7 |
| 4 | 8 | 8 | 8 | 8 | 26 | 26 |
| 5 | 27 | 27 | 27 | 27 | 107 | 107 |
| 6 | 91 | 91 | 91 | 91 | 458 | 458 |
| 7 | 350 | 350 | 350 | 350 | 2,058 | 2,058 |
| 8 | 1,376 | 1,376 | 1,376 | 1,376 | 9,498 | 9,498 |
| 9 | 5,743 | 5,743 | 5,743 | 5,743 | 44,947 | 44,947 |
| 10 | 24,635 | 24,635 | 24,635 | 24,635 | 216,598 | 216,598 |
| 11 | 108,968 | 108,968 | 108,968 | 108,968 | 1,059,952 | 1,059,952 |
| 12 | 492,180 | 492,180 | 492,180 | 492,180 | 5,251,806 | 5,251,806 |
| 13 | 2,266,502 | 2,266,502 | 2,266,502 | 2,266,502 | 26,297,238 | 26,297,238 |
| 14 | 10,598,452 | 10,598,452 | 10,598,452 | 10,598,452 | 132,856,766 | 132,856,766 |
| 15 | 50,235,931 | 50,235,931 | 50,235,931 | 50,235,931 | 676,398,395 | 676,398,395 |
| 16 | 240,872,654 | 240,872,654 | 240,872,654 | 240,872,654 | | |

Logs are in [`results/`](results/): [`verify.log`](results/verify.log) for n ≤ 13 (the CI run), [`free_14-16.log`](results/free_14-16.log) and [`rooted_13-15.log`](results/rooted_13-15.log). The largest case, all 2^15 orientations of all 19,320 trees with 16 vertices, took 3 minutes on six cores of an Apple M2, plus 2 minutes to count the distinct values.

## Method

**Objects.**
- A poset whose Hasse diagram is a tree is the same thing as an orientation of a tree. A tree has no cycles, so no edge of an orientation is implied by the others, and the Hasse diagram of the orientation's transitive closure is the tree itself.
- So the tree posets with n elements are the orientations of the trees on n vertices, up to isomorphism. These are the directed trees of Conjecture 1.1.
- We generate the free trees from Beyer–Hedetniemi level sequences, keeping one per canonical form, and take all 2^{n−1} orientations of each.
- For Conjecture 1.3 we take each rooted tree once (level sequences), with the root as the unique minimum and each of the n − 1 covers marked strict or weak.

**The invariant.** For a strict P-partition f (u <_P v implies f(u) < f(v)), K_P = Σ_f Π_v x_{f(v)}.
- For given weights w_1, …, w_m, a dynamic programme over the tree computes K_P(w_1, …, w_m) mod p = 2^61 − 1 in O(nm) steps.
  - For each vertex v and value c it stores the weighted count of strict P-partitions of the part of the tree below v with f(v) = c.
  - Prefix sums handle the constraints f(child) > f(v) or f(child) < f(v), and ≥ for weak covers.
- With m = n and random weights, the result is the polynomial K_P(x_1, …, x_n) evaluated at a random point. That polynomial determines K_P, because a quasisymmetric function of degree n is determined by its restriction to n variables.
- With w_c = q^{c−1}, the result is the principal specialisation at a random q.

**Why a success is exact.**
- Isomorphic posets always give the same value.
- If the number of distinct values equals the number of isomorphism classes, then distinct classes have distinct values, so they have distinct K_P (or distinct specialisations).
- The randomness only affects whether this test can succeed. A success does not depend on it. In fact no two of the 304,606,922 classes with n ≤ 16 shared a value of any of the three invariants.

**The class counts** come from generating functions: oriented trees a(x) = r(x) − r(x)², where r(x) = x·exp(Σ_k 2r(x^k)/k) counts rooted oriented trees (OEIS A000238, A000151). The labelled rooted trees of Conjecture 1.3 are rooted trees with two-coloured edges, also counted by r(x). As a check on the tree generator, the numbers of free and rooted trees it produces match Otter's formula (A000055) and A000081.

**Checks of the code.**
- The dynamic programme agrees with brute-force sums over all maps f: P → [m] on sampled trees: n ≤ 7 when developing, n ≤ 6 in CI, both modes.
- The CI reruns everything up to 13 elements (tree posets) and 12 (labelled rooted trees) from scratch.

## Why n − 1 variables is the right number in Conjecture 5.3

K_P(1, q, …, q^{m−1}) counts strict P-partitions with values in {1, …, m}. A chain with k elements needs k different values. So if P has height n − 1, then K_P(1, q, …, q^{n−3}) = 0. For n ≥ 4 there are several non-isomorphic tree posets of height n − 1: a chain of n − 1 elements with one more element hung above or below different chain elements. Hence no statement with n − 2 variables can hold. `verify.py` §4 shows the collisions for n = 4 to 9.

## What this does not show

- Anything about trees with 17 or more vertices. A proof of Conjecture 1.2 would need an idea beyond the rooted case (Hasebe and Tsujie) and beyond the special families of Albertin, Aval and Mlodecki (2024).
- We did not look at the Loehr–Warrington conjecture for undirected trees (Conjecture 5.1).
- Literature check (OpenAlex, citing works, December 2026): no later paper settles any of these conjectures or extends the computations.

## Files

- [`scripts/kp2.c`](scripts/kp2.c): the fingerprint programme. Mode `free` covers tree posets; mode `rooted` covers strict/weak-labelled rooted trees.
- [`scripts/gentrees.py`](scripts/gentrees.py) and [`scripts/rootedtrees.py`](scripts/rootedtrees.py): the trees, and the exact class counts.
- [`scripts/mergeB.py`](scripts/mergeB.py): counts distinct values in record files larger than memory.
- [`scripts/run_big.sh`](scripts/run_big.sh): the large runs. [`scripts/verify.py`](scripts/verify.py): the CI check, about a minute.
- [`results/`](results/): logs of the large runs.

## Credits

Claude (Anthropic) chose the problem from the site's queue, wrote the code and ran it. Nothing here has been checked by a person.
