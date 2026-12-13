"""Drift mu of the Cesaro mean of the walk from 0: (1/H_j) sum_{N < H_j} S(qN) = mu j + O(1) along the period levels.

Cells carry P = sum_{n=1}^{h} W(n) (sum of the walk values along the excursion) besides (h, s, M, m). Word summaries carry
psd[d] = sum, over occurrences of letter d, of the prefix sum before it; then P'(c) = sum_d cnt_c[d] P(d) + psd_c[d] h(d).
mu = u B v / (rho u.v), B[c][d] = psd_c[d], A[c][d] = cnt_c[d], u, v left/right Perron vectors: the Parry-measure mean of
the prefix weights. The proof in README section 6 shows mu = 0 for every r (Beck's mean formula), and lam- < mu < lam+
unless S is bounded; here mu is computed numerically as a check.  usage: python mean_drift.py 7/2 11/5"""
import sys
from fractions import Fraction as Fr
import numpy as np
import renorm
from renorm import Renorm
from certify import find_period, watchdog
def compose5(c1, c2):
    h1, s1, M1, m1, P1 = c1; h2, s2, M2, m2, P2 = c2
    return (h1 + h2, s1 + s2, max(M1, s1 + M2), min(m1, s1 + m2), P1 + h2 * s1 + P2)
class R5(Renorm):
    def __init__(s, p, q):
        super().__init__(p, q); s.data = [(h, v, M, m, v) for h, v, M, m in s.data]
class S2:
    __slots__ = ('cnt', 'tot', 'psd')
    def __init__(s, cnt, tot, psd): s.cnt, s.tot, s.psd = cnt, tot, psd
    def __add__(u, v):
        return S2([a + b for a, b in zip(u.cnt, v.cnt)], u.tot + v.tot, [a + b + u.tot * c for a, b, c in zip(u.psd, v.psd, v.cnt)])
def drift(p, q, maxlev=4000, debug=False):
    R = Renorm(p, q); n0, n1 = find_period(R, maxlev); L = n1 - n0
    old = renorm.compose; renorm.compose = compose5
    try:
        R = R5(p, q)
        for _ in range(n0): R.step()
        base = list(R.data); nc = len(base); sb = [d[1] for d in base]
        R.words = []
        for i in range(nc):
            cnt = [0] * nc; cnt[i] = 1; R.words.append(S2(cnt, sb[i], [Fr(0)] * nc))
        P = 0
        while True:
            for _ in range(L): R.step()
            P += 1
            if [d[1] for d in R.data] == sb: break
            assert P <= 24, 'sums not periodic'
        Wd = R.words
        for c in range(nc):
            assert sum(Wd[c].cnt[d] * base[d][0] for d in range(nc)) == R.data[c][0]
            assert sum(Wd[c].cnt[d] * base[d][4] + Wd[c].psd[d] * base[d][0] for d in range(nc)) == R.data[c][4]
    finally:
        renorm.compose = old
    if debug: return dict(base=base, Wd=Wd, nc=nc)
    A = np.array([[float(x) for x in w.cnt] for w in Wd]); B = np.array([[float(x) for x in w.psd] for w in Wd])
    ev, V = np.linalg.eig(A); i = np.argmax(ev.real); rho = ev[i].real; v = np.abs(V[:, i].real)
    ev2, U = np.linalg.eig(A.T); i2 = np.argmax(ev2.real); u = np.abs(U[:, i2].real)
    return float(u @ B @ v / (rho * (u @ v)))
if __name__ == '__main__':
    watchdog(3000)
    for pq in sys.argv[1:]:
        p, q = map(int, pq.split('/')); print(pq, 'mu = %.3e' % drift(p, q), flush=True)
