# Peterson hit problem and Singer's transfer: independent exact checks

**Problem (openproblems.space pid 431789843401).** Đặng Võ Phúc, *On modules over the mod 2 Steenrod algebra and hit problems* (TechRxiv [10.36227/techrxiv.21600282.v9](https://doi.org/10.36227/techrxiv.21600282.v9), 2023; [arXiv:2101.11419](https://arxiv.org/abs/2101.11419) v17). The site's statement is the hit problem itself: find a minimal set of generators for the polynomial algebra P_m = F_2[x_1, …, x_m] as a module over the mod 2 Steenrod algebra. This is open for m ≥ 5. The paper settles one infinite family of degrees for m = 5.

Theorem numbers follow the arXiv versions cited.

**Status.** The general problem remains open. This folder re-computes, exactly and independently, recent claims about it and about Singer's algebraic transfer, which the hit problem feeds into. In summary:

1. **Phúc's paper (the problem's source).** Every numerical claim, its closing conjecture, and the explicit answer to that conjecture in [arXiv:2601.00048](https://arxiv.org/abs/2601.00048) all agree with our computation.
2. **Sum's claimed counterexample to Singer's conjecture (five variables, degree 108; [arXiv:2408.06669](https://arxiv.org/abs/2408.06669) v3) does not hold.** dim (QP_5)_108 is 2170, not the 2171 his argument needs, and there is no nonzero GL_5-invariant in that degree. This agrees with Phúc's objection ([arXiv:2509.09455](https://arxiv.org/abs/2509.09455)), and we add explicit, separately checkable certificates.
3. **Phúc's counterexample to Singer's conjecture (six variables, degree 36; [arXiv:2509.09455](https://arxiv.org/abs/2509.09455) v12) checks out.** The GL_6-invariants of (QP_6)_36 form a 2-dimensional space spanned by his two polynomials. Ext_A^{6,42}(F_2, F_2) is 1-dimensional; we computed this with our own minimal resolution, and it matches Lin and Chen. So the transfer cannot be injective there. **New:** we also find that t is in the image of Tr_6, which answers the question Phúc leaves open, so the kernel is exactly one line.
4. **New: smaller counterexamples to Singer's conjecture (six variables, degrees 31, 33 and 35).** A degree-by-degree scan finds that Tr_6 is injective in every degree from 1 to 30 and fails to be injective in degrees 31, 33 and 35. In degree 31 the domain is 2-dimensional while Ext_A^{6,37} is 1-dimensional; in degrees 33 and 35 the domain is a line while Ext is 0. As far as we can find, none of these degrees has been computed before. No kernel class is a product of lower-rank classes. Each case has certificates with a stand-alone checker, and Gemini reproduced degree 31 independently.
5. **Phúc's second counterexample (six variables, degree 40; [arXiv:2612.04865](https://arxiv.org/abs/2612.04865), 3 December 2026) checks out.** With his two representatives and our own code, Tr_6 has rank 1 on the 2-dimensional domain, and Ext_A^{6,46} is 2-dimensional. Its kernel class is not a product either.
6. **Other recent values agree.** These are dimensions and invariant counts in degrees 20, 30, 33, 44, 49, 71 and 92 from four 2024–26 preprints, including Sum's result that Tr_5 is an isomorphism in degrees 20 and 30 (table below).
7. **New: Tr_5 is injective in degrees 44 and 92, against Sum's Conjecture 1.7.** Singer's conjecture is open in five variables. Sum ([arXiv:2408.06669](https://arxiv.org/abs/2408.06669) v3) conjectures that it fails in these two degrees, because he expects h_0 g_2 and h_0 g_3 not to be in the image of the transfer. We find that in both degrees the domain is a line and Tr_5 sends it onto the line of h_0 g_2, respectively h_0 g_3. These classes are not zero, so Tr_5 is injective there (in fact an isomorphism, since Ext is a line in both degrees). Gemini reproduced this with its own code. In the next degree of the family, 188, there are no invariants at all, as Sum expects.
8. **New: more counterexamples in six variables (degrees 39 and 41) and seven variables (degrees 32, 33, 36, 37 and 38).** A faster engine, written in C, extends the scan to six variables through degree 61 and seven variables through degree 39. Through degree 61, Tr_6 fails to be injective in exactly seven degrees: 31, 33, 35, 36, 39, 40 and 41. Through Kameko's squaring, it is injective in every degree up to 128 where μ = 6 ([`fast/sq0_chain.py`](fast/sq0_chain.py)). In degrees 39 and 41 the domain is a line and Ext is 0. In seven variables the domain is larger than Ext in degrees 32, 33, 36, 37 and 38; we have not found any seven-variable degree computed in the literature. In degrees 32, 33, 36 and 37 the seven-variable kernel comes from six-variable classes multiplied by one-variable classes. In degree 38 it does not: the only nonzero product there has a nonzero transfer. Each case has certificates with a stand-alone checker.
9. **New: no counterexample in five variables through degree 125.** Singer's conjecture is open in five variables. In every degree from 1 to 125, and in degree 188, the rank of Tr_5 equals the number of GL_5-invariants, so Tr_5 is injective. Through Kameko's squaring, the same holds in every degree up to 197 where μ = 5 ([`fast/kameko5.py`](fast/kameko5.py)). Where Ext is known (through degree 92), it fails to be onto exactly in degrees 9, 11, 23, 51 and 83, and the classes it misses there are Ph_1, Ph_2, h_2 g, h_5 g = h_3 g_2 and h_6 g ([`fast/hg.py`](fast/hg.py)).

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

## Six variables, degrees 31, 33 and 35: smaller counterexamples (new)

A degree-by-degree scan (below) finds that Tr_6 is injective in every degree from 1 to 30, and that Singer's conjecture already fails in degrees 31, 33 and 35, below Phúc's degrees 36 and 40. We have not found any of these degrees computed in the literature. Phúc's six-variable computations are in degrees 17, 36 and 40 ([arXiv:2509.09455](https://arxiv.org/abs/2509.09455), [arXiv:2612.04865](https://arxiv.org/abs/2612.04865)), and [arXiv:2412.02494](https://arxiv.org/abs/2412.02494) treats degrees 16·2^s − 6 and degrees up to 10.

**Degree 31.**

- dim (QP_6)_31 = 9492 = 6·1 + 15·1 + 20·8 + 15·47 + 6·536 + 5390, from monomials using 1, …, 6 variables.
- The GL_6-invariants form a plane. It is spanned by the classes of q_1 (63 terms) and q_2 (97 terms) in [`data/rank6_31_q.txt`](data/rank6_31_q.txt). q_1 has one monomial for each nonempty set of variables: x_1^31, x_1 x_2^30, x_1 x_2^2 x_3^28, …, and finally x_1 x_2^2 x_3^4 x_4^8 x_5^8 x_6^8. q_1 + q_2 has 36 terms, all using all six variables.
- Ext_A^{6,37} is 1-dimensional, spanned by h_0^5 h_5.
- So Tr_6 has a kernel. Write e_1, e_2 for the classes dual to [q_1], [q_2]. Then Tr_6(e_1) = h_0^5 h_5 and Tr_6(e_2) = 0. So the transfer is onto in this bidegree, and its kernel is exactly the line through e_2.
- A small representative of e_2 is the A-annihilated element z in [`data/tr6_31_kernel_witness.txt`](data/tr6_31_kernel_witness.txt). It has 2,872 terms and was found by Gemini's independent computation (below). φ_6(z) has 106 terms and is the boundary of 49 words of Λ (one of several choices; [`data/tr6_31_kernel_boundary.txt`](data/tr6_31_kernel_boundary.txt)).

**Degrees 33 and 35.**

- dim (QP_6)_33 = 13,102 and dim (QP_6)_35 = 12,642.
- In each degree the GL_6-invariants form a line. It is spanned by the class of q in [`data/rank6_33_q.txt`](data/rank6_33_q.txt) (48 terms) and [`data/rank6_35_q.txt`](data/rank6_35_q.txt) (170 terms). Every term uses all six variables.
- Ext_A^{6,39} = Ext_A^{6,41} = 0.
- So in these degrees the transfer is the zero map on a nonzero space.

**None of the three classes is a product.** The domains, summed over all ranks, form an algebra, and the transfer respects products. So a product of lower-rank classes could lie in a kernel: nonzero in the domain while the product of the Ext images is zero. [`products.py`](products.py) forms every product of lower-rank classes and pairs it with the invariants. In degree 31 each product is 0 or e_1 + e_2, which maps to h_0^5 h_5. In degrees 33 and 35 every product is 0. So e_2 in degree 31, and the classes in degrees 33 and 35, are not sums of products. Gemini found the same for degree 31.

**How it is checked.**

- [`degree31.py`](degree31.py) and [`zero_transfer.py`](zero_transfer.py) (degrees 33, 35) recompute everything from scratch and write the data files; CI checks that the files are reproduced exactly.
- [`verify_rank6_31.py`](verify_rank6_31.py) and [`verify_zero_transfer.py`](verify_zero_transfer.py) are stand-alone and share no code with the rest of the folder.
  - **Invariance, with nothing left over.** For each invariant and each generator g of GL_6, the data give Steenrod-square terms with g(q) + q = Σ Sq^r(x^z) as polynomials. In degree 31 nothing lies below the minimal spike x^31. In degrees 33 and 35 the leftover monomials below the minimal spike are written out with the χ-trick, u·Sq^r(v) = Σ_j Sq^j(χ(Sq^{r−j})(u)·v).
    - Monomials with exactly one odd exponent: x_i y^2, with y of degree 16 in degree 33 (17 in degree 35). In degree 33, x_i y^2 = Sq^16(x_i y) + Sq^15(x_i^2 y) + Sq^13(x_i^4 y) + Sq^9(x_i^8 y) + Sq^1(x_i^16 y).
    - Degree 35 also has monomials x_a x_b x_c w^4. Here the χ-trick reduces them to the first kind.

    So none of these checks uses Singer's criterion.
  - **Nonzero.** The functionals in the dual files vanish on every Sq^r(x^z): 309,149 checks for the larger one in degree 31, 457,569 in degree 33 and 655,566 in degree 35. Their values on the invariants form an invertible matrix.
- **Ext.** `python ext.py 6 46 6,37 6,39 6,41` gives dim Ext^{6,37} = 1 and dim Ext^{6,39} = dim Ext^{6,41} = 0 from the minimal resolution. H^6 of the lambda algebra gives the same in stems 31, 33 and 35.
- **Transfer in degree 31.** The method is the one used for degree 36 above.
  - [`data/tr6_31_boundary.txt`](data/tr6_31_boundary.txt) gives 637 words of Λ whose boundary is φ_6(f_1 + f_2), where f_1 + f_2 represents e_2.
  - [`data/tr6_31_cocycle.txt`](data/tr6_31_cocycle.txt) gives a functional (6 words) that vanishes on boundaries and is 1 on φ_6(f_1), where f_1 = a_1^(31) represents e_1 + e_2.
  - Images of f_1 and f_1 + f_2 under the generators of GL_6 give the same classes.
- **Second opinion.** Gemini was given only the task: degree 31, six variables, with its own code. It obtained the same results:
  - dim (QP_6)_31 = 9492;
  - an invariant plane spanned by q_1 and q_1 + q_2;
  - Ext_A^{6,37} = 1, both from its own lambda algebra and from a separate cobar resolution;
  - Tr_6 of rank 1.

  Its stand-alone checker passes on our machine, and its witness z passes ours. Its report is [`review/gemini-rank6-31-independent.md`](review/gemini-rank6-31-independent.md).

Not refereed by a person.

## Six variables, degree 40: Phúc's second counterexample checks out

Phúc ([arXiv:2612.04865](https://arxiv.org/abs/2612.04865), posted 3 December 2026) states that in degree 40 the domain of Tr_6 is 2-dimensional and Tr_6 is neither injective nor surjective. He gives explicit A-annihilated representatives u_ζ (28,766 terms) and u_η (62 terms) of a basis of the domain, in a Zenodo archive ([10.5281/zenodo.22868522](https://doi.org/10.5281/zenodo.22868522)). He finds Tr_6([u_ζ]) = 0 and Tr_6([u_η]) = h_0 h_3 p_0, while Ext_A^{6,46} is 2-dimensional, spanned by h_5 Ph_1 and h_0 h_3 p_0.

[`phuc40.py`](phuc40.py) checks this with our code only, in about 20 seconds.

- **The domain.** dim (QP_6)_40 = 23,869, and the GL_6-invariants form a plane, as in his paper. `python phuc40.py invariants` recomputes both (about 30 minutes and 8 GB) and writes our basis q_1, q_2 to [`data/rank6_40_q.txt`](data/rank6_40_q.txt).
- **His representatives.** u_ζ and u_η ([`data/phuc40_dual.txt`](data/phuc40_dual.txt), copied from his archive, CC BY 4.0) are A-annihilated. Their pairings with q_1, q_2 form the identity matrix, so they represent a basis of the domain.
- **The transfer.** In our lambda algebra, φ_6(u_ζ) (932 terms) is a boundary and φ_6(u_η) (3 terms) is not. The boundaries in Λ^6_40 have rank 13,124, the number in his paper.
- **Ext.** Our minimal resolution gives dim Ext_A^{6,46} = 2.

So Tr_6 has rank 1 in this bidegree: its kernel is the line of [u_ζ], and it is not onto. In addition, [`products.py`](products.py) finds that the products of lower-rank classes span only the line of [u_η], which is itself the product a^(0) a^(7) p in his notation. So the kernel class is not a product.

## Scanning degree by degree (new)

[`scan.py`](scan.py) treats one degree n at a time. It computes dim (QP_k)_n and a basis of the GL_k-invariants with spike.py, then A-annihilated classes dual to them, then the rank of Tr_k on these classes in the lambda algebra. Tr_k is injective in degree n exactly when that rank equals the number of invariants. Ext comes from the minimal resolution of [`ext.py`](ext.py) in every degree (`python ext.py 7 66`), and also from H^k of the lambda algebra where that is small enough; the two agree in all 206 degrees where both were computed. The results are in [`scan/`](scan/), one JSON line per degree.

| Rank | Degrees | Tr_k not injective in degrees | Tr_k not onto in degrees |
|---|---|---|---|
| 2 | 1–45 | none | none |
| 3 | 1–45 | none | none |
| 4 | 1–45 | none | 20, 44 |
| 5 | 1–93 | none | 9, 11, 23, 51, 83 |
| 6 | 1–50 | 31, 33, 35, 36, 39, 40, 41 | 10, 11, 26, 40, 42 |
| 7 | 1–39 | 32, 33, 36, 37, 38 | 11, 23, 26 |

In ranks 5, 6 and 7 the degrees above 61, 35 and 25 come from [`fast/`](fast/); see the section on it below. In rank 5 we know Ext only through degree 92. "Not onto" lists the degrees where Ext_A^{k,k+n} is larger than the image. Among these are Singer's Ph_1 (rank 5, degree 9), Quỳnh's Ph_2 (rank 5, degree 11), g_1 and g_2 (rank 4, degrees 20 and 44; Bruner–Hà–Hưng), and h_1 Ph_1 (rank 6, degree 10; Chơn–Hà).

In six variables, the degrees with a nonzero domain or nonzero Ext:

| n | dim (QP_6)_n | invariants (domain) | rank of Tr_6 | dim Ext^{6,6+n} | |
|---|---|---|---|---|---|
| 10 | 945 | 0 | 0 | 1 | not onto |
| 11 | 1,205 | 0 | 0 | 1 | not onto |
| 14 | 1,660 | 1 | 1 | 1 |  |
| 15 | 2,184 | 1 | 1 | 1 |  |
| 16 | 2,451 | 1 | 1 | 1 |  |
| 17 | 3,135 | 1 | 1 | 1 |  |
| 20 | 4,622 | 1 | 1 | 1 |  |
| 23 | 8,444 | 1 | 1 | 1 |  |
| 26 | 9,765 | 0 | 0 | 1 | not onto |
| 30 | 9,121 | 1 | 1 | 1 |  |
| 31 | 9,492 | 2 | 1 | 1 | **not injective** |
| 32 | 10,918 | 1 | 1 | 1 |  |
| 33 | 13,102 | 1 | 0 | 0 | **not injective** |
| 34 | 15,177 | 1 | 1 | 1 |  |
| 35 | 12,642 | 1 | 0 | 0 | **not injective** |

dim (QP_6)_n agrees with the literature where we found it: 945 in degree 10 and 9765 in degree 26 ([arXiv:2412.02494](https://arxiv.org/abs/2412.02494)), 1205 in degree 11 (Mothebe, Kaelo and Ramatebele, as cited there), 2184 in degree 15 and 14,574 in degree 36 (arXiv:2509.09455), and 23,869 in degree 40 (arXiv:2612.04865). So do the invariant counts in degrees 17, 26, 36 and 40.

## Five variables: the transfer in Sum's degrees 20, 44 and 92 (new)

Singer's conjecture is open in five variables. Sum ([arXiv:2408.06669](https://arxiv.org/abs/2408.06669) v3) ends his introduction with a prediction about the degrees n_d = 2^{d+3} + 2^{d+2} − 4, that is 20, 44, 92, 188, …. In degree n_d the class g_d lies in Ext_A^{4, n_d + 4}, and h_0 g_d lies in Ext_A^{5, n_d + 5}. He predicts that h_0 g_d is not in the image of the transfer for d ≥ 2. From this he states Conjecture 1.7: Singer's conjecture for Tr_5 fails in degrees 44 and 92.

**We find the opposite.** In each of the degrees 20, 44 and 92:

- the GL_5-invariants of (QP_5)_n form a line, as Sum states for degrees 44 and 92 (dim (QP_5)_n = 641, 1426 and 1706);
- Tr_5 sends the dual class to h_0 g_d, which is not zero.

So Tr_5 is injective in these degrees, and h_0 g_2 and h_0 g_3 are in its image. Ext_A^{5,25}, Ext_A^{5,49} and Ext_A^{5,97} are one-dimensional (minimal resolution; `python ext.py 5 97` takes a few hours), so in all three degrees Tr_5 is an isomorphism.

**How.** [`fast/h0g.py`](fast/h0g.py) works in the lambda algebra, in about a minute.

- H^4(Λ) in stem 20 is one-dimensional, spanned by g_1. A cycle representing it has four words: c_1 = λ_3λ_5λ_9λ_3 + λ_5λ_3λ_5λ_7 + λ_5λ_9λ_3λ_3 + λ_6λ_6λ_5λ_3, in the ordering of Λ used above.
- The doubling map λ_I ↦ λ_{2I+1} commutes with the differential (checked on all words of length ≤ 4 in stems below 24; it is the standard model of Sq^0). It sends c_1 to c_2 and c_2 to c_3. H^4 is one-dimensional in stems 44 and 92 as well (for stem 92, `python fast/lambda_ext_c.py 4 92`), so c_2 and c_3 represent g_2 and g_3.
- λ_0·c_d is not a boundary, so h_0 g_d ≠ 0.
- Let f be the A-annihilated element dual to the invariant (40, 478 and 6914 terms). Then φ_5(f) + λ_0·c_d is a boundary, so Tr_5([f]) = h_0 g_d.

The degree-92 test eliminates the 27,364-dimensional space of boundaries in Λ^5_92 (348,544 words) with the C engine below.

**Products.** In degree 20 the invariant is a product: a^(3) times the four-variable class of degree 17, whose transfer is e_0. So Tr_5 sends it to h_2 e_0, which equals h_0 g_1. In degrees 44 and 92 no product of lower-rank classes is nonzero on the invariant (6 and 8 products, [`fast/products_fast.py`](fast/products_fast.py)), so these classes are new in rank 5.

**Kameko's Sq^0.** Doubling every exponent and adding one, a^(z) ↦ a^(2z+1), sends A-annihilated classes of degree n to degree 2n + 5 and commutes with GL_5, and Tr_5 turns it into Sq^0 on Ext (λ_i ↦ λ_(2i+1) in Λ). [`fast/h1g.py`](fast/h1g.py) applies it to the classes of degrees 20 and 44 and checks that Tr_5 sends the results, in degrees 45 and 93, to h_1 g_2 and h_1 g_3, which are not zero. So h_1 g_2 and h_1 g_3 are in the image of Tr_5 too. In degree 93 the domain is 2-dimensional, and its image is spanned by h_1 g_3 and h_0^2 h_4^2 h_6 (the transfer of the spike x_1^15 x_2^15 x_3^63).

**Which classes Tr_5 misses.** Through degree 92, Tr_5 fails to be onto in degrees 9, 11, 23, 51 and 83, and in each of them the missing part is one-dimensional. In degrees 9 and 11 it is Ph_1 and Ph_2. In the other three it is a product h_j g_d: [`fast/hg.py`](fast/hg.py) represents h_j g_d by λ_(2^j−1)·c_d and checks every such product up to stem 92.

- Tr_5 misses h_2 g_1 (degree 23), h_5 g_1 = h_3 g_2 (degree 51) and h_6 g_1 (degree 83). These are not zero. In degrees 23 and 51 the domain is zero. In degree 83 it is a line, and its transfer is a different class.
- Tr_5 hits h_1 g_1, h_4 g_1, h_2 g_2 and h_5 g_2 (degrees 21, 35, 47 and 75), as well as h_0 g_d and h_1 g_2 above. h_3 g_1 and h_4 g_2 are zero.
- Hưng ([Trans. AMS 357 (2005)](https://doi.org/10.1090/S0002-9947-05-03889-4)) proved that Tr_5 does not detect the family h_(n+1) g_n, n ≥ 1. Its first two members are h_2 g_1 and h_3 g_2, so the first item agrees with him. Phúc ([arXiv:2612.04865](https://arxiv.org/abs/2612.04865), introduction) reports that Hưng also conjectured h_6 g_1 ∈ Im(Tr_5). The computation above says h_6 g_1 is not in the image. We could not get the full text of Hưng's paper, so we rely on Phúc's account of the conjecture.

**Degree 188 (d = 4).** dim (QP_5)_188 = 1705, and there are no GL_5-invariants, so Tr_5 is injective there for the trivial reason, as Sum expects for d ≥ 4 (`python fast/scan_fast.py 5 188 188 noext`, about 35 minutes). Two consistency checks: the four-variable summands have dimension 55 in all four degrees 20, 44, 92 and 188, as Kameko's isomorphism (QP_4)_{2n+4} ≅ (QP_4)_n requires here; and the five-variable part goes 366, 1151, 1431, 1430, where the drop of one from d = 3 to d = 4 matches Sum's description (the summand he calls (SF~_5)_{n_d} is a line for d = 3 and zero for d ≥ 4).

**Second opinion.** Gemini was given f and q in the three degrees and asked whether Tr_5(f) is zero, without being told our answer. With its own lambda algebra, transfer and minimal resolution, written from scratch in the other ordering of Λ, it found Tr_5(f) = h_0 g_d ≠ 0 in all three degrees, with explicit chains whose boundary is φ_5(f) + λ_0 g_d, and dim Ext^{5,97} = 1. Its report: [`review/gemini-tr5-independent.md`](review/gemini-tr5-independent.md).

## Five variables to degree 125, six variables to degree 61, seven variables to degree 39 (new)

[`fast/`](fast/) is a faster version of the scan. The mathematics is that of [`spike.py`](spike.py) and [`scan.py`](scan.py):

- Singer's criterion;
- columns ordered by weight vector and then exponent vector;
- GL_k-invariants as the common kernel of the three generators;
- the transfer through Chơn and Hà's formula in the lambda algebra.

The difference is that the monomials, the hit elements and the elimination over F_2 are handled in C, with sparse rows. The C files are compiled with `cc` on first use. The engine agrees with the Python scan in all 256 degrees of [`scan/`](scan/) (`python fast/validate_fast.py`, about 6 minutes). The transfer is evaluated one level of Chơn and Hà's recursion at a time ([`fast/lam.py`](fast/lam.py)). The recursion is linear in the tail, so the tails of all the terms of an A-annihilated element are summed (mod 2) before any λ-word is put in admissible form, instead of evaluating the transfer term by term. That gives the same result 50 to 130 times faster (`python fast/validate_phi.py` compares the two). In degree 95 of five variables, where the two classes have 609,114 and 551,100 terms, the term-by-term version did not finish in 6 hours; this one took 99 seconds. The results are in [`fast/results/`](fast/results/), one JSON line per degree.

Five variables, degrees 62 to 125, where the domain or Ext is not zero (degrees 1 to 61 are in the table above; Ext is known only through degree 92, so above that the table lists the degrees where the domain is not zero):

| n | dim (QP_5)_n | invariants | rank of Tr_5 | dim Ext^{5,5+n} | |
|---|---|---|---|---|---|
| 62 | 1,171 | 3 | 3 | 3 |  |
| 63 | 1,141 | 1 | 1 | 1 |  |
| 64 | 1,690 | 1 | 1 | 1 |  |
| 65 | 1,961 | 1 | 1 | 1 |  |
| 67 | 1,487 | 2 | 2 | 2 |  |
| 68 | 1,910 | 1 | 1 | 1 |  |
| 69 | 2,555 | 1 | 1 | 1 |  |
| 70 | 3,170 | 2 | 2 | 2 |  |
| 71 | 2,841 | 1 | 1 | 1 |  |
| 72 | 3,311 | 1 | 1 | 1 |  |
| 75 | 1,117 | 1 | 1 | 1 |  |
| 76 | 1,954 | 1 | 1 | 1 |  |
| 77 | 2,739 | 1 | 1 | 1 |  |
| 78 | 3,295 | 1 | 1 | 1 |  |
| 79 | 3,058 | 1 | 1 | 1 |  |
| 80 | 4,014 | 2 | 2 | 2 |  |
| 81 | 4,836 | 2 | 2 | 2 |  |
| 83 | 2,130 | 1 | 1 | 2 | not onto |
| 84 | 3,565 | 1 | 1 | 1 |  |
| 85 | 4,372 | 3 | 3 | 3 |  |
| 86 | 5,115 | 1 | 1 | 1 |  |
| 87 | 2,630 | 1 | 1 | 1 |  |
| 92 | 1,706 | 1 | 1 | 1 |  |
| 93 | 2,511 | 2 | 2 | — |  |
| 95 | 2,661 | 2 | 2 | — |  |
| 96 | 3,875 | 1 | 1 | — |  |
| 99 | 1,894 | 1 | 1 | — |  |
| 100 | 3,286 | 1 | 1 | — |  |
| 101 | 4,472 | 1 | 1 | — |  |
| 103 | 2,856 | 1 | 1 | — |  |
| 104 | 4,805 | 1 | 1 | — |  |
| 109 | 3,225 | 1 | 1 | — |  |
| 111 | 2,201 | 1 | 1 | — |  |

So Tr_5 is injective in every degree from 1 to 125, and also in degree 188. Singer's conjecture is open in five variables; we found no counterexample. Ext_A^{5,5+n} comes from the minimal resolution for n ≤ 92 (`python ext.py 5 97`, a few hours); in degree 93 the rank of Tr_5 shows that it is at least 2. Above degree 92 we computed only the domain and the rank of Tr_5. In 23 of the 32 degrees from 94 to 125 there are no invariants. In six of these (106, 114, 118, 120, 121 and 122) even (QP_5)_n = 0, as Wood's theorem says it must be when μ(n) > 5.

**Beyond the scan: Kameko's degrees.** When μ(N) = 5 and N = 2m + 5, Kameko's squaring a^(z) ↦ a^(2z+1) maps the domain in degree m isomorphically onto the domain in degree N, and Tr_5 turns it into Sq^0 on Ext (λ_i ↦ λ_(2i+1) in Λ). So Tr_5 is injective in degree N exactly when it is injective in degree m and Sq^0 is injective on its image there. [`fast/kameko5.py`](fast/kameko5.py) checks this in the lambda algebra. Tr_5 is injective in degrees 99 (47), 103 (49), 111 (53), 139 (67), 147 (71), 163 (79), 167 (81), 175 (85), 177 (86) and 195 (95) (the degree m in brackets), and, squaring twice, in degrees 155 (35), 171 (39) and 179 (41). In the Kameko degrees 105, 107, 113, 115, 117, 119, 123, 151, 153, 169, 181, 183 and 187 the domain is a copy of a zero domain. So Tr_5 is injective in every degree up to 197 where μ = 5.

Six variables, degrees 36 to 61 (degrees 1 to 35 are in the table above):

| n | dim (QP_6)_n | invariants | rank of Tr_6 | dim Ext^{6,6+n} | |
|---|---|---|---|---|---|
| 36 | 14,574 | 2 | 1 | 1 | not injective (Phúc) |
| 37 | 16,980 | 1 | 1 | 1 |  |
| 38 | 20,867 | 2 | 2 | 2 |  |
| 39 | 21,478 | 1 | 0 | 0 | **not injective** |
| 40 | 23,869 | 2 | 1 | 2 | not injective, not onto (Phúc) |
| 41 | 27,889 | 1 | 0 | 0 | **not injective** |
| 42 | 30,310 | 0 | 0 | 1 | not onto |
| 44 | 23,661 | 1 | 1 | 1 |  |
| 45 | 26,263 | 1 | 1 | 1 |  |
| 46 | 31,788 | 1 | 1 | 1 |  |
| 47 | 29,078 | 1 | 1 | 1 |  |
| 48 | 34,448 | 1 | 1 | 1 |  |
| 49 | 38,562 | 1 | 1 | 1 |  |
| 50 | 44,260 | 1 | 1 | 1 |  |
| 51 | 31,017 | 1 | 1 | 1 |  |
| 52 | 37,422 | 1 | 1 | 1 |  |
| 54 | 46,816 | 1 | 1 | 1 |  |
| 58 | 9,765 | 0 | 0 | 1 | not onto |
| 61 | 22,665 | 1 | 1 | 2 | not onto |

Through degree 61, Tr_6 fails to be injective in exactly the degrees 31, 33, 35, 36, 39, 40 and 41.

**Kameko's degrees for six variables.** The argument for five variables works here too: when μ(N) = 6 and N = 2m + 6, Kameko's squaring maps the domain in degree m isomorphically onto the domain in degree N. Up to degree 128 these degrees are 58, 90, 106, 114, 118, 120 and 122. In 58 the scan finds no invariants, and 90, 118, 120 and 122 are copies of zero domains (degrees 42, 56, 57 and 58). Degrees 106 and 114 are copies of the lines in degrees 50 and 54. For these two, [`fast/sq0_chain.py`](fast/sq0_chain.py) computes φ_6 of the squared class directly and finds that it is not a boundary in Λ^6_106, respectively Λ^6_114, so this does not use the theorem that Sq^0 commutes with the transfer. So Tr_6 is injective in every degree up to 128 where μ = 6.

**Squaring the kernel classes of degrees 40 and 41.** Squaring sends the kernel class of degree 40 to degree 86 = 2·40 + 6, and the kernel class of degree 41 to degree 88. [`fast/sq0_chain.py`](fast/sq0_chain.py) finds that Tr_6 kills both squares: φ_6 of each is a boundary, in Λ^6_86 and Λ^6_88. That is half of what a counterexample needs: if a square is also nonzero in the domain, Tr_6 is not injective in that degree. Then, because μ = 6 from the next doubling on (178, 362, … and 182, 370, …), Kameko's isomorphisms and the theorem that Sq^0 commutes with the transfer (Minami; Chơn) would carry it to infinitely many degrees. Phúc ([arXiv:2612.04865](https://arxiv.org/abs/2612.04865)) describes the same family 23·2^s − 6 (17, 40, 86, 178, …) and leaves degree 86 for later work. Whether the squares are nonzero needs the GL_6-invariants in degrees 86 and 88, which we have not computed yet; [`cloud/`](cloud/README.md) is set up to compute them, with [`fast/sq0_pair.py`](fast/sq0_pair.py) to read off the answer.

Seven variables, degrees 26 to 39 (degrees 1 to 25 are covered by the scan above):

| n | dim (QP_7)_n | invariants | rank of Tr_7 | dim Ext^{7,7+n} | |
|---|---|---|---|---|---|
| 26 | 70,505 | 0 | 0 | 1 | not onto |
| 29 | 70,106 | 1 | 1 | 1 |  |
| 30 | 81,712 | 1 | 1 | 1 |  |
| 31 | 89,076 | 1 | 1 | 1 |  |
| 32 | 101,912 | 2 | 1 | 1 | **not injective** |
| 33 | 118,552 | 2 | 1 | 1 | **not injective** |
| 35 | 130,965 | 1 | 1 | 1 |  |
| 36 | 150,044 | 1 | 0 | 0 | **not injective** |
| 37 | 170,478 | 3 | 2 | 2 | **not injective** |
| 38 | 200,907 | 2 | 1 | 1 | **not injective** |
| 39 | 212,290 | 1 | 1 | 1 |  |

**New counterexamples.** In six variables, degrees 39 and 41: the invariants form a line and Ext is 0. In seven variables, degrees 32, 33, 36, 37 and 38: the invariants have a larger dimension than Ext. We have not found any seven-variable degree computed in the literature.

| | dim (QP_k)_n | invariants (terms) | dim Ext^{k,k+n} | certificate files |
|---|---|---|---|---|
| k = 6, n = 39 | 21,478 | 1 (117) | 0 | [`data/rank6_39_*`](data/) |
| k = 6, n = 41 | 27,889 | 1 (428) | 0 | [`data/rank6_41_*`](data/) |
| k = 7, n = 32 | 101,912 | 2 (146, 976) | 1 | [`data/rank7_32_*`](data/) |
| k = 7, n = 33 | 118,552 | 2 (1022, 1644) | 1 | [`data/rank7_33_*`](data/) |
| k = 7, n = 36 | 150,044 | 1 (4534) | 0 | [`data/rank7_36_*`](data/) |
| k = 7, n = 37 | 170,478 | 3 (3870, 280, 11,862) | 2 | [`data/rank7_37_*`](data/) |
| k = 7, n = 38 | 200,907 | 2 (791, 1261) | 1 | [`data/rank7_38_*`](data/) |

**Where the seven-variable kernels come from.** The domains of the transfers, summed over all ranks, form an algebra, and the transfer respects products. [`fast/products_fast.py`](fast/products_fast.py) forms every product of lower-rank classes and pairs it with the invariants.

- Degree 32. Write a^(1) for the one-variable class with Tr_1(a^(1)) = h_1, and e_2 for the six-variable kernel class of degree 31 (section above). The product a^(1)·e_2 is not zero in the domain, and its transfer is h_1·0 = 0. So the kernel is the line of a^(1)·e_2.
- Degree 33. Write a^(0) for the class with Tr_1(a^(0)) = h_0, and e for the class spanning the six-variable domain in degree 33. The product a^(0)·e is not zero in the domain, and its transfer is h_0·0 = 0, so it lies in the kernel.
- Degree 36. The domain is a line. It is spanned by a^(0) times a class of the six-variable domain in degree 36 (Phúc's degree), and also by a^(1) times the class spanning the six-variable domain in degree 35. Ext_A^{7,43} = 0, so its transfer is 0.
- Degree 37. The domain (dimension 3) is spanned by products. Write u for the class spanning the kernel of Tr_6 in degree 36 (Phúc's degree). The product a^(1)·u is not zero in the domain, and its transfer is h_1·0 = 0, so the kernel of Tr_7 is the line of a^(1)·u. (At the chain level, φ_7(a^(1)·u) = φ_6(u)·λ_1 exactly, and φ_6(u) is a boundary.)
- Degree 38. The domain has dimension 2 and Tr_7 has rank 1, so the kernel is a line. Only one product of lower-rank classes is nonzero in the domain: a^(0)·b, where b is a class of the six-variable domain in degree 38. In particular a^(3) and a^(7) times the six-variable kernel classes of degrees 35 and 31 are zero there. The transfer of a^(0)·b is h_0·Tr_6(b), which is not zero (φ_6(b)·λ_0 is not a boundary). So the kernel in degree 38 is not a product. It is the first seven-variable kernel we have found that does not come from six variables.

In six variables the picture is different: the degree-39 kernel class is not a product. All 13 products of lower-rank classes in that degree vanish on the invariant.

**How it is checked.**

- **Certificates.** [`fast/certify.py`](fast/certify.py) eliminates over all monomials, without Singer's criterion, and keeps track of how each pivot was formed. For each invariant q and each generator g of GL_k it writes terms with g(q) + q = Σ Sq^r(x^z) exactly. It also writes A-annihilated functionals that vanish on every Sq^r(x^z) and whose values on the invariants form an invertible matrix. [`verify_invariants.py`](verify_invariants.py) checks these files stand-alone, like the earlier checkers; it shares no code with the rest of the folder. The invariance and functional files are gzipped (up to 13 MB each).
- **Ext** comes from the minimal resolution. In the counterexample degrees, H^k of the lambda algebra gives the same: H^6 = 0 in stems 39 and 41, and H^7 = 1, 1, 0, 2 and 1 in stems 32, 33, 36, 37 and 38 ([`fast/lambda_ext_c.py`](fast/lambda_ext_c.py)).
- **CI** recomputes degrees 39 and 41 in six variables from scratch, checks that the certificates are reproduced, checks all the certificates above, recomputes Tr_7 in degree 32 and Tr_5 in degrees 20, 44 and 92, and runs `fast/h0g.py`, `fast/h1g.py` and `fast/hg.py`.

## Other recent values

| Claim | Where | Result here |
|---|---|---|
| dim (QP_5)_33 = 1322; the GL_5-invariants form a line | Phúc, [arXiv:2511.11745](https://arxiv.org/abs/2511.11745) | confirmed |
| dim (QP_5)_44^{GL_5} = 1 | Sum, arXiv:2408.06669 v3, Introduction | confirmed (dim (QP_5)_44 = 1426) |
| dim (QP_5)_49 = 2856, weight-(3,3,2,2,1) summand 1891 (correcting earlier values of N. K. Tín); the GL_5-invariants form a line | Phúc, [arXiv:2607.20566](https://arxiv.org/abs/2607.20566) | confirmed. Also dim (QP_5)_22 = 965 = 2856 − 1891, consistent with that summand being Kameko's kernel |
| dim (QP_5)_92 = 1706 (Tín; Phúc, by computer); a nonzero invariant exists | Sum, arXiv:2408.06669 v3, Introduction | confirmed: 1706, and the invariants form a line |
| dim (QP_5)_71 = 2841 | Phúc, [arXiv:2511.11745](https://arxiv.org/abs/2511.11745) | confirmed with [`fast/`](fast/) (about 6 minutes); the invariants form a line |
| Tr_5 is an isomorphism in degrees 20 and 30: the invariants form a line, and Ext_A^{5,25} = ⟨h_0 g_1 = h_2 e_0⟩, Ext_A^{5,35} = ⟨h_0^3 h_4^2⟩ | Sum, [arXiv:2408.15120](https://arxiv.org/abs/2408.15120) v2 | confirmed: in both degrees the invariants form a line, Ext is one-dimensional, and Tr_5 has rank 1 |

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

Python 3, standard library only; [`fast/`](fast/) also needs a C compiler (`cc`), which it calls on first use. Times and peak memory on a laptop.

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
| `python ext.py 6 46 [s,t …]` | dim Ext_A^{s,t} for s ≤ 6, t ≤ 46; each requested s,t is printed even when it is 0 | 3 s |
| `python lambda_transfer.py validate` | the lambda algebra and the transfer formula against Ext and known results | 30 s |
| `python lambda_transfer.py 36` | Tr_6 in degree 36: (ε_1, ε_2) = (0, 1); writes the two certificates | 65 s, 1 GB |
| `python certificates.py sum108` / `phuc36` | regenerate the certificate files | 15 s / 3 min |
| `python degree31.py` | six variables, degree 31: 9492, the invariant plane, Tr_6(e_1) = h_0^5 h_5 and Tr_6(e_2) = 0; writes its data files | 4 min, 2 GB |
| `python verify_rank6_31.py` | the degree-31 certificates and the witness z, stand-alone | 10 s |
| `python zero_transfer.py 33` / `35` | degrees 33 and 35: 13,102 / 12,642 and the invariant line; writes the certificates | 7 min, 2.5 GB / 23 min, 4.5 GB |
| `python verify_zero_transfer.py 33` / `35` | those certificates, stand-alone | 11 s / 35 s |
| `python phuc40.py` | degree 40: Phúc's representatives through our transfer | 20 s |
| `python phuc40.py invariants` | degree 40: 23,869 and the invariant plane | ~30 min, 8 GB |
| `python products.py 6 N` | which classes of the domain are sums of products of lower-rank classes | 20 min the first time, then about a minute |
| `python scan.py K N1 N2 [ext=LIMIT]` | the scan, appended to `scan/results_K.jsonl` | rank 6, degree 35: 20 min |
| `python fast/validate_fast.py` | the C engine against every degree of `scan/` | 6 min |
| `python fast/validate_phi.py` | the transfer of `fast/lam.py` against the term-by-term one, on random elements and on the domains in `fast/inv/` with at most 50,000 terms | 2 min |
| `python fast/scan_fast.py K N1 N2 [noext] [log]` | dim (QP_K)_n, the invariants and Ext for n = N1..N2, in `fast/results/scan_K.jsonl`; a degree already there is recomputed only if `fast/inv/` lacks it, and must then agree. With `HIT_THREADS=T` the hit matrix is reduced on T threads (same pivots, so the same results; fewer stored entries), `HIT_PROGRESS=S` prints rows done and an estimate of the time left in each stage every S seconds, `log` prints the stages, and `HIT_CKPT=DIR` writes a checkpoint of the hit matrix to DIR every `HIT_CKPT_EVERY` seconds (default 3600) so that rerunning the same command after a crash or a stopped machine resumes from it (same results; the checkpoints are deleted once the degree's invariants are written) | rank 6, degree 50: 3 min; rank 7, degree 37: 18 min, 3 GB; rank 5, degree 94: 2.7 hours. With `HIT_THREADS=6`: rank 6, degree 61: 7.5 min instead of 70 |
| `python fast/transfer_fast.py K N domain`, then `python fast/transfer_c.py K N` | A-annihilated duals of the invariants, then the rank of Tr_K, in `fast/results/transfer_K.jsonl` | rank 7, degree 32: 4 min + 17 s; rank 5, degree 79: 19 min + 21 s |
| `python fast/certify.py K N [DIR]` | the certificates in `data/rankK_N_*` | rank 7, degree 33: 4 min |
| `python verify_invariants.py K N` | those certificates, stand-alone | rank 6: 1–2 min; rank 7: 2–15 min, under 4 GB |
| `python fast/products_fast.py K N [DIR]` | products of lower-rank classes paired with the invariants (read from `DIR/rankK_N_q.txt`, default `data/`), and their transfers | rank 6, degree 39: seconds; rank 7, degree 36: 20 min |
| `python fast/h0g.py` | Tr_5 = h_0 g_d in degrees 20, 44 and 92 (needs the three `domain` runs) | 10 s |
| `python fast/h1g.py` | Tr_5(Sq^0 f) = h_1 g_2, h_1 g_3 in degrees 45 and 93 (needs the `domain` runs for 20 and 44) | 10 s |
| `python fast/kameko5.py 47 49 53` | Tr_5 in Kameko's degrees 99, 103 and 111, from the domains in degrees 47, 49 and 53 (needs their `domain` runs) | 40 s |
| `python fast/sq0_chain.py 6 M` | φ_6 of Kameko's squares of the domain in degree M, at chain level: which are boundaries in stem 2M + 6 (needs the `domain` run for M) | M = 40 or 41: 2 min, 1 GB; M = 50 or 54: 4 to 6 min |
| `python fast/sq0_pair.py 6 M` | the kernel of Tr_6 in degree M, and the pairings of Kameko's squares of the degree-M domain with the invariants in degree 2M + 6 (`NONZERO`: a square of a kernel class survives, so Tr_6 is not injective there) | seconds, after the scans |
| `cloud/aws.sh launch` (see [`cloud/README.md`](cloud/README.md)) | the open scans (degrees 68 to 88) on one AWS instance: it sets itself up, checkpoints, survives stops and resizes, pairs each result, and stops itself when done | days |
| `python fast/hg.py` | every h_j g_d up to stem 92: zero or not, in the image of Tr_5 or not (needs `scan_fast.py` in degrees 21 to 83 and the `domain` runs listed in the script) | 15 s |
| `python fast/lambda_ext_c.py S N` | dim H^S(Λ) in stem N, with the C elimination | S = 4, N = 92: 16 s |

[`data/`](data/) holds the polynomials and monomial lists transcribed by script from the papers' arXiv LaTeX sources (each file says where from), and the certificates.
