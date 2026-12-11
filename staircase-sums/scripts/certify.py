"""Certificate that S(n) = C_a(n) + C_{1/a}(n) (a + 1/a = p/q) is unbounded above and below, with exact log rates.

1. Run the renormalisation until the normalised state (A, cell boundaries) repeats exactly: levels n0 < n0 + L.
   The dynamics of normalised states is deterministic, so it is periodic from n0 on, and every period composes the
   cells in the same way: cell c at level n0 + (j+1)L is the concatenation of level n0 + jL cells given by a fixed
   word w_c (checked for two consecutive periods).
2. The vector of excursion sums s satisfies s_{j+1} = A s_j (A = letter counts of the words). If s_1 = s_0 the sums
   are constant; otherwise the period is lengthened until they are.
3. Then the max prefix sums obey the exact max-plus recursion M_{j+1}(c) = max_i [P_i(c) + M_j(w_c[i])], where P_i(c)
   is the sum of s over the first i letters of w_c; the min prefix sums obey the min-plus analogue.
4. Iterating exactly, find j1 < j2 with M_{j2} - M_{j1} = (j2 - j1) lam+ in every coordinate. Applying the recursion to
   both sides shows M_{j + j2 - j1} = M_j + (j2 - j1) lam+ for all j >= j1. Same for m with lam-.
5. Cell 0's excursion is the walk from 0 itself, of length h_j ~ C rho^j with rho the Perron root of A. Hence
   max_{n <= N} S(n) = (lam+ / log rho) log N + O(1) and min_{n <= N} S(n) = (lam- / log rho) log N + O(1)."""
import sys, math, json
from fractions import Fraction as Fr
import numpy as np
from renorm import Renorm, compose
from qd import QD
def find_period(p, q, maxlev=5000):
    R = Renorm(p, q); seen = {R.key(): 0}
    while R.level < maxlev:
        R.step(); k = R.key()
        if k in seen: return seen[k], R.level
        seen[k] = R.level
    return None
def certify(p, q, maxlev=5000, max_iter=2000, debug=False):
    per = find_period(p, q, maxlev)
    if per is None: return {'r': '%d/%d' % (p, q), 'status': 'no period by level %d' % maxlev}
    n0, n1 = per; L = n1 - n0
    R = Renorm(p, q)
    for _ in range(n0): R.step()
    base = list(R.data); nc = len(base)
    R.track_words(); scale = QD(1)
    for _ in range(L): R.step(); scale = scale * R.lam    # product of the Rauzy scale factors over one period
    words = list(R.words)
    for c in range(nc):                                   # the words reproduce the composed data
        d = base[words[c][0]]
        for i in words[c][1:]: d = compose(d, base[i])
        assert d == R.data[c]
    R.track_words()
    for _ in range(L): R.step()
    assert list(R.words) == words                          # same words in the next period
    s = [d[1] for d in base]; P = 1; Wd = [list(w) for w in words]
    def apply(sv, W): return [sum(sv[i] for i in w) for w in W]
    while apply(s, Wd) != s:                              # lengthen the period until the sums are constant
        P += 1; assert P <= 12, 'sums not periodic'
        Wd = [sum((list(words[i]) for i in w), []) for w in Wd]   # one more period of L levels
    Wmax = [dict() for _ in range(nc)]; Wmin = [dict() for _ in range(nc)]
    for c, w in enumerate(Wd):
        pre = Fr(0)
        for i in w:
            Wmax[c][i] = max(Wmax[c].get(i, pre), pre); Wmin[c][i] = min(Wmin[c].get(i, pre), pre); pre += s[i]
    def cyc(W, v0, op):
        hist = [v0]
        for j in range(1, max_iter + 1):
            v = hist[-1]; nv = [op(pr + v[d] for d, pr in W[c].items()) for c in range(nc)]
            for j1 in range(len(hist) - 1, -1, -1):
                diff = nv[0] - hist[j1][0]
                if all(nv[c] - hist[j1][c] == diff for c in range(nc)):
                    return Fr(diff, j - j1), j1, j - j1, hist
            hist.append(nv)
        raise RuntimeError('no cyclicity')
    lp, j1p, cp, hp = cyc(Wmax, [d[2] for d in base], max)
    lm, j1m, cm, hm = cyc(Wmin, [d[3] for d in base], min)
    A2 = np.zeros((nc, nc), dtype=np.int64)
    for c, w in enumerate(Wd):
        for i in w: A2[c, i] += 1
    B = A2 > 0                                             # primitivity: B^k > 0 for k = Wielandt bound nc^2 - 2nc + 2
    for _ in range(max(1, math.ceil(math.log2(nc * nc)))): B = (B.astype(np.int64) @ B.astype(np.int64)) > 0
    primitive = bool(B.all())
    # Exact Perron root: the normalised cell lengths repeat after P*L steps, so the absolute length vector l satisfies
    # l = (prod of scale factors) * A2^T l with l > 0; by Perron-Frobenius rho = 1 / prod.
    rho_exact = QD(1)
    for _ in range(P): rho_exact = rho_exact / scale
    rho = float(rho_exact)
    assert abs(rho / max(abs(np.linalg.eigvals(A2.astype(float)))) - 1) < 1e-9, 'exact and numerical Perron roots differ'
    ok = primitive and lp > 0 > lm and rho > 1
    if debug: return dict(base=base, Wd=Wd, s=s, Wmax=Wmax, Wmin=Wmin, lp=lp, lm=lm, nc=nc, n0=n0)
    return {'r': '%d/%d' % (p, q), 'D': p * p - 4 * q * q, 'status': 'certified' if ok else 'computed, no conclusion',
            'n0': n0, 'L': L * P, 'cells': nc, 'lam_plus': str(lp), 'lam_minus': str(lm), 'rho': rho,
            'rho_exact': [str(rho_exact.a), str(rho_exact.b)], 'rate_plus': float(lp) / math.log(rho),
            'rate_minus': float(lm) / math.log(rho), 'cyclic_max': [j1p, cp], 'cyclic_min': [j1m, cm], 'primitive': primitive,
            'M_left_first': [str(v[0]) for v in hp[:6]], 'm_left_first': [str(v[0]) for v in hm[:6]],
            'h_left_first': h_left(base, Wd, 6)}
def h_left(base, Wd, k):
    h = [d[0] for d in base]; out = [h[0]]
    for _ in range(k - 1):
        h = [sum(h[i] for i in w) for w in Wd]; out.append(h[0])
    return out
if __name__ == '__main__':
    for pq in sys.argv[1:]:
        p, q = map(int, pq.split('/'))
        print(json.dumps(certify(p, q)))
