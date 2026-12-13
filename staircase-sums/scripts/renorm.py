"""Exact renormalisation of S(n) = C_a(n) + C_{1/a}(n), where a + 1/a = r = p/q (q >= 2), a = (p + sqrt D)/(2q),
D = p^2 - 4q^2 not a square, and C_x(n) = sum_{k=1}^n ({kx} - 1/2).

Blocks of q terms.  With delta = {q a} = {(p + sqrt D)/2} and a' = 1/a = r - a,
    S(q m) = sum_{t=0}^{m-1} F(t delta),   F(x) = (q+1)p/2 + sum_{j=1}^{q} (floor(x - j a') - floor(x + j a)),
a mean-zero step function with jumps -1 at {-j a} and +1 at {j a'} (j = 1..q-1).

Right Rauzy induction of x -> x + delta keeps 0 as the left end of the inducing interval, which is rescaled to [0,1)
after every step. The induced map is x -> x + (1 - A) on [0, A), x -> x - A on [A, 1). Each cell [u_i, u_{i+1}) of the
current partition carries the excursion of its points until they return: (h, s, M, m) = (length, sum, max prefix sum,
min prefix sum) of F along it, and optionally the excursion as a word in the cells of a chosen earlier level.
The excursion of the leftmost cell starts at 0, so its (h, s, M, m) are (h, S(q h)/1, max_{t<=h} S(q t), min_{t<=h} S(q t))."""
from fractions import Fraction as Fr
from qd import QD
GEN = None   # if set to (D, u, v): alpha = u + v sqrt D, t = p/q arbitrary
GEN2 = None  # if set to (D, delta, [(x_i, w_i)]): rotation delta, F = c + sum w_i 1[x >= x_i] on [0,1), mean zero
def setup(p, q):
    if GEN2 is not None:
        D, delta, jumps = GEN2; QD.D = D
        assert sum(w for _, w in jumps) == 0
        xs = [x.frac() for x, _ in jumps]
        c = -sum(w * (QD(1) - x) for x, (_, w) in zip(xs, jumps))      # c + sum w (1 - x) = 0
        assert c.b == 0; c = c.a
        def F(x): return c + sum(w for xi, (_, w) in zip(xs, jumps) if x >= xi)
        disc = {x.key(): x for x in xs if not (x == QD(0))}
        return delta.frac(), list(disc.values()), F
    from math import gcd, isqrt
    if GEN is None:
        D = p * p - 4 * q * q; QD.D = D
        assert q >= 2 and gcd(p, q) == 1 and D > 0 and isqrt(D) ** 2 != D, 'need p/q in lowest terms, q >= 2, |p/q| > 2, D not a square'
        a = QD(Fr(p, 2 * q), Fr(1, 2 * q))
    else:
        D, u, v = GEN; QD.D = D; assert q >= 2 and gcd(p, q) == 1 and isqrt(D) ** 2 != D
        a = QD(Fr(u), Fr(v))
    ap = QD(Fr(p, q)) - a
    delta = (q * a).frac()
    disc = {}
    for j in range(1, q):
        for x in ((-(j * a)).frac(), (j * ap).frac()): disc[x.key()] = x
    def F(x): return Fr((q + 1) * p, 2) + sum((x - j * ap).floor() - (x + j * a).floor() for j in range(1, q + 1))
    return delta, list(disc.values()), F
def compose(c1, c2):
    h1, s1, M1, m1 = c1; h2, s2, M2, m2 = c2
    return (h1 + h2, s1 + s2, max(M1, s1 + M2), min(m1, s1 + m2))
class Renorm:
    def __init__(s, p, q):
        delta, disc, F = setup(p, q)
        s.p, s.q = p, q
        s.A = QD(1) - delta
        pts = {x.key(): x for x in [QD(0), s.A] + disc}
        s.u = sorted(pts.values(), key=float); s.u.sort(); s.u.append(QD(1))
        s.data = []
        for i in range(len(s.u) - 1):
            v = F((s.u[i] + s.u[i + 1]) / 2); s.data.append((1, v, v, v))
        s.words = None; s.level = 0
    def track_words(s): s.words = [(i,) for i in range(len(s.data))]
    def cell(s, x):
        lo, hi = 0, len(s.u) - 2
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if s.u[mid] <= x: lo = mid
            else: hi = mid - 1
        return lo
    def step(s):
        A = s.A; B = QD(1) - A; u = s.u; W = s.words
        def keep(lo, hi):
            return [(u[i], s.data[i], W[i] if W else None) for i in range(len(u) - 1) if lo <= u[i] < hi]
        def two(lo, hi, shift):        # x in [lo, hi): old excursion at x, then old excursion at x + shift
            pts = {}
            for x in u:
                if lo <= x < hi: pts[x.key()] = x
                if lo + shift <= x < hi + shift: y = x - shift; pts[y.key()] = y
            pts = sorted(pts.values(), key=float); pts.sort()
            out = []
            for x in pts:
                i, j = s.cell(x), s.cell(x + shift)
                out.append((x, compose(s.data[i], s.data[j]), W[i] + W[j] if W else None))
            return out
        if A > B: new = keep(QD(0), A - B) + two(A - B, A, B); lam = A; nA = A - B
        else:     new = two(QD(0), A, B) + keep(A, B); lam = B; nA = A
        s.u = [x / lam for x, _, _ in new] + [QD(1)]
        s.data = [d for _, d, _ in new]; s.words = [w for _, _, w in new] if W else None
        s.A = nA / lam; s.lam = lam; s.level += 1
        assert all(s.u[i] < s.u[i + 1] for i in range(len(s.u) - 1)) and any(x == s.A for x in s.u)
    def key(s): return (s.A.key(), tuple(x.key() for x in s.u))
