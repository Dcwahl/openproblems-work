"""BRIDGE Lemma 7.2(3): det of each one-step weighted matrix M^{(j+1 -> j)}(y) is +-(monomial). Exact, sympy, y = z^2."""
import sys
import sympy as sp
from fractions import Fraction as Fr
from weighted import WP
from renorm import Renorm
z = sp.symbols('z')
for pq in sys.argv[1:]:
    p, q = map(int, pq.split('/'))
    R = Renorm(p, q); L = None
    allmono = True; dets = []
    for j in range(12):
        nc = len(R.data); sb = [d[1] for d in R.data]
        R.words = [WP(sb[i], [({Fr(0): 1} if d == i else {}) for d in range(nc)]) for i in range(nc)]
        R.step()
        M = sp.Matrix(nc, nc, lambda c, d: sum(cnt * z ** int(2 * e) for e, cnt in R.words[c].polys[d].items()))
        dt = sp.factor(sp.simplify(M.det()))
        mono = dt.is_Mul or dt.is_Pow or dt.is_number or dt.is_Symbol
        mono = len(sp.Poly(sp.expand(dt * z ** 200), z).terms()) == 1
        allmono = allmono and mono; dets.append(str(dt))
    print(pq, 'one-step dets monomial:', allmono, dets[:6])
