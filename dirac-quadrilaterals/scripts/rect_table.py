"""Ratio E/bound on rectangles (how much slack the paper's rectangle theorem leaves)."""
import numpy as np, sys
from dirac import E_upper, conj_bound
n = int(sys.argv[1]) if len(sys.argv) > 1 else 32
for k in (1, 2, 4, 8):
    a, b = np.sqrt(k), 1 / np.sqrt(k); R = [[0, 0], [a, 0], [a, b], [0, b]]
    print(f"rectangle {k}:1  " + '  '.join(f"m={m}: {E_upper(R, float(m), n) / conj_bound(R, m):.4f}" for m in (0, 1, 3, 10, 30, 100)), flush=True)
