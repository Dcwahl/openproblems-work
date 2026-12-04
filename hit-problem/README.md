# Peterson hit problem in five variables: independent checks

**Problem (openproblems.space pid 431789843401).** Đặng Võ Phúc, *On modules over the mod 2 Steenrod algebra and hit problems* (TechRxiv [10.36227/techrxiv.21600282.v9](https://doi.org/10.36227/techrxiv.21600282.v9), 2023; [arXiv:2101.11419](https://arxiv.org/abs/2101.11419) v17). The site's statement is the hit problem itself: find a minimal set of generators for the polynomial algebra P_m = F_2[x_1, …, x_m] as a module over the mod 2 Steenrod algebra. This is open for m ≥ 5. The paper settles one infinite family of degrees for m = 5.

Theorem numbers follow the arXiv versions cited (2101.11419v17, 2601.00048v5).

**Status.** The general problem remains open. This folder is an independent exact re-computation of four things:

- every numerical claim in the paper;
- the conjecture the paper ends with;
- the explicit answer to that conjecture in the author's 2026 follow-up ([arXiv:2601.00048](https://arxiv.org/abs/2601.00048));
- the degree-49 values in another 2026 paper by the same author ([arXiv:2607.20566](https://arxiv.org/abs/2607.20566)).

Everything checked agrees with the papers. Not refereed.

## The problem in plain terms

Polynomials in m variables are taken with coefficients 0 and 1. The Steenrod squares Sq^1, Sq^2, … are operations on them that raise the degree. A polynomial is **hit** if it is a sum of results of these operations. The hit problem asks how many polynomials of degree N are needed, beyond the hit ones, to produce everything. Call that number dim (QP_m)_N.

For a single degree N this is finite linear algebra over the two-element field:

dim (QP_m)_N = (number of monomials of degree N) − (rank of the "hit" matrix).

The difficulty is that the matrices grow quickly and there are infinitely many degrees. Papers like this one use theory, chiefly Kameko's map from degree 2n + m to degree n, to settle whole infinite families of degrees at once. The case m = 5 has been worked out degree family by degree family. Several published values have been disputed, so independent re-computation is useful.

## What we checked

The paper's degrees are n_t = 5(2^t − 1) + 18·2^t, i.e. 18, 41, 87, ….

| Claim | Where | Result here |
|---|---|---|
| dim (QP_5)_18 = 730, split by weight vector as 300, 15, 10, 110, 15, 280 | 2101.11419, Prop. 2.7 (from the author's earlier work) | confirmed |
| dim (QP_5)_41 = 2630 (148,995 monomials, hit rank 146,365) | 2101.11419, Cor. 2.5 and its MAGMA appendix | confirmed |
| In degree 41, the weight-(3,3,2,1,1) part of the monomials using all five variables has dimension 925 | 2101.11419, Thm. 2.4 | confirmed |
| dim (QP_5)_{n_t} = 2630 for every t ≥ 1 | 2101.11419, Cor. 2.5 | follows from degree 41 and Kameko's theorem (see below) |
| The GL_5-invariants of (QP_5)_18 form a line; the polynomial Re′_4 is a nonzero invariant of the weight-(4,1,1,1) piece | 2101.11419, Thm. 2.8 | confirmed. Re′_4 is invariant modulo hit elements plus lower-weight terms, which is what is claimed; it is not invariant modulo hit elements alone |
| **The paper's conjecture:** in degree 41 no nonzero GL_5-invariant lies in the kernel of Kameko's map, so the invariants form a line | 2101.11419, Conjecture 2.10; proved in 2601.00048, Thm. 2.5 | confirmed. dim (QP_5)_41^{GL_5} = 1 and dim Ker(Kameko)^{GL_5} = 0, computed directly |
| The invariant line in degree 41 is spanned by [φ(ξ_18) + ξ_41], with φ(u) = x_1⋯x_5·u² | 2601.00048, Thm. 2.5 and its appendix | confirmed: nonzero and invariant (both polynomials transcribed from the arXiv source into [`data/`](data/)) |
| dim (QP_5)_49 = 2856, weight-(3,3,2,2,1) summand 1891 (correcting earlier values of N. K. Tín) | 2607.20566, abstract | confirmed. Also dim (QP_5)_22 = 965 = 2856 − 1891, consistent with the claim that this summand is Kameko's kernel |

**From degree 41 to all n_t.** Kameko's theorem says his map (QP_5)_{2n+5} → (QP_5)_n is an isomorphism when 2n + 5 is not a sum of four numbers of the form 2^d − 1. That holds exactly when the binary digit sum of 2n + 5 + 4 exceeds 4. For t ≥ 2 we have n_t = 2n_{t−1} + 5, and n_t + 4 = 23·2^t − 1 is 10110 followed by t ones in binary, with digit sum t + 3 ≥ 5. So each map from degree n_t to degree n_{t−1} with t ≥ 2 is an isomorphism, and every n_t with t ≥ 1 has the dimension of degree 41.

**What this means for Singer's transfer.** The paper and 2601.00048 combine the invariant count with facts about Ext^{5,*} that they cite: h_t f_t is nonzero, spans the relevant group, and is in the image of the transfer. From these they conclude that Singer's algebraic transfer is an isomorphism in bidegree (5, 5 + n_t) for all t. We checked the invariant side only, not the Ext side.

**Not checked.** The paper's six-variable dimension, 165,690 in degree 46·2^s − 5 (s ≥ 5), is 63 × 2630 by a theorem of Sum. The degree is far too large to compute directly.

## Method

[`hitlib.py`](hitlib.py) works directly from the definitions:

- The hit space in degree N is spanned by Sq^{2^j}(m) over monomials m of degree N − 2^j, because the Sq^{2^j} generate the Steenrod algebra.
- By the Cartan formula and Lucas' theorem, Sq^r(x^b) is the sum of x^{b+c} over vectors c with |c| = r and each c_i a bitwise submask of b_i.
- Rows are Python integers used as bitsets, eliminated exactly over F_2.
- Steenrod squares never change which variables occur, so P_5 splits by the set of variables used, and each piece is eliminated separately.
- With the columns sorted by Kameko–Sum weight vector, the non-pivot columns of each weight count the weight-graded pieces.
- GL_5(F_2) is generated by the transposition (1 2), the 5-cycle (1 2 3 4 5) and the substitution x_1 → x_1 + x_2. The invariants are the common kernel of g − 1 on QP for these three generators.

The code is independent of the papers' methods (admissible monomials, MAGMA, SageMath, OSCAR); it shares only the definitions. Internal checks: the monomial count and hit rank in degree 41 match the paper's MAGMA output, and Kameko's map has full rank 730, as his theorem says.

## Files and how to run

Python 3, standard library only.

| Command | What it shows | Time, peak memory |
|---|---|---|
| `python total.py 5 18` | 730 and its weight split | < 1 s |
| `python total.py 5 41 plus` | the 925 | ~35 s, 0.7 GB |
| `python total.py 5 41` | 2630 | ~35 s, 0.7 GB |
| `python gl5_invariants.py 41` | invariant line, none in Kameko's kernel, Kameko rank 730 | ~80 s, 1.6 GB |
| `python check_phuc_polys.py` | Re′_4, [ξ_18], [φ(ξ_18) + ξ_41] | ~75 s, 1.5 GB |
| `python total.py 5 22` and `python total.py 5 49` | 965; 2856 and 1891 | ~6 min, 1.7 GB |
