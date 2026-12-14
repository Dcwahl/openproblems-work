"""Negative / positive controls for symcheck: contrast case (t not the trace) must FAIL symmetry; Galois pair must pass."""
import random
from weighted import build, PR
import renorm
from fractions import Fraction as Fr
from weighted import build, PR
from symcheck import traces
random.seed(7)
for name, gen, (p, q) in [('golden, t=1/2 (contrast, lam+=1, lam-=0)', (5, Fr(-1, 2), Fr(1, 2)), (1, 2)),
                          ('sqrt2-1, t=1/2 (contrast)', (2, -1, 1), (1, 2)),
                          ('1/4+sqrt2, t=1/2 (Galois pair)', (2, Fr(1, 4), 1), (1, 2))]:
    renorm.GEN = gen
    TS = [random.randrange(2, PR - 1)]
    res = build(p, q, mode='mod', TS=TS); nc = res['nc']
    Ay = [[w.vals[d][0][0] for d in range(nc)] for w in res['words']]
    Ai = [[w.vals[d][0][1] for d in range(nc)] for w in res['words']]
    print(name, 'cells', nc, 'n0', res['n0'], 'L', res['L'], 'charpoly_sym', traces(Ay, nc) == traces(Ai, nc))
renorm.GEN = None
