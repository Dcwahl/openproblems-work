"""Exact walk of S(n) = sum_{k<=n} ({k alpha} - {k alpha - k t}) for alpha = (sqrt(D) + c)/d, t = p/q, using integer isqrt.
2q*S is an integer.  Prints running min/max at powers of 10."""
import numpy as np, sys
def isqrt_vec(x):
    s = np.floor(np.sqrt(x.astype(np.float64))).astype(np.int64)
    for _ in range(3):
        s = np.where(s * s > x, s - 1, s); s = np.where((s + 1) * (s + 1) <= x, s + 1, s)
    return s
D, c, d, p, q, N = map(int, sys.argv[1:7])
k = np.arange(1, N + 1, dtype=np.int64); assert N * N * D * q * q < 2 ** 62
f = isqrt_vec(k * k * D)                      # floor(k sqrt D)
# {k alpha} - {k alpha - k t} = -floor(k alpha) + k t + floor(k alpha - k t);  k alpha = (k sqrtD + k c)/d
fa = (f + k * c) // d                          # floor(k alpha)   (k sqrtD irrational)
# floor(k alpha - k p/q) = floor((q k sqrtD + q k c - d k p)/(d q)) = floor((floor(q k sqrtD) + q k c - d k p)/(d q))
fq = isqrt_vec(k * k * D * q * q)
fb = (fq + q * k * c - d * k * p) // (d * q)
g2q = 2 * q * (-fa + fb) + 2 * k * p           # 2q * g(k)
w = np.cumsum(g2q)
for e in range(2, 8):
    n = 10 ** e
    if n > N: break
    print('n<=1e%d: min %s max %s' % (e, w[:n].min() / (2 * q), w[:n].max() / (2 * q)))
