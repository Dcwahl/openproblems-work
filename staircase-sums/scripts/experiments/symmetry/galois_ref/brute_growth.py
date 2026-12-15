"""Brute-force walk of S(n) = C_alpha(n) + C_conj(n) in exact int64 arithmetic (q*S(n) is an integer),
alpha = (a + b sqrt D)/c. Reports running max/min of S at decades and max+min (bounded iff c_- = -c_+).
Negative control: golden alpha with shift t = 1/2 (not the trace), S'(n) = sum({k a} - {k a - k/2})."""
import numpy as np, sys, math, json
from fractions import Fraction as Fr
def isqrt_vec(t):
    s = np.floor(np.sqrt(t.astype(np.float64))).astype(np.int64)
    for _ in range(4):
        s -= (s * s > t).astype(np.int64)
        s += ((s + 1) * (s + 1) <= t).astype(np.int64)
    assert np.all(s * s <= t) and np.all((s + 1) * (s + 1) > t)
    return s
def walk(D, u, v, N, shift=None, chunk=10 ** 7):
    c = math.lcm(u.denominator, v.denominator); a = int(u * c); b = int(v * c); assert b > 0
    tr = Fr(2 * a, c) if shift is None else shift      # S(n) = sum_k ({k al} + {k t - k al} - 1) with t
    p, q = tr.numerator, tr.denominator
    assert b * b * D * N * N < 4 * 10 ** 18
    run = 0; mx = -10 ** 18; mn = 10 ** 18; out = []; marks = [10 ** e for e in range(2, 20) if 10 ** e <= N]
    mi = 0
    for st in range(1, N + 1, chunk):
        k = np.arange(st, min(N, st + chunk - 1) + 1, dtype=np.int64)
        s = isqrt_vec(k * k * (b * b * D))
        fa = (k * a + s) // c                     # floor(k alpha)
        if shift is None:
            fb = (k * a - s - 1) // c             # floor(k conj alpha)
            term = k * p - q * (fa + fb + 1)      # q*({k al}+{k al'}-1) = q(k t - fa - fb - 1)
        else:  # {k al} - {k al - k t} = fa' ... = (k al - fa) - (k al - k t - floor(k al - k t)) = k t - fa + floor(k al - k t)
            # floor(k al - k p/q) = floor((q(k a + b k sqrtD) - c k p)/(q c)) = (q*k*a + q*s' - c*k*p)//(q*c), s' = floor(q k b sqrtD)
            s2 = isqrt_vec(k * k * (q * q * b * b * D))
            fl = (q * k * a + s2 - c * k * p) // (q * c)
            term = k * p - q * fa + q * fl
        cs = run + np.cumsum(term); run = int(cs[-1])
        cmx = np.maximum.accumulate(np.maximum(cs, mx)); cmn = np.minimum.accumulate(np.minimum(cs, mn))
        while mi < len(marks) and marks[mi] <= k[-1]:
            j = marks[mi] - st; out.append((marks[mi], Fr(int(cmx[j]), q), Fr(int(cmn[j]), q))); mi += 1
        mx = int(cmx[-1]); mn = int(cmn[-1])
    return out
cases = [((17, Fr(1, 4), Fr(1, 4)), 0.1193481178727279), ((13, Fr(11, 6), Fr(1, 6)), 0.20924648196624504),
         ((5, Fr(1, 3), Fr(1, 8)), 0.34634782020583793), ((3, Fr(1, 4), Fr(1, 4)), 0.09491571468752585),
         ((2, Fr(1, 4), Fr(1, 8)), 0.14182408213831388)]
N = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 8
for (D, u, v), c in cases:
    res = walk(D, u, v, N)
    print(json.dumps(dict(D=D, u=str(u), v=str(v), norm=str(u * u - v * v * D), c_engine=c,
        rows=[(n, str(M), str(m), str(M + m), round(float(M) - c * math.log(n), 3), round(float(m) + c * math.log(n), 3)) for n, M, m in res])), flush=True)
# negative control: golden ratio, t = 1/2 (one-sided: lambda- = 0 < lambda+ = 1)
res = walk(5, Fr(1, 2), Fr(1, 2), N, shift=Fr(1, 2))
print(json.dumps(dict(control='golden, t=1/2', rows=[(n, str(M), str(m), str(M + m)) for n, M, m in res])), flush=True)
