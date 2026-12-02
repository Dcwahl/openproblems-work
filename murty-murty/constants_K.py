"""Constants for upper-bound.md (upper bound K for limsup M2(x)/log x).

  B   = zeta(2) zeta(3) / zeta(6) = 315 zeta(3) / (2 pi^4)
  C   = B zeta(2)                       (Kai Fan's predicted constant; liminf >= C by sharp-lower-bound.md Theorem A)
  V_H = V(H_0) = int_{Delta, max(sigma,tau) <= delta} w,   w = 1/((delta+sigma)(delta+tau))
      = zeta(2) - 2 Li2(1/3) - log3 log(3/2) - log2 log(4/3)          (closed form, upper-bound.md Lemma 7)
  K   = B (zeta(2) + 3 V_H)                                             (Theorem B)

V_H is computed four ways: closed form (mpmath polylog), the 2-d slice integral, the 3-d integral as in
constants.py, and a rigorous interval enclosure (mpmath.iv) of the closed form, with Li2(1/3) and zeta(3)
from truncated series plus explicit tail bounds. K is then enclosed rigorously.
"""
from mpmath import mp, mpf, quad, log, zeta, polylog, pi, iv

mp.dps = 40
z2 = zeta(2)
B = zeta(2) * zeta(3) / zeta(6)
C = B * z2

# (1) closed form
VH_closed = z2 - 2 * polylog(2, mpf(1) / 3) - log(3) * log(mpf(3) / 2) - log(2) * log(mpf(4) / 3)

# (2) slice integral: with s = 1 - sigma, t = 1 - tau, V_H = iint_{s,t<=1, 2s+t>=2, s+2t>=2} ds dt/(s t)
def inner(s):
    lo = max(2 - 2 * s, 1 - s / 2)
    return -log(lo) / s if lo < 1 else mpf(0)
VH_slice = quad(inner, [mpf(1) / 2, mpf(2) / 3, 1])

# (3) 3-d integral (as in ../../constants.py): 2 * int over delta > sigma > tau, t-integral in closed form
third, half = mpf(1) / 3, mpf(1) / 2
VH_3d = 2 * quad(lambda d: quad(lambda s: log((d + min(s, 1 - d - s)) / d) / (d + s),
                               [0, min(d, (1 - d) / 2), min(d, 1 - d)]), [0, third, half, 1])

# total mass check (slice form): iint_{s+t>=1} ds dt/(s t) = zeta(2)
total_slice = quad(lambda s: -log(1 - s) / s, [0, 1])

K = B * (z2 + 3 * VH_closed)

# (4) rigorous enclosure with interval arithmetic
iv.dps = 40
N = 200
li2_third = iv.mpf(0)
for k in range(1, N + 1):
    li2_third += iv.mpf(1) / (iv.mpf(3) ** k * k * k)
# tail sum_{k>N} 3^{-k}/k^2 <= 3^{-N-1}/(N+1)^2 * 3/2
# endpoints computed in outward-rounded interval arithmetic
li2_tail = iv.mpf(3) ** (-N - 1) / (N + 1) ** 2 * iv.mpf(3) / 2
li2_third += iv.mpf([0, li2_tail.b])
zeta3 = iv.mpf(0)
M = 2000
for k in range(1, M + 1):
    zeta3 += iv.mpf(1) / (iv.mpf(k) ** 3)
# tail sum_{k>M} k^{-3} in [1/(2(M+1)^2), 1/(2M^2)]
zeta3 += iv.mpf([(iv.mpf(1) / (2 * (M + 1) ** 2)).a, (iv.mpf(1) / (2 * M ** 2)).b])
ipi = iv.pi
iz2 = ipi ** 2 / 6
iB = 315 * zeta3 / (2 * ipi ** 4)
iVH = iz2 - 2 * li2_third - iv.log(3) * iv.log(iv.mpf(3) / 2) - iv.log(2) * iv.log(iv.mpf(4) / 3)
iK = iB * (iz2 + 3 * iVH)
iC = iB * iz2

print(f"B              = {B}")
print(f"C = B zeta(2)  = {C}")
print(f"V_H closed     = {VH_closed}")
print(f"V_H slice      = {VH_slice}")
print(f"V_H 3-d        = {VH_3d}")
print(f"total (slice)  = {total_slice}   zeta(2) = {z2}")
print(f"V_H / zeta(2)  = {VH_closed / z2}")
print(f"K = B(zeta(2) + 3 V_H) = {K}")
print(f"K / C          = {K / C}")
print(f"interval V_H   = {iVH}")
print(f"interval K     = {iK}")
print(f"interval C     = {iC}")

assert abs(VH_closed - VH_slice) < mpf(10) ** -25
assert abs(VH_closed - VH_3d) < mpf(10) ** -20
assert abs(total_slice - z2) < mpf(10) ** -25
assert abs(B - 315 * zeta(3) / (2 * pi ** 4)) < mpf(10) ** -30
assert iK.a <= K <= iK.b and iVH.a <= VH_closed <= iVH.b
assert iK.b < mpf("4.757715") and iK.a > mpf("4.757713")
print("ALL CHECKS PASSED")

# Informational (not used in the proof): what other factors on the hard range would give.
# A one-dimensional upper-bound sieve of level (db)^theta on the hard range gives factor 2/theta there:
for th, name in [(mpf(1) / 2, "level 1/2 (this proof)"), (mpf(2) / 3, "level 2/3"), (mpf(1), "level 1 (parity floor)")]:
    Kth = B * (z2 + (2 / th - 1) * VH_closed)
    print(f"factor {float(2/th):.3f} on hard range [{name}]: K = {Kth}, K/C = {Kth / C}")
