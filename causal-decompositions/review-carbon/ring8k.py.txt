"""Ring formulation of crown circuits for the pass-through family, with the 'bit ansatz':
bit a1 on site 1, a3 on site 3, a2 on site 5 (the shared site of alpha_i and beta_{i+1});
t_i = [[0, tau_i^+],[tau_i, 0]] on alpha_i and f_j = [[0, phi_j^+],[phi_j, 0]] on beta_j (bit basis).
Unknowns: isometry V: C^2 -> (C^d)^6 (x N1 N2 N3) = code of the a=000 sector; unitaries tau_i, phi_j on the
non-bit parts of the bonds. With this ansatz an exact crown circuit exists iff
    phi_j T_a V = T_{a+e_{j-1}} V D_j(a)   for j=1,2,3 and every a with a_{j-1}=0,
T_a = tau1^a1 tau2^a2 tau3^a3, D_j(a) = R_{a+e_{j-1}}^+ R_a  (B1=a3, B2=a1, B3=a2).
Sites s1..s6 = M12 M32 M31 M21 M23 M13; tau1{6,1} tau2{4,5} tau3{2,3}; phi1{3,4,N1} phi2{1,2,N2} phi3{5,6,N3}.
usage: ring8.py xyz.npy d [nN] [restarts] [seed] [V0.npy]"""
import memguard
import os, sys, itertools, time, numpy as np, torch
from scipy.optimize import minimize
torch.set_default_dtype(torch.float64)
f_xyz = sys.argv[1]; d = int(sys.argv[2]); nN = int(sys.argv[3]) if len(sys.argv) > 3 else 1
restarts = int(sys.argv[4]) if len(sys.argv) > 4 else 3; seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
V0file = sys.argv[6] if len(sys.argv) > 6 and sys.argv[6] != 'none' else None
x, y, z = np.load(f_xyz); dg = lambda u: u.conj().T
K = x.shape[0]
Rd = {(0, 0, 0): np.eye(K), (1, 0, 0): x, (0, 1, 0): y, (0, 0, 1): z, (0, 1, 1): z @ y, (1, 0, 1): x @ z,
      (1, 1, 0): y @ x, (1, 1, 1): y @ x @ dg(y) @ z @ y}
flipbit = {1: 2, 2: 0, 3: 1}                       # f_j flips a_{j-1}: j=1 -> a3, j=2 -> a1, j=3 -> a2 (0-based)
conds = []
for j in (1, 2, 3):
    for a in itertools.product((0, 1), repeat=3):
        if a[flipbit[j]] == 0:
            ap = list(a); ap[flipbit[j]] = 1; ap = tuple(ap)
            conds.append((j, a, ap, torch.tensor(dg(Rd[ap]) @ Rd[a], dtype=torch.complex128)))
dims = [K] + [d] * 6 + [nN] * 3
bonds = {'tau1': [6, 1], 'tau2': [4, 5], 'tau3': [2, 3], 'phi1': [3, 4, 7], 'phi2': [1, 2, 8], 'phi3': [5, 6, 9]}
bdim = {k: int(np.prod([dims[a] for a in v])) for k, v in bonds.items()}
DV = int(np.prod(dims[1:]))
shapes = [('V', (DV, K))] + [(k, (bdim[k], bdim[k])) for k in bonds]
sizes = [a * b for _, (a, b) in shapes]; npar = 2 * sum(sizes)
print(f'{f_xyz} d={d} nN={nN} params={npar}', flush=True)
def iso(X):
    w, Q = torch.linalg.eigh(X.conj().T @ X)
    return X @ (Q * w.clamp_min(1e-12).rsqrt().to(X.dtype)) @ Q.conj().T
def unpack(p):
    out, o = {}, 0
    for (nm, (a, b)), sz in zip(shapes, sizes):
        X = torch.complex(p[o:o + sz].reshape(a, b), p[o + sz:o + 2 * sz].reshape(a, b)); o += 2 * sz
        out[nm] = iso(X)
    return out
def app(U, T, axes):
    T = T.movedim(axes, list(range(len(axes)))); sh = T.shape
    return (U @ T.reshape(U.shape[1], -1)).reshape(sh).movedim(list(range(len(axes))), axes)
def cost(p):
    g = unpack(p)
    Vt = g['V'].T.reshape(dims)                       # logical index first
    TV = {}
    for a in itertools.product((0, 1), repeat=3):
        T = Vt
        for i, nm in enumerate(['tau1', 'tau2', 'tau3']):
            if a[i]: T = app(g[nm], T, bonds[nm])
        TV[a] = T
    c = 0
    for j, a, ap, D in conds:
        lhs = app(g[f'phi{j}'], TV[a], bonds[f'phi{j}'])
        rhs = torch.einsum('fe,f...->e...', D, TV[ap])
        c = c + ((lhs - rhs).abs() ** 2).sum()
    return c / (2 * len(conds))
def fg(xn):
    p = torch.tensor(xn, requires_grad=True); c = cost(p); c.backward()
    return c.item(), p.grad.numpy().copy()
if __name__ == '__main__':
    rng = np.random.default_rng(seed); best = (np.inf, None)
    for r in range(restarts):
        x0 = rng.normal(size=npar)
        if V0file is not None and r == 0:
            V0 = np.load(V0file); assert V0.shape == (DV, K), V0.shape
            x0[:sizes[0]] = V0.real.ravel(); x0[sizes[0]:2 * sizes[0]] = V0.imag.ravel()
        t0 = time.time()
        res = minimize(fg, x0, jac=True, method='L-BFGS-B', options={'maxiter': int(sys.argv[7]) if len(sys.argv) > 7 else 5000, 'maxfun': 100000, 'ftol': 1e-16, 'gtol': 1e-12})
        print(f'  restart {r}: cost {res.fun:.3e}  (iters {res.nit}, {time.time() - t0:.0f}s)', flush=True)
        if res.fun < best[0]: best = (res.fun, res.x)
    print('best cost', best[0], flush=True)
    np.save(f'ring8k_best_{os.path.basename(f_xyz).replace(".npy", "")}_d{d}_n{nN}.npy', best[1])
