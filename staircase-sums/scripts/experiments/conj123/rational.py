"""Rational a0 = p/q: d(T) = #{(m,n) >= 0 : m u + n v <= T} - (T^2 + per T)/(2 vol), u = per q/(p+q), v = per p/(p+q).
Prediction: d(T) = L T (1 - 2{L T})/(2 p q) + O(1), L = (p+q)/per."""
from fractions import Fraction as Fr
from math import floor
def d(T, per, p, q):
    u = Fr(per * q, p + q); v = Fr(per * p, p + q); vol = u * v
    c = sum(1 + floor((T - n * v) / u) for n in range(int(T / v) + 1))
    return c - Fr(T * T + per * T) / (2 * vol)
for per, p, q in [(6, 2, 1), (12, 2, 1), (10, 3, 2), (7, 3, 1), (15, 3, 2)]:
    L = Fr(p + q, per); vol = Fr(per * q, p + q) * Fr(per * p, p + q)
    worst = 0; mn = 10 ** 9
    for T in range(1, 1500):
        dv = d(T, per, p, q); pred = L * T * (1 - 2 * ((L * T) % 1)) / (2 * p * q)
        worst = max(worst, abs(dv - pred)); mn = min(mn, dv)
    print('per %d a0 %d/%d vol %s L %s: max|d - pred| = %.3f, min d over T<1500 = %.2f' % (per, p, q, vol, L, float(worst), float(mn)))
