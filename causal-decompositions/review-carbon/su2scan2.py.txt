"""Scan SU(2)-covariant circuit reps (spins up to 3/2, total dim <= DMAX): for every multiplicity space M_J of dim <= 16,
record its dimension, H-irreducibility (commutant dimension) and the size of the triple commutators [[xi_p,xi_q],xi_r].
usage: su2scan2.py seed DMAX"""
import sys, itertools, collections, numpy as np
import memguard
seed, DMAX = int(sys.argv[1]), int(sys.argv[2])
sys.argv = ['su2circ.py', str(seed)]
exec(open('su2circ.py').read().split('found = 0')[0])
def commutant_dim(mats):
    m = mats[0].shape[0]; I = np.eye(m)
    A = np.vstack([np.kron(M, I) - np.kron(I, M.T) for M in mats])   # vec(M Q - Q M) row-major
    s = np.linalg.svd(A, compute_uv=False)
    return int((s < 1e-8 * max(1, s[0])).sum())
comm = lambda a, b: a @ b @ dg(a) @ dg(b)
best = {}
seen = set()
for spins in itertools.product([0, 0.5, 1, 1.5], repeat=6):
    D = int(np.prod([2 * j + 1 for j in spins]))
    if D > DMAX or sum(1 for j in spins if j > 0) < 4: continue
    key = min(tuple(spins[(i + 2 * r) % 6] for i in range(6)) for r in range(3))   # Z3 rotation symmetry
    if key in seen: continue
    seen.add(key)
    for (J, m, x, y, z) in run(spins):
        if m > 16: continue
        xi = [z @ dg(y) @ dg(z) @ y, x @ dg(z) @ dg(x) @ z, y @ dg(x) @ dg(y) @ x]
        pat = tuple(int(nonscalar(q) > 1e-6) for q in xi)
        tc = max(np.linalg.norm(comm(comm(xi[p], xi[q]), xi[r]) - np.eye(m)) for p, q, r in itertools.permutations(range(3)))
        cd = commutant_dim([x, y, z])
        k = (m, pat, tc > 1e-6, cd == 1)
        if k not in best: best[k] = (spins, J, round(tc, 3))
for k in sorted(best): print('dim %2d xi-pattern %s triple-comm-nontrivial %-5s irreducible %-5s e.g. spins %s J=%s tc=%s' % (k[0], k[1], k[2], k[3], best[k][0], best[k][1], best[k][2]))
