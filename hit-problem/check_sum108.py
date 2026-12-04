"""Degree 108: compare spike.py's exact computation with N. Sum, arXiv:2408.06669v3.

Sum lists 2184 generators of (QP_5)_108 and proves by hand that 2170 of them are independent; his counterexample to
Singer's conjecture needs dim (QP_5)_108 = 2171 (a value obtained earlier by SageMath and MAGMA computations), so that
one class [p] in the span of his polynomials p_1, ..., p_14 is nonzero and GL_5-invariant.

This script checks, from the exact computation:
  - the weight pieces are 124, 310 and 1736 = 280 + 1456, as in Sum's hand count;
  - the admissible monomials of weight (4,4,4,2,2,1) using all five variables are exactly his a_1, ..., a_1456;
  - none of his remaining candidates a_1457, ..., a_1470 is admissible (a_1462 = x1^15 x2^15 x3^23 x4^17 x5^38 is the
    monomial "b_902" that Phuc, arXiv:2509.09455, reports as strictly inadmissible);
  - every p_j is hit (see also verify_hit_certificates.py, which checks this without any elimination);
  - so dim (QP_5)_108 = 2170 and dim (QP_5)_108^GL_5 = 0.
Usage: python check_sum108.py"""
import os
from hitlib import weight
from spike import SpikeHitSpace, invariants

HERE = os.path.dirname(os.path.abspath(__file__))
def rows(name):
    return [tuple(int(x) for x in l.split()) for l in open(os.path.join(HERE, "data", name))
            if l.strip() and not l.startswith("#") and not l.startswith("p_")]
def blocks(name):
    out, cur = {}, None
    for l in open(os.path.join(HERE, "data", name)):
        l = l.strip()
        if not l or l.startswith("#"): continue
        if l.startswith("p_"): cur = out.setdefault(int(l[2:]), []); continue
        cur.append(tuple(int(x) for x in l.split()))
    return out

H = SpikeHitSpace(5, 108, log=lambda s: None)
adm = {H.mons[i] for i in H.nonpivots()}
pieces = {}
for e in adm: pieces[weight(e)[:6]] = pieces.get(weight(e)[:6], 0) + 1
print("dim (QP_5)_108 =", len(adm), "| weight pieces:", {w: pieces[w] for w in sorted(pieces, reverse=True)})
assert len(adm) == 2170 and pieces == {(4, 4, 4, 4, 3, 0): 124, (4, 4, 4, 4, 1, 1): 310, (4, 4, 4, 2, 2, 1): 1736}

a = rows("sum108_a.txt")
assert len(a) == len(set(a)) == 1470
top5 = {e for e in adm if weight(e)[:6] == (4, 4, 4, 2, 2, 1) and all(e)}
print("admissible, weight (4,4,4,2,2,1), all five variables:", len(top5), "| equal to Sum's a_1..a_1456:", top5 == set(a[:1456]))
assert top5 == set(a[:1456])
extra = [t + 1 for t in range(1456, 1470) if a[t] in adm]
print("Sum's a_1457..a_1470 that are admissible:", extra or "none")
assert not extra and a[1461] == (15, 15, 23, 17, 38)

p = blocks("sum108_p.txt")
zero = [j for j in sorted(p) if H.normal_form(H.project(p[j])) == 0]
print("p_j with zero class:", zero)
assert zero == list(range(1, 15))

inv = invariants(H)
print("dim (QP_5)_108^GL_5 =", len(inv))
assert not inv
print("OK")
