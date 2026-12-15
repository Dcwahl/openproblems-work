"""Issue 4 (index mismatch k1 vs k2 in the Corollary of Step 5) and issue 3 (Gauss-map chain of Theorem B), exact CF of quadratic a."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from fractions import Fraction as Fr
from qd import QD
def cf(x, n):
    out = []
    for _ in range(n):
        f = x.floor(); out.append(f); x = QD(1) / (x - f)
    return out
def dens(pq):                    # convergent denominators q_0 = 1, q_1 = a_1, ... of [0; pq[0], pq[1], ...]
    q = [1, pq[0]]
    for t in pq[1:]: q.append(t * q[-1] + q[-2])
    return q
def kM(q, M): return max(k for k in range(len(q)) if q[k] <= M)
def alt(pq, k): return sum((-1) ** l * pq[l - 1] for l in range(1, k + 1))   # sum_{l<=k} (-1)^l a_l, pq = [a_1, a_2, ...]
for p, qq in [(61, 9), (43, 7), (48, 5), (7, 2), (51, 25)]:
    D = p * p - 4 * qq * qq; QD.D = D
    a = QD(Fr(p, 2 * qq), Fr(1, 2 * qq)); c = cf(a, 80); a0, rest = c[0], c[1:]
    K = max(c)
    q1 = dens(rest)            # {a} = [0; a1, a2, ...]
    q2 = dens([a0] + rest)     # 1/a = [0; a0, a1, ...]
    rows = []
    for M in (10 ** 3, 10 ** 4, 2 * 10 ** 5, 10 ** 7, 10 ** 12):
        k1, k2 = kM(q1, M), kM(q2, M)
        s = Fr(alt(rest, k1) + alt([a0] + rest, k2), 12)
        rows.append('M=%g k1=%d k2=%d (k2-1-k1=%d) sum of the two alternating sums/12 = %s' % (M, k1, k2, k2 - 1 - k1, s))
    print('r=%d/%d a0=%d K=%d CF=%s...' % (p, qq, a0, K, c[:12]))
    for row in rows: print('   ', row)
import mpmath; mpmath.mp.dps = 50
hp = lambda z: mpmath.mpf(z.a.numerator) / z.a.denominator + mpmath.mpf(z.b.numerator) / z.b.denominator * mpmath.sqrt(QD.D)   # float(QD) cancels badly
# issue 3: Gauss-map chain, 0 <= theta_{i-1} M - M_i < 4 and M_{i+1} >= 1 while M_i >= K + 2
worst = 0
for p, qq in [(61, 9), (43, 7), (7, 2), (51, 25)]:
    D = p * p - 4 * qq * qq; QD.D = D
    a = QD(Fr(p, 2 * qq), Fr(1, 2 * qq)); c = cf(a, 60); K = max(c)
    for y0 in (a.frac(), QD(1) / a):
        for M in list(range(1, 3000, 7)) + [2 * 10 ** 5, 10 ** 9 + 7]:
            y = y0; Mi = M; theta = QD(1); i_count = 0
            while Mi >= K + 2:
                Mn = (y * Mi).floor(); assert Mn >= 1
                theta = theta * y; y = (QD(1) / y).frac(); Mi = Mn; i_count = i_count + 1
                gap = theta * M - Mi; assert gap >= 0 and gap < 4; gv = hp(gap)
                if gv > worst: worst, worst_case = gv, (p, qq, M, i_count)
print('Gauss chain: max theta_{i-1} M - M_i =', mpmath.nstr(worst, 8), 'at (p, q, M, i) =', worst_case, '(< 4), M_{i+1} >= 1 throughout')
