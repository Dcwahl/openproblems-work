"""Certificate that S(n) = C_a(n) + C_{1/a}(n) (a + 1/a = p/q) is unbounded above and below, with exact log rates.

1. Run the renormalisation until the normalised state (A, cell boundaries) repeats exactly: levels n0 < n0 + L.
   The dynamics of normalised states is deterministic, so from n0 on every period composes the cells in the same way:
   cell c at level n0 + (j+1)L is a concatenation of level n0 + jL cells, given by a fixed word w_c.
2. The words are never stored (their length is the return time, which grows like the Perron root). Instead each word
   is kept as a summary: (cnt[d], tot, mx[d], mn[d]) = number of letters d, sum of the base sums, and the max / min
   prefix sum before an occurrence of d. Summaries compose exactly under concatenation.
3. The sums vector s is periodic: A^P s = s (A = letter counts), checked exactly; the period is lengthened to P*L.
4. The prefix maxima obey the exact max-plus recursion M'(c) = max_d (mx_c[d] + M(d)); the minima the min-plus one.
   Iterate exactly until two iterates differ by a constant vector: then the growth per period is an exact rational.
5. Cell 0's excursion is the walk from 0, of length ~ C rho^j with rho the Perron root of A, computed exactly as
   1/(product of the Rauzy scale factors over the period). Hence max_{n<=N} S(n) = (lam+ / log rho) log N + O(1),
   and min likewise. Marked certified only if A is primitive and lam+ > 0 > lam-."""
import sys, math, json, os, threading, time, subprocess
from fractions import Fraction as Fr
import numpy as np
from renorm import Renorm
from qd import QD
NEG = None
class Summ:
    __slots__ = ('cnt', 'tot', 'mx', 'mn')
    def __init__(s, cnt, tot, mx, mn): s.cnt, s.tot, s.mx, s.mn = cnt, tot, mx, mn
    @staticmethod
    def letter(i, nc):
        cnt = [0] * nc; cnt[i] = 1; mx = [None] * nc; mn = [None] * nc; mx[i] = mn[i] = Fr(0)
        return Summ(cnt, None, mx, mn)          # tot filled by bind()
    def __add__(u, v):
        nc = len(u.cnt); mx = list(u.mx); mn = list(u.mn)
        for d in range(nc):
            if v.mx[d] is not None:
                a = u.tot + v.mx[d]; b = u.tot + v.mn[d]
                mx[d] = a if mx[d] is None or a > mx[d] else mx[d]
                mn[d] = b if mn[d] is None or b < mn[d] else mn[d]
        return Summ([x + y for x, y in zip(u.cnt, v.cnt)], u.tot + v.tot, mx, mn)
    def key(s): return (tuple(s.cnt), s.tot, tuple(s.mx), tuple(s.mn))
def watchdog(limit_mb):
    pid = os.getpid()
    def run():
        while True:
            time.sleep(2)
            try: rss = int(subprocess.run(['ps', '-o', 'rss=', '-p', str(pid)], capture_output=True, text=True).stdout.strip() or 0) // 1024
            except Exception: continue
            if rss > limit_mb: sys.stderr.write('watchdog: %d MB > %d MB, exiting\n' % (rss, limit_mb)); os._exit(3)
    threading.Thread(target=run, daemon=True).start()
def find_period(R, maxlev):
    seen = {R.key(): R.level}
    while R.level < maxlev:
        R.step(); k = R.key()
        if k in seen: return seen[k], R.level
        seen[k] = R.level
    return None
def certify(p, q, maxlev=4000, max_iter=3000, debug=False):
    R = Renorm(p, q); per = find_period(R, maxlev)
    if per is None: return {'r': '%d/%d' % (p, q), 'status': 'no period by level %d' % maxlev}
    n0, n1 = per; L = n1 - n0
    R = Renorm(p, q)
    for _ in range(n0): R.step()
    base = list(R.data); nc = len(base); sb = [d[1] for d in base]
    def track():
        R.words = []
        for i in range(nc):
            w = Summ.letter(i, nc); w.tot = sb[i]; R.words.append(w)
    track(); scale = QD(1); P = 0
    while True:                                           # run whole periods until the sums vector repeats
        for _ in range(L): R.step(); scale = scale * R.lam
        P += 1
        if [d[1] for d in R.data] == sb: break
        assert P <= 24, 'sums not periodic'
    Wd = list(R.words)
    for c in range(nc):                                   # summaries reproduce the composed data
        assert Wd[c].tot == R.data[c][1]
        assert max(Wd[c].mx[d] + base[d][2] for d in range(nc) if Wd[c].mx[d] is not None) == R.data[c][2]
        assert min(Wd[c].mn[d] + base[d][3] for d in range(nc) if Wd[c].mn[d] is not None) == R.data[c][3]
    track()                                               # one more lengthened period: same summaries (determinism check)
    for _ in range(L * P): R.step()
    assert [w.key() for w in R.words] == [w.key() for w in Wd]
    Wmax = [{d: Wd[c].mx[d] for d in range(nc) if Wd[c].mx[d] is not None} for c in range(nc)]
    Wmin = [{d: Wd[c].mn[d] for d in range(nc) if Wd[c].mn[d] is not None} for c in range(nc)]
    def cyc(W, v0, op):
        hist = [v0]
        for j in range(1, max_iter + 1):
            v = hist[-1]; nv = [op(pr + v[d] for d, pr in W[c].items()) for c in range(nc)]
            for j1 in range(len(hist) - 1, -1, -1):
                diff = nv[0] - hist[j1][0]
                if all(nv[c] - hist[j1][c] == diff for c in range(nc)): return Fr(diff, j - j1), j1, j - j1
            hist.append(nv)
        raise RuntimeError('no cyclicity')
    lp, j1p, cp = cyc(Wmax, [d[2] for d in base], max)
    lm, j1m, cm = cyc(Wmin, [d[3] for d in base], min)
    if debug: return dict(base=base, Wd=Wd, s=sb, Wmax=Wmax, Wmin=Wmin, lp=lp, lm=lm, nc=nc, n0=n0)
    A2 = np.array([w.cnt for w in Wd], dtype=object)
    B = (A2 > 0).astype(np.int64)
    for _ in range(max(1, math.ceil(math.log2(nc * nc)))): B = ((B @ B) > 0).astype(np.int64)
    primitive = bool(B.all())
    rho_exact = QD(1) / scale                            # scale already covers all L*P steps of the lengthened period
    rho = float(rho_exact)
    ok = primitive and lp > 0 > lm and rho > 1
    return {'r': '%d/%d' % (p, q), 'D': QD.D, 'status': 'certified' if ok else 'computed, no conclusion',
            'n0': n0, 'L': L * P, 'cells': nc, 'lam_plus': str(lp), 'lam_minus': str(lm), 'rho': rho,
            'rho_exact': [str(rho_exact.a), str(rho_exact.b)], 'rate_plus': float(lp) / math.log(rho),
            'rate_minus': float(lm) / math.log(rho), 'cyclic_max': [j1p, cp], 'cyclic_min': [j1m, cm], 'primitive': primitive}
if __name__ == '__main__':
    watchdog(3000)
    for pq in sys.argv[1:]:
        p, q = map(int, pq.split('/')); print(json.dumps(certify(p, q)), flush=True)
