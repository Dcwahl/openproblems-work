"""Transverse Hessian, at the a x 1 rectangle, of the Antunes-Freitas ratio r(Q) = lambda_D(Q) / (pi^2 (P^2 - 8A)/(4A^2))
(r = 1 on every rectangle). Directions: top side shorter (trapezoid), right side shorter (trapezoid), shear."""
import numpy as np, sys
from dirac import dirichlet_upper, af_bound
def r(Q, n): return dirichlet_upper(Q, n) / af_bound(Q)
for a in [float(x) for x in sys.argv[1:]]:
    R0 = np.array([[0, 0], [a, 0], [a, 1], [0, 1]], float)
    D = [np.array([[0, 0], [0, 0], [-1, 0], [1, 0]], float), np.array([[0, 0], [0, 1], [0, -1], [0, 0]], float),
         np.array([[0, 0], [0, 0], [1, 0], [1, 0]], float)]
    n = int(min(96, 24 * max(1, np.sqrt(a)))); t = 0.02; r0 = r(R0, n); H = np.zeros((3, 3))
    for i in range(3):
        H[i, i] = (r(R0 + t * D[i], n) + r(R0 - t * D[i], n) - 2 * r0) / t ** 2
        for j in range(i + 1, 3):
            H[i, j] = H[j, i] = (r(R0 + t * (D[i] + D[j]), n) - r(R0 + t * (D[i] - D[j]), n) - r(R0 - t * (D[i] - D[j]), n) + r(R0 - t * (D[i] + D[j]), n)) / (4 * t * t)
    ev = np.linalg.eigvalsh(H)
    print(f"a={a}: Hessian eigenvalues {np.round(ev, 5)}", flush=True)
    assert ev.max() < 0
