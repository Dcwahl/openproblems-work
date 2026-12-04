"""Checks of the explicit invariant polynomials in two papers of Dang Vo Phuc.
(1) arXiv:2101.11419v17, Thm. 2.8: Re'_4 is a nonzero GL_5-invariant of the weight-(4,1,1,1) graded piece
    of (QP_5)_18, i.e. invariant modulo hit elements plus monomials of lower weight. (It is not invariant in QP_5 itself,
    and the paper does not claim that.)
(2) arXiv:2601.00048v5, Thm. 2.5: (QP_5)_18^GL_5 = <[xi_18]> and (QP_5)_41^GL_5 = <[phi(xi_18) + xi_41]>, where
    phi(u) = x1 x2 x3 x4 x5 u^2. We check that both classes are nonzero and GL_5-invariant; that the invariant spaces
    are one-dimensional is computed independently by gl5_invariants.py."""
import os
from hitlib import HitSpace, weight, gl_generators, act, read_poly
here = os.path.dirname(os.path.abspath(__file__))

H18 = HitSpace(5, 18)
g18 = gl_generators(H18)
Re = [(1,1,1,1,14), (1,1,1,14,1), (1,1,14,1,1), (1,3,1,1,12), (1,3,1,12,1), (1,3,12,1,1), (3,1,1,1,12),
      (3,1,1,12,1), (3,1,12,1,1), (3,5,1,1,8), (3,5,1,8,1), (3,5,8,1,1)]
w = weight(Re[0]); assert all(weight(e) == w for e in Re)
L = min(i for i, e in enumerate(H18.mons) if weight(e) == w)    # columns below L: weight < (4,1,1,1)
v = H18.vec(Re)
c1 = H18.normal_form(v, stop=L) != 0
c2 = all(H18.normal_form(act(H18, g, v) ^ v, stop=L) == 0 for g in g18)
c3 = any(H18.normal_form(act(H18, g, v) ^ v) != 0 for g in g18)
print(f"(1) Re'_4: nonzero mod hit + lower weight: {c1}; invariant mod hit + lower weight: {c2}; "
      f"not invariant mod hit alone: {c3}")

xi18 = read_poly(os.path.join(here, "data", "xi_18.txt"))
v18 = H18.vec(xi18)
d1 = H18.normal_form(v18) != 0
d2 = all(H18.normal_form(act(H18, g, v18) ^ v18) == 0 for g in g18)
print(f"(2) [xi_18]: nonzero in QP_5: {d1}; GL_5-invariant: {d2}", flush=True)
del H18

H41 = HitSpace(5, 41)
g41 = gl_generators(H41)
xi41 = read_poly(os.path.join(here, "data", "xi_41.txt"))
v41 = H41.vec(xi41) ^ H41.vec([tuple(2 * a + 1 for a in e) for e in xi18])
d3 = H41.normal_form(v41) != 0
d4 = all(H41.normal_form(act(H41, g, v41) ^ v41) == 0 for g in g41)
print(f"(2) [phi(xi_18) + xi_41]: nonzero in QP_5: {d3}; GL_5-invariant: {d4}")
assert c1 and c2 and c3 and d1 and d2 and d3 and d4
print("OK")
