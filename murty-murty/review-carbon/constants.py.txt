"""Constants in murty-murty/proof.md, computed with mpmath.

B = zeta(2)zeta(3)/zeta(6); predicted C = B*zeta(2) (Kai Fan, arXiv:2406.05217, Conj. 4.1).
Density w = 1/((d+s)(d+t)) on the simplex d+s+t <= 1 (d, s, t = log-sizes of d, a, b relative to log x).
  total   = int w over the simplex                       (must equal zeta(2))
  hard    = part with d > max(s, t)
  lost    = part with (1-d)/2 <= max(s, t) < d            (not reached by Theorem 1)
  c0      = B*(zeta(2) - lost)                            (Theorem 1)
Inner t-integrals are done in closed form: int_0^T dt/(d+t) = log((d+T)/d).
`lost` is computed twice, in both orders of integration, as a check.
"""
from mpmath import mp, mpf, quad, log, zeta

mp.dps = 30
B = zeta(2) * zeta(3) / zeta(6)
C = B * zeta(2)
third, half = mpf(1) / 3, mpf(1) / 2

# total: t from 0 to 1-d-s
total = quad(lambda d: quad(lambda s: log((1 - s) / d) / (d + s), [0, 1 - d]), [0, third, half, 1])

# hard: d > s > t (times 2); t from 0 to min(s, 1-d-s)
hard = 2 * quad(lambda d: quad(lambda s: log((d + min(s, 1 - d - s)) / d) / (d + s),
                               [0, min(d, (1 - d) / 2), min(d, 1 - d)]), [0, third, half, 1])

# lost, order d -> s: s in [(1-d)/2, min(d, 1-d)], t in [0, 1-d-s]  (then t <= s automatically)
lost1 = 2 * quad(lambda d: quad(lambda s: log((1 - s) / d) / (d + s), [(1 - d) / 2, min(d, 1 - d)]),
                 [third, half, 1])

# lost, order s -> d: for fixed s, d must satisfy d > s, d >= 1 - 2s, d <= 1 - s; needs s > 1/3? no: s in (0, 1/2)
def lost_s(s):
    lo, hi = max(s, 1 - 2 * s), 1 - s
    if hi <= lo:
        return mpf(0)
    return quad(lambda d: log((1 - s) / d) / (d + s), [lo, hi])
lost2 = 2 * quad(lost_s, [0, third, half])

c0 = B * (zeta(2) - lost1)
print(f"B        = {B}")
print(f"C        = {C}")
print(f"total    = {total}   (zeta(2) = {zeta(2)})")
print(f"hard     = {hard}   share {hard / zeta(2)}")
print(f"lost     = {lost1}   share {lost1 / zeta(2)}")
print(f"lost (other order) = {lost2}")
print(f"captured share of hard = {(hard - lost1) / hard}")
print(f"c0       = {c0}")
print(f"c0 / C   = {c0 / C}")

assert abs(total - zeta(2)) < mpf(10) ** -20, "simplex integral is not zeta(2)"
assert abs(lost1 - lost2) < mpf(10) ** -20, "the two orders of integration disagree"
assert abs(c0 - mpf("3.124613")) < mpf(10) ** -6
print("ALL CHECKS PASSED")
