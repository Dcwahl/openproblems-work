"""max over permutations and short conjugators of || [[xi_p^a, xi_q^b], xi_r^c] - 1 ||  (numpy only)"""
import sys, itertools, numpy as np
dg = lambda u: u.conj().T
def comm(a, b): return a @ b @ dg(a) @ dg(b)
for f in sys.argv[1:]:
    x, y, z = np.load(f); k = x.shape[0]; I = np.eye(k)
    xi = [z @ dg(y) @ dg(z) @ y, x @ dg(z) @ dg(x) @ z, y @ dg(x) @ dg(y) @ x]
    words = [I, x, y, z, dg(x), dg(y), dg(z), x @ y, y @ z, z @ x]
    best = 0
    for p, q, r in itertools.permutations(range(3)):
        for a, b, c in itertools.product(words, repeat=3):
            t = comm(comm(a @ xi[p] @ dg(a), b @ xi[q] @ dg(b)), c @ xi[r] @ dg(c))
            best = max(best, np.linalg.norm(t - I))
    sc = [round(float(np.linalg.norm(u - np.trace(u) / k * I)), 3) for u in xi]
    print(f'{f:22s} k={k} non-scalar(xi)={sc}  max ||triple commutator - 1|| = {best:.3e}')
