"""E(alpha) + E(conj alpha) for alpha = (P + sqrt D)/Q, exact continued fractions; also E(alpha) - E(alpha - t) for generic shifts."""
import math, random
from math import isqrt, gcd
from fractions import Fraction as Fr
def cf(P, Q, D, n):
    if (D - P * P) % Q: P, Q, D = P * abs(Q), Q * abs(Q), D * Q * Q      # normalise so Q | D - P^2
    s = isqrt(D); out = []
    for _ in range(n):
        a = (P + s) // Q if Q > 0 else -((P + s) // (-Q) + 1)
        out.append(a); P = a * Q - P; Q = (D - P * P) // Q
    return out
def E(c, k=600):
    qm, qc = 1, c[1]; alt = -c[1]
    for l in range(2, k + 1): qm, qc = qc, c[l] * qc + qm; alt += (-1) ** l * c[l]
    return alt / (12 * math.log(qc))
random.seed(5); worst = 0; n = 0; big = 0
for _ in range(300):
    D = random.choice([2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 19, 21, 22, 23]); Q = random.choice([1, 2, 3, 4, 5, 6, 7, 9, 12]) * random.choice([1, -1]); P = random.randint(-20, 20)
    e1 = E(cf(P, Q, D, 601)); e2 = E(cf(P, -Q, D, 601))   # conj of (P + sqrtD)/Q is (P - sqrtD)/Q = (-P + sqrtD)/(-Q)
    e2 = E(cf(-P, -Q, D, 601))
    worst = max(worst, abs(e1 + e2)); big = max(big, abs(e1)); n += 1
print('Galois pairs: %d tested, max |E(a) + E(conj a)| = %.2e (max |E(a)| = %.3f)' % (n, worst, big))
# generic shift: alpha and alpha - t (t = 1/2): E(alpha) - E(alpha - 1/2), alpha - 1/2 = (2P - Q + 2 sqrtD)/(2Q) = (2P - Q + sqrt(4D))/(2Q)
for (P, Q, D, name) in [(-1, 2, 5, 'golden'), (-1, 1, 2, 'sqrt2-1'), (-1, 1, 3, 'sqrt3-1'), (-2, 1, 7, 'sqrt7-2')]:
    e1 = E(cf(P, Q, D, 601)); e3 = E(cf(2 * P - Q, 2 * Q, 4 * D, 601))
    print('%-8s t=1/2: E(alpha) - E(alpha - t) = %+.4f' % (name, e1 - e3))
