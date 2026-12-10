"""Transverse Hessian, at the a x 1 rectangle, of rel(Q) = E(Q)/E(R_Q) for the Dirac operator with mass m, where R_Q is the
rectangle with the same area and perimeter as Q (rel = 1 on rectangles; the gradient vanishes there by reflection symmetry).
Usage: python hessian_dirac.py m a1 a2 ..."""
import numpy as np, sys
from dirac import E_upper, rect_of
def rel(Q, m, n):
    a, b = rect_of(Q); return E_upper(Q, m, n) / E_upper(np.array([[0, 0], [a, 0], [a, b], [0, b]]), m, n)
m = float(sys.argv[1])
for a in [float(x) for x in sys.argv[2:]]:
    R0 = np.array([[0, 0], [a, 0], [a, 1], [0, 1]], float)
    D = [np.array([[0, 0], [0, 0], [-1, 0], [1, 0]], float), np.array([[0, 0], [0, 1], [0, -1], [0, 0]], float),
         np.array([[0, 0], [0, 0], [1, 0], [1, 0]], float)]
    n = 32; t = 0.03; H = np.zeros((3, 3)); r = lambda Q: rel(Q, m, n); r0 = r(R0)
    for i in range(3):
        H[i, i] = (r(R0 + t * D[i]) + r(R0 - t * D[i]) - 2 * r0) / t ** 2
        for j in range(i + 1, 3):
            H[i, j] = H[j, i] = (r(R0 + t * (D[i] + D[j])) - r(R0 + t * (D[i] - D[j])) - r(R0 - t * (D[i] - D[j])) + r(R0 - t * (D[i] + D[j]))) / (4 * t * t)
    print(f"m={m} a={a}: rel(R0)-1 = {r0 - 1:.1e}; Hessian eigenvalues {np.round(np.linalg.eigvalsh(H), 4)}", flush=True)
