"""Weighted substitution matrix A_P(y) of PROOF.md Steps 1-3, built with the repo engine (renorm.Renorm) by
tracking, for every level-n0+L cell c and level-n0 letter d, the multiset of prefix sums before each occurrence of d
in w_c (exact dicts, or values mod a prime at y = t^2 and y = t^-2).  No words are expanded."""
import sys, os, resource
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
from fractions import Fraction as Fr
from renorm import Renorm
from qd import QD

class WP:  # exact: polys[d] = {exponent: count}
    __slots__ = ('tot', 'polys')
    def __init__(s, tot, polys): s.tot, s.polys = tot, polys
    def __add__(u, v):
        out = []
        for pu, pv in zip(u.polys, v.polys):
            if not pv: out.append(pu); continue
            d = dict(pu)
            for e, c in pv.items():
                k = e + u.tot; d[k] = d.get(k, 0) + c
            out.append(d)
        return WP(u.tot + v.tot, out)

PR = (1 << 61) - 1
class WM:  # modular: vals[d] = (A_cd(t^2) mod PR, A_cd(t^-2) mod PR) for each t in TS
    __slots__ = ('tot', 'vals')
    TS = None
    def __init__(s, tot, vals): s.tot, s.vals = tot, vals
    def __add__(u, v):
        e2 = 2 * u.tot; assert e2.denominator == 1; e2 = int(e2)
        mult = []
        for t in WM.TS:
            ti = pow(t, PR - 2, PR)
            mult.append((pow(t, e2 % (PR - 1), PR), pow(ti, e2 % (PR - 1), PR)))
        out = []
        for au, av in zip(u.vals, v.vals):
            out.append(tuple(((a0 + m0 * b0) % PR, (a1 + m1 * b1) % PR) for (a0, a1), (b0, b1), (m0, m1) in zip(au, av, mult)))
        return WM(u.tot + v.tot, out)

def build(p, q, mode='exact', TS=None, maxlev=4000):
    R = Renorm(p, q)
    seen = {R.key(): 0}
    while True:
        R.step(); k = R.key()
        if k in seen: n0, n1 = seen[k], R.level; break
        seen[k] = R.level
        assert R.level < maxlev
    L = n1 - n0
    R = Renorm(p, q)
    for _ in range(n0): R.step()
    base = list(R.data); nc = len(base); sb = [d[1] for d in base]
    if mode == 'exact':
        R.words = [WP(sb[i], [({Fr(0): 1} if d == i else {}) for d in range(nc)]) for i in range(nc)]
    else:
        WM.TS = TS
        R.words = [WM(sb[i], [tuple((1, 1) if d == i else (0, 0) for _ in TS) for d in range(nc)]) for i in range(nc)]
    scale = QD(1); P = 0
    while True:
        for _ in range(L): R.step(); scale = scale * R.lam
        P += 1
        if [d[1] for d in R.data] == sb: break
        assert P <= 24, 'sums not periodic'
    return dict(n0=n0, L=L * P, P=P, nc=nc, s=sb, words=R.words, eps=scale, base=base)

def mat_exact(res):
    """A[c][d] = {exponent: count}"""
    return [[dict(w.polys[d]) for d in range(res['nc'])] for w in res['words']]
