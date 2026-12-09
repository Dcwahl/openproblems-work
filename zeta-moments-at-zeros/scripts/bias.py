"""Is there a systematic offset between the data and the conjectured main term?  E(T) = S(T) - M(T).
Fit E's increments over 40 log-spaced blocks of zeros (roughly independent) to a correction
dc0 * (1/2pi) int L^0 dt + dc1 * (1/2pi) int L^1 dt, i.e. errors in the two lowest coefficients of g(L).
Uncertainty from the scatter of the per-block increments (weighted least squares, sigma ~ RMS of block noise)."""
import numpy as np, json, sys
from math import pi, factorial
sys.path.insert(0, '.')
J = np.load('jets2M.npz'); g = J['gamma']; d = {1: J['d1'], 2: J['d2'], 3: J['d3']}
R = json.load(open('compare_results.json'))
def basis(m, T):
    u = np.log(T / (2 * pi)); P = sum((-1)**j * factorial(m) / factorial(m - j) * u**(m - j) for j in range(m + 1))
    return np.exp(u) * P
def Mint(c, T): return sum(cm * (basis(m, T) - basis(m, 1.0)) for m, cm in enumerate(c))
edges = np.unique(np.geomspace(2000, len(g), 41).astype(int)) - 1
for name, n in [("z'", (1,)), ("z''", (2,)), ("z'*z'", (1, 1)), ("z'*z''", (1, 2)), ("z''*z''", (2, 2))]:
    c = np.array([a for a, b in R[name]['c']])
    vals = np.prod([d[x] for x in n], axis=0).real
    E = np.cumsum(vals) - Mint(c, g)
    dE = np.diff(E[edges]); X = np.stack([np.diff(basis(m, g[edges])) for m in (0, 1)], 1)
    # block noise variance ~ block length * per-zero variance; per-zero variance from the data in the block
    w = np.array([np.var(vals[a + 1:b + 1]) * (b - a) for a, b in zip(edges[:-1], edges[1:])])
    Wi = 1 / w
    for cols, lab in [([0], 'dc0 only'), ([0, 1], 'dc0, dc1')]:
        A = X[:, cols]; F = A.T @ (A * Wi[:, None]); beta = np.linalg.solve(F, A.T @ (dE * Wi))
        cov = np.linalg.inv(F); chi2 = np.sum((dE - A @ beta)**2 * Wi) / (len(dE) - len(cols))
        se = np.sqrt(np.diag(cov) * max(chi2, 1))
        print(f"{name:8s} {lab:9s}: " + ", ".join(f"{b:+.4f} +- {s:.4f}" for b, s in zip(beta, se)) + f"   (chi2/dof {chi2:.2f}; c0={c[0]:+.4f}, c1={c[1]:+.4f})")
    # same, but with the paper's printed (inconsistent) integrated formula for zeta'^2
    if name == "z'*z'":
        T = g; u = np.log(T / (2 * pi)); Mp = np.exp(u) * (u**3 / 6 - 0.52037 * u**2 + 2.95321 * u - 4.65238)
        Ep = np.cumsum(vals) - Mp; dEp = np.diff(Ep[edges])
        print(f"   paper's printed integrated formula: block-increment chi2/dof = {np.sum(dEp**2 * Wi)/len(dEp):.2f}  vs ours {np.sum(dE**2 * Wi)/len(dE):.2f}")
