"""Exact CF of a = (p + sqrtD)/2q and 1/a; Beck's E; compare with Cesaro means of C_a, C_{1/a}, S (exact floors)."""
import sys, math
from math import isqrt, gcd
import numpy as np
def cf(P, Q, D, n):
    s = isqrt(D); out = []
    for _ in range(n):
        a = (P + s) // Q if Q > 0 else -((P + s) // (-Q) + 1)
        out.append(a); P = a * Q - P; Q = (D - P * P) // Q
    return out
def E(c, k):
    qm, qc = 1, c[1]; alt = -c[1]
    for l in range(2, k + 1): qm, qc = qc, c[l] * qc + qm; alt += (-1) ** l * c[l]
    return alt / (12 * math.log(qc))
def run(p, q, M):
    D = p * p - 4 * q * q
    ca = cf(p, 2 * q, D, 401); ci = cf(-p, -2 * q, D, 401)
    Ea, Ei = E(ca, 400), E(ci, 400)
    k = np.arange(1, M + 1, dtype=np.int64); assert M * M * D < 2 ** 62
    s = np.floor(np.sqrt((D * k * k).astype(np.float64))).astype(np.int64)
    for _ in range(3): s = np.where(s * s > D * k * k, s - 1, s); s = np.where((s + 1) * (s + 1) <= D * k * k, s + 1, s)
    fa = (p * k + s) // (2 * q); fi = (p * k - s - 1) // (2 * q)              # floor(k a), floor(k / a)
    # 2q({ka} - 1/2) = p k + sqrt(Dk^2) - 2q fa - q: use float only for the irrational part, cumulative error ~1e-6 at M=1e6
    xa = (p * k - 2 * q * fa) / (2 * q) + np.sqrt(D * 1.0) * k / (2 * q) - 0.5
    xi = (p * k - 2 * q * fi) / (2 * q) - np.sqrt(D * 1.0) * k / (2 * q) - 0.5
    Ca = np.cumsum(xa); Ci = np.cumsum(xi); S = Ca + Ci
    print('r=%d/%d cf(a)=%s... cf(1/a)=%s... E(a)=%+.5f E(1/a)=%+.5f' % (p, q, ca[:9], ci[:9], Ea, Ei))
    for m in (10 ** 4, 10 ** 5, M):
        print('   M=%-8d mean C_a %+.3f vs E(a)logM %+.3f | mean C_1/a %+.3f vs %+.3f | mean S %+.3f' % (m, Ca[:m].mean(), Ea * math.log(m), Ci[:m].mean(), Ei * math.log(m), S[:m].mean()))
# pick even-period r with the largest |E|
cands = []
for q in range(2, 8):
    for p in range(2 * q + 1, 10 * q + 1):
        D = p * p - 4 * q * q
        if gcd(p, q) != 1 or isqrt(D) ** 2 == D: continue
        cands.append((abs(E(cf(p, 2 * q, D, 401), 400)), p, q))
cands.sort(reverse=True)
for _, p, q in cands[:3]: run(p, q, 2 * 10 ** 6)
