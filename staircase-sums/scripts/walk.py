"""Exact S(n) = C_a(n) + C_{1/a}(n), a = (p+sqrt(D))/(2q), D = p^2-4q^2, a + 1/a = p/q.
q*S(n) is an integer; computed exactly with int64 while (k+1)^2 D < 2^62 (asserted)."""
import numpy as np, sys
def isqrt_vec(x):
    s = np.floor(np.sqrt(x.astype(np.float64))).astype(np.int64)
    for _ in range(3):
        s = np.where(s * s > x, s - 1, s); s = np.where((s + 1) * (s + 1) <= x, s + 1, s)
    return s
def qS_chunk(p, q, k):
    D = p * p - 4 * q * q
    assert (int(k.max()) + 1) ** 2 * D < 2 ** 62, 'int64 overflow: k too large for this D'
    f = isqrt_vec(k * k * D)                     # floor(k sqrt D), exact
    fa = (k * p + f) // (2 * q)                  # floor(k a)
    fb = (k * p - f - 1) // (2 * q)              # floor(k / a)
    return k * p - q * (fa + fb + 1)             # q * g(k)
def walk(p, q, N, chunk=10**7):
    out = []; base = 0; lo = hi = 0; argl = argh = 0
    for s in range(1, N + 1, chunk):
        k = np.arange(s, min(s + chunk, N + 1), dtype=np.int64)
        c = base + np.cumsum(qS_chunk(p, q, k)); base = int(c[-1])
        i, j = int(np.argmin(c)), int(np.argmax(c))
        if c[i] < lo: lo, argl = int(c[i]), int(k[i])
        if c[j] > hi: hi, argh = int(c[j]), int(k[j])
        out.append((int(k[-1]), lo / q, argl, hi / q, argh))
    return out
if __name__ == '__main__':
    N = int(float(sys.argv[1]))
    for pq in sys.argv[2:]:
        p, q = map(int, pq.split('/'))
        D = p * p - 4 * q * q; assert D > 0 and int(D ** .5) ** 2 != D
        res = walk(p, q, N)
        print('r=%s a=%.6f' % (pq, (p + D ** .5) / (2 * q)), ' '.join('N=%.0e:[%g,%g]' % (n, lo, hi) for n, lo, _, hi, _ in res if n in (10**5, 10**6, 10**7, 10**8) or n == N))
