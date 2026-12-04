# Peterson hit problem and Singer's transfer: independent exact checks

**Problem (openproblems.space pid 431789843401).** Đặng Võ Phúc, *On modules over the mod 2 Steenrod algebra and hit problems* (TechRxiv [10.36227/techrxiv.21600282.v9](https://doi.org/10.36227/techrxiv.21600282.v9), 2023; [arXiv:2101.11419](https://arxiv.org/abs/2101.11419) v17). The site's statement is the hit problem itself: find a minimal set of generators for the polynomial algebra P_m = F_2[x_1, …, x_m] as a module over the mod 2 Steenrod algebra. This is open for m ≥ 5. The paper settles one infinite family of degrees for m = 5.

Theorem numbers follow the arXiv versions cited.

**Status.** The general problem remains open. This folder re-computes, exactly and independently, recent claims about it and about Singer's algebraic transfer, which the hit problem feeds into. In summary:

1. **Phúc's paper (the problem's source).** Every numerical claim, its closing conjecture, and the explicit answer to that conjecture in [arXiv:2601.00048](https://arxiv.org/abs/2601.00048) all agree with our computation.
2. **Sum's claimed counterexample to Singer's conjecture (five variables, degree 108; [arXiv:2408.06669](https://arxiv.org/abs/2408.06669) v3) does not hold.** dim (QP_5)_108 is 2170, not the 2171 his argument needs, and there is no nonzero GL_5-invariant in that degree. This agrees with Phúc's objection ([arXiv:2509.09455](https://arxiv.org/abs/2509.09455)), and we add explicit, separately checkable certificates.
3. **Phúc's counterexample to Singer's conjecture (six variables, degree 36; [arXiv:2509.09455](https://arxiv.org/abs/2509.09455) v12) checks out.** The GL_6-invariants of (QP_6)_36 form a 2-dimensional space spanned by his two polynomials. Ext_A^{6,42}(F_2, F_2) is 1-dimensional; we computed this with our own minimal resolution, and it matches Lin and Chen. So the transfer cannot be injective there. **New:** we also find that t is in the image of Tr_6, which answers the question Phúc leaves open, so the kernel is exactly one line.
4. **Other recent values agree.** These are the degree-33, 44, 49 and 92 dimensions and invariant counts in four 2025–26 preprints (table below).

Not refereed.

## The problem in plain terms

Polynomials in m variables are taken with coefficients 0 and 1. The Steenrod squares Sq^1, Sq^2, … are operations on them that raise the degree. A polynomial is **hit** if it is a sum of results of these operations. The hit problem asks how many polynomials of degree N are needed, beyond the hit ones, to produce everything. Call that number dim (QP_m)_N.

For a single degree N this is finite linear algebra over the two-element field:

dim (QP_m)_N = (number of monomials of degree N) − (rank of the "hit" matrix).

The difficulty is that the matrices grow quickly and there are infinitely many degrees. Papers like this one use theory, chiefly Kameko's map from degree 2n + m to degree n, to settle whole infinite families of degrees at once. The case m = 5 has been worked out degree family by degree family. Several published values have been disputed, so independent re-computation is useful.

**Singer's transfer.** The invertible linear substitutions of the variables (the group GL_m) act on QP_m. In 1989 Singer defined a map, the algebraic transfer, from the dual of the GL_m-invariant part of (QP_m)_N to Ext_A^{m, m+N}(F_2, F_2). That target is the starting page of the Adams spectral sequence, which computes stable homotopy groups of spheres. Singer conjectured that the transfer is always injective. It is known to be an isomorphism for m ≤ 3. Whenever the invariants have a larger dimension than the matching Ext group, the conjecture fails in that degree.

## Phúc's paper: what we checked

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

**From degree 41 to all n_t.** Kameko's theorem says his map (QP_5)_{2n+5} → (QP_5)_n is an isomorphism when 2n + 5 is not a sum of four numbers of the form 2^d − 1. That holds exactly when the binary digit sum of 2n + 5 + 4 exceeds 4. For t ≥ 2 we have n_t = 2n_{t−1} + 5, and n_t + 4 = 23·2^t − 1 is 10110 followed by t ones in binary, with digit sum t + 3 ≥ 5. So each map from degree n_t to degree n_{t−1} with t ≥ 2 is an isomorphism, and every n_t with t ≥ 1 has the dimension of degree 41.

**Transfer.** The paper and 2601.00048 combine the invariant count with facts about Ext^{5,*} that they cite: h_t f_t is nonzero, spans the relevant group, and is in the image of the transfer. From these they conclude that Singer's transfer is an isomorphism in bidegree (5, 5 + n_t) for all t. We checked the invariant side only.

**Not checked.** The paper's six-variable dimension, 165,690 in degree 46·2^s − 5 (s ≥ 5), is 63 × 2630 by a theorem of Sum. The degree is far too large to compute directly.

## Degree 108: Sum's counterexample does not hold

Sum ([arXiv:2408.06669](https://arxiv.org/abs/2408.06669) v3, Sept. 2026) argues as follows. Ext_A^{5,113} = 0 (Lin; Chen). So any nonzero GL_5-invariant class in (QP_5)_108 would contradict Singer's conjecture. He lists 2184 monomials that generate (QP_5)_108 and proves by hand that 2170 of them give independent classes. He then takes dim (QP_5)_108 = 2171 from earlier SageMath and MAGMA computations by Tín and Phúc. If that were right, one class in the span of his polynomials p_1, …, p_14 would be nonzero and invariant. His Remark 1.5 says plainly that the result fails if the dimension is not 2171. Phúc ([arXiv:2509.09455](https://arxiv.org/abs/2509.09455), Introduction) replies that the dimension is 2170. He reports that the monomial x_1^15 x_2^15 x_3^23 x_4^17 x_5^38 is strictly inadmissible and that Sum's p is hit.

Our exact computation, [`check_sum108.py`](check_sum108.py), finds the following.

- **dim (QP_5)_108 = 2170.** The weight pieces are 124, 310 and 1736 = 280 + 1456, exactly as in Sum's hand count; his extra piece is 0.
- **The admissible basis matches his list.** The admissible monomials of weight (4,4,4,2,2,1) that use all five variables are exactly his a_1, …, a_1456.
- **None of his 14 remaining candidates a_1457, …, a_1470 is admissible.** a_1462 is the monomial Phúc names (his "b_902" refers to an earlier numbering).
- **All 14 polynomials p_1, …, p_14 are hit.**
- **dim (QP_5)_108^{GL_5} = 0.** So there is no counterexample in this degree; both sides of the transfer are 0.

**Certificates.** [`data/sum108_certificates.txt`](data/sum108_certificates.txt) gives, for each p_j, a list of terms Sq^r(x^z) whose sum with p_j leaves only monomials below the weight (4,4,4,2,2,1) of the minimal spike x_1^63 x_2^31 x_3^7 x_4^7. Those leftover monomials are hit by Singer's criterion. For each a_t the certificate shows the same, except that monomials smaller than a_t may also remain, so a_t is not admissible. [`verify_hit_certificates.py`](verify_hit_certificates.py) checks all 28 certificates in a few seconds. It shares no code with the rest of the folder: it expands Sq^r by the Cartan formula with binomial coefficients mod 2. Tampered certificates fail the check.

## Six variables, degree 36: Phúc's counterexample checks out

Phúc ([arXiv:2509.09455](https://arxiv.org/abs/2509.09455) v12, Theorems 1.2–1.3) states that the GL_6-invariants of (QP_6)_36 are spanned by the classes of two explicit polynomials, ζ_1 (39 terms) and ζ_2 (539 terms). The target Ext_A^{6,42} is 1-dimensional (Lin; Chen), spanned by the element t in stem 36. Two invariant dimensions against one Ext dimension means the transfer Tr_6 is not injective, which disproves Singer's conjecture.

[`rank6_36.py`](rank6_36.py) computes:

- **dim (QP_6)_36 = 14,574.** That is 15 × 73 + 6 × 824 + 8535, from monomials using 4, 5 and 6 variables. Phúc's paper implies the same number: his Kameko kernel of dimension 12,390 plus dim (QP_6)_15 = 2184, which we also get.
- **[ζ_1] and [ζ_2] are nonzero, linearly independent, and fixed by the three generators of GL_6.**
- **dim (QP_6)_36^{GL_6} = 2.** The invariant space is spanned by [ζ_1] and [ζ_2].

[`ext.py`](ext.py) builds a minimal free resolution of F_2 over the Steenrod algebra (Milnor basis) and gives dim Ext_A^{6,42} = 1. Through stem 24 it reproduces the familiar Adams chart (h_0-towers, c_0, Ph_1, d_0, e_0, f_0, g).

**Certificates.** [`verify_rank6.py`](verify_rank6.py) is stand-alone like the degree-108 checker.

- **Invariance.** For each ζ_i and each generator g, [`data/phuc36_invariance.txt`](data/phuc36_invariance.txt) gives Steenrod-square terms showing that g(ζ_i) + ζ_i is hit, modulo monomials below the minimal spike weight (4,2,1,1,1).
- **Independence.** [`data/phuc36_dual.txt`](data/phuc36_dual.txt) gives two linear functionals. The script checks that each vanishes on Sq^r(x^z) for every monomial z and every r = 1, 2, 4, 8, 16, which is 777,861 checks per functional. The 2×2 matrix of their values on ζ_1 and ζ_2 is invertible. This part does not depend on Singer's criterion.

So, on the invariant side, we confirm Phúc's counterexample completely; on the Ext side, our resolution agrees with the literature.

## Degree 36: the transfer is onto, and its kernel is one line (new)

Phúc leaves one question open, stated as a conjecture in the Introduction of arXiv:2509.09455v12: is the nonzero class t ∈ Ext_A^{6,42} in the image of Tr_6? He shows that either way the transfer has a kernel. Write e_1, e_2 for the coinvariant classes dual to [ζ_1], [ζ_2], and Tr_6(e_i) = ε_i t. Then the kernel is the line through ε_2 e_1 + ε_1 e_2, or everything if both ε_i are 0. As far as we can tell, this question is still open in the literature; Phúc's arXiv:2612.04865, posted 3 December 2026, does not address it.

**Result: (ε_1, ε_2) = (0, 1).** So t is in the image of Tr_6, as Phúc conjectured. Tr_6 is onto in this bidegree, and its kernel is exactly the line through e_1, the class dual to [ζ_1].

**How.** [`lambda_transfer.py`](lambda_transfer.py) uses the lambda algebra Λ, a chain complex whose homology is Ext, and Chơn and Hà's chain-level formula for Singer's transfer (C. R. Acad. Sci. Paris 349, 2011), in the recursive form given by Phúc ([arXiv:2507.10108](https://arxiv.org/abs/2507.10108), Cor. 2.3). The two certified functionals f_1, f_2 from the previous section are A-annihilated homology classes, so they lie in the transfer's domain. Their pairings with ζ_1, ζ_2 give e_1 = f_1 + f_2 and e_2 = f_2. The script finds:

- φ_6(e_1) is a boundary in Λ, so Tr_6(e_1) = 0;
- φ_6(e_2) is a cycle that is not a boundary, so Tr_6(e_2) = t, since H^6(Λ) in stem 36 is one-dimensional;
- replacing f_1 or f_2 by its image under each generator of GL_6 gives the same class, as it must, although the chain-level formula treats the variables very differently.

[`data/tr6_36_boundary.txt`](data/tr6_36_boundary.txt) gives an element z of Λ (710 words) with d(z) = φ_6(e_1). [`data/tr6_36_cocycle.txt`](data/tr6_36_cocycle.txt) gives a functional (449 words) that vanishes on every boundary and takes the value 1 on φ_6(e_2).

**Conventions, and why we trust them.** The cited formula multiplies by λ_i on the left, in the ordering of Λ where λ_{i_1}⋯λ_{i_s} is admissible when i_j ≤ 2 i_{j+1}. We work in Ravenel's ordering (admissible when 2 i_j ≥ i_{j+1}), where the same formula multiplies on the right. Read the other way, it sends some A-annihilated classes to non-cycles, so it is not a chain map. `python lambda_transfer.py validate` checks the following.

- **Λ against Ext.** The homology of our Λ equals the Ext groups from the independent minimal resolution in [`ext.py`](ext.py), for s ≤ 5 and stems ≤ 24.
- **Cycles.** Every A-annihilated class goes to a cycle.
- **Known isomorphisms.** Tr_1, Tr_2 and Tr_3 come out as isomorphisms (Singer; Boardman), in stems ≤ 30, 24 and 40.
- **Rank 4.** Tr_4 detects d_0 and e_0 but not g_1 (Bruner–Hà–Hưng).
- **Rank 5.** Tr_5 detects neither Ph_1 (Singer) nor Ph_2 (Quỳnh).
- **Rank 6.**
  - Tr_6 does not detect h_1Ph_1 (Chơn–Hà).
  - It detects h_0^2 d_0 and h_0^5 h_4, which are products of detected classes.
  - It is onto in bidegree (6, 23), where arXiv:2612.04865 states it is an isomorphism.

**Second opinions** (in [`review/`](review/)). A Gemini referee went through the code and the argument. It found no error, derived the right-multiplication rule from Singer's construction, and suggested more checks, which we added. Separately, Gemini wrote its own implementation from scratch. It was given only the data files and the published formula, worked in the other ordering of Λ, and also built a second implementation in Ravenel's. It obtained the same three classes: Tr_6(f_1) = Tr_6(f_2) = t and Tr_6(f_1 + f_2) = 0, with its own certificates.

Not refereed by a person.

## Other recent values

| Claim | Where | Result here |
|---|---|---|
| dim (QP_5)_33 = 1322; the GL_5-invariants form a line | Phúc, [arXiv:2511.11745](https://arxiv.org/abs/2511.11745) | confirmed |
| dim (QP_5)_44^{GL_5} = 1 | Sum, arXiv:2408.06669 v3, Introduction | confirmed (dim (QP_5)_44 = 1426) |
| dim (QP_5)_49 = 2856, weight-(3,3,2,2,1) summand 1891 (correcting earlier values of N. K. Tín); the GL_5-invariants form a line | Phúc, [arXiv:2607.20566](https://arxiv.org/abs/2607.20566) | confirmed. Also dim (QP_5)_22 = 965 = 2856 − 1891, consistent with that summand being Kameko's kernel |
| dim (QP_5)_92 = 1706 (Tín; Phúc, by computer); a nonzero invariant exists | Sum, arXiv:2408.06669 v3, Introduction | confirmed: 1706, and the invariants form a line |

Not checked: Phúc's dim (QP_5)_71 = 2841 (arXiv:2511.11745) is too large for the method below on this machine (about 695,000 monomials survive the reduction).

## Method

[`hitlib.py`](hitlib.py) works directly from the definitions:

- The hit space in degree N is spanned by Sq^{2^j}(m) over monomials m of degree N − 2^j, because the Sq^{2^j} generate the Steenrod algebra.
- By the Cartan formula and Lucas' theorem, Sq^r(x^b) is the sum of x^{b+c} over vectors c with |c| = r and each c_i a bitwise submask of b_i.
- Rows are Python integers used as bitsets, eliminated exactly over F_2.
- Steenrod squares never change which variables occur, so P_m splits by the set of variables used, and each piece is eliminated separately.
- With the columns sorted by Kameko–Sum weight vector and then exponent vector, the non-pivot columns are exactly the admissible monomials of Kameko and Sum, and the non-pivot columns of each weight count the weight-graded pieces.
- GL_m(F_2) is generated by the transposition (1 2), the cycle (1 2 … m) and the substitution x_1 → x_1 + x_2. The invariants are the common kernel of g − 1 on QP for these three generators.

[`spike.py`](spike.py) makes large degrees feasible by using **Singer's criterion**: every monomial whose weight vector is below that of the minimal spike of degree N is hit. Only the monomials at or above that weight are kept, and every hit generator is projected onto them. A leading term at or above that weight is unchanged by adding terms below it, so the admissible monomials found this way are exactly the true ones; Singer's theorem is used only to say that nothing below survives. The relevant generators are found backwards from the kept monomials. In degree 108 this keeps 90,625 of 6,210,820 monomials and takes 20 seconds.

**Validation.** [`spike_check.py`](spike_check.py) compares spike.py's admissible monomials with the full computation from hitlib, monomial for monomial. They are identical in degrees 9, 13, 18, 22, 33, 41 and 49 for five variables and 6–24 for six variables, and the invariant counts agree. For degree 108 we also checked that every generator built backwards equals the forward Cartan–Lucas expansion, that randomly sampled monomials never give a missing generator, and that the rank is unchanged when the columns are shuffled.

The code is independent of the papers' methods (admissible-monomial criteria by hand, MAGMA, SageMath, OSCAR); it shares only the definitions.

## Files and how to run

Python 3, standard library only. Times and peak memory on a laptop.

| Command | What it shows | Time, peak memory |
|---|---|---|
| `python total.py 5 18` | 730 and its weight split | < 1 s |
| `python total.py 5 41 plus` | the 925 | ~35 s, 0.7 GB |
| `python total.py 5 41` | 2630 | ~35 s, 0.7 GB |
| `python gl5_invariants.py 41` | invariant line, none in Kameko's kernel, Kameko rank 730 | ~80 s, 1.6 GB |
| `python check_phuc_polys.py` | Re′_4, [ξ_18], [φ(ξ_18) + ξ_41] | ~75 s, 1.5 GB |
| `python total.py 5 22` and `python total.py 5 49` | 965; 2856 and 1891 | ~6 min, 1.7 GB |
| `python spike.py N [k=6] [inv]` | dim (QP_k)_N, its weight pieces and invariants (e.g. N = 33, 44, 49, 92, 108) | 108: 20 s, 0.6 GB |
| `python spike_check.py N [k=6] [inv]` | the validation above | 41: 45 s; 49: 7 min, 1.7 GB |
| `python check_sum108.py` | the degree-108 comparison with Sum's lists | 20 s, 0.6 GB |
| `python verify_hit_certificates.py` | the degree-108 certificates, stand-alone | 3 s |
| `python rank6_36.py` | six variables, degree 36: 14,574 and the two invariants | ~5 min, 1.6 GB |
| `python verify_rank6.py` | the degree-36 certificates, stand-alone | 30 s, 60 MB |
| `python ext.py 6 42` | dim Ext_A^{s,t} for s ≤ 6, t ≤ 42 | 2 s |
| `python lambda_transfer.py validate` | the lambda algebra and the transfer formula against Ext and known results | 30 s |
| `python lambda_transfer.py 36` | Tr_6 in degree 36: (ε_1, ε_2) = (0, 1); writes the two certificates | 65 s, 1 GB |
| `python certificates.py sum108` / `phuc36` | regenerate the certificate files | 15 s / 3 min |

[`data/`](data/) holds the polynomials and monomial lists transcribed by script from the papers' arXiv LaTeX sources (each file says where from), and the certificates.
