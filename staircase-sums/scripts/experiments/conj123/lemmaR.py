"""Independent check of Lemma R for T up to 10^6 (exact integer arithmetic).
count(K) = #{(m,n)>=0 : m q + n p <= K}, via r(k) = r(k - pq) + 1 (k >= pq).
d(T) = count(floor(L T)) - (T^2 + per T)/(2 vol), L = (p+q)/per, vol = per^2 pq/(p+q)^2.
Prediction: L T (1 - 2{L T})/(2 p q). Report max|d - pred| over dyadic windows (should not grow)."""
from fractions import Fraction as Fr
import numpy as np, sys

def run(per, p, q, Tmax):
    L = Fr(p + q, per); vol = Fr(per * per * p * q, (p + q) ** 2)
    Kmax = int(L * Tmax) + 1
    r = np.zeros(Kmax + 1, dtype=np.int64)
    pq = p * q
    for k in range(min(pq, Kmax + 1)):
        r[k] = sum(1 for m in range(k // q + 1) if (k - m * q) % p == 0)
    for k in range(pq, Kmax + 1):
        r[k] = r[k - pq] + 1
    cnt = np.cumsum(r)
    # exact: use integers scaled by 2*vol.denominator*per*... do it with Fractions on a subsample + float on all
    T = np.arange(1, Tmax + 1, dtype=np.int64)
    num = (p + q) * T; X_floor = num // per; frac = (num % per) / per
    Xf = num / per
    d = cnt[X_floor] - (T.astype(np.float64) ** 2 + per * T) / (2 * float(vol))
    pred = Xf * (1 - 2 * frac) / (2 * pq)
    err = np.abs(d - pred)
    out = []
    lo = 1
    while lo <= Tmax:
        hi = min(2 * lo, Tmax + 1)
        out.append((lo, float(err[lo - 1:hi - 1].max())))
        lo = hi
    # exact spot check with Fractions
    for t in [Tmax, Tmax - 1, Tmax // 3 + 7]:
        X = L * t
        de = int(cnt[int(X)]) - Fr(t * t + per * t, 2) / vol
        pe = X * (1 - 2 * (X - int(X))) / (2 * pq)
        assert abs(float(de - pe) - (d[t - 1] - pred[t - 1])) < 1e-3
    return vol, L, out, float(d.min())

for per, p, q in [(8, 3, 1), (12, 2, 1), (16, 3, 1), (16, 1, 1), (8, 1, 1), (14, 5, 2), (10, 3, 2), (15, 3, 2), (21, 4, 3)]:
    vol, L, out, mn = run(per, p, q, 10 ** 6)
    print(f'per={per} a0={p}/{q} vol={vol} L={L}: max|d-pred| by dyadic window: ' + ' '.join(f'{e:.2f}' for lo, e in out[-6:]) + f' ; min d = {mn:.1f}')
