"""Robin torsion function: -Lap psi = f, d_nu psi + beta psi = 0, on a domain of revolution in R^N (axis = x).
Meridian domain D = {(x, rho): rho >= 0, |(x, rho)| < Rfun(theta)} (star-shaped about the origin), weight rho^(N-2).
P2 elements (scikit-fem). The Robin term is integrated over the curved part of dD only (the axis is not boundary)."""
import numpy as np
from scipy.spatial import Delaunay
from scipy.special import gamma
import logging
logging.disable(logging.WARNING)
import skfem as fem
from skfem.helpers import dot, grad

def halfdisk_points(n):
    pts = [(0.0, 0.0)]
    for j in range(1, n + 1):
        s = j / n; m = max(2, int(round(np.pi * j)))
        th = np.linspace(0, np.pi, m + 1)
        pts += [(s * np.cos(t), s * np.sin(t)) for t in th]
    for x in np.linspace(-1, 1, 2 * n + 1)[1:-1]:
        if abs(x) > 1e-12: pts.append((x, 0.0))
    return np.unique(np.round(np.array(pts), 14), axis=0)

def make_mesh(Rfun, n):
    P = halfdisk_points(n); T = Delaunay(P).simplices
    th = np.arctan2(P[:, 1], P[:, 0]); rr = np.hypot(P[:, 0], P[:, 1])
    Q = P * Rfun(th)[:, None]
    m = fem.MeshTri(Q.T, T.T)
    return m

def solve(Rfun, N, beta, n=60, f=None, intorder=6):
    """returns mesh, basis, P2 coefficients of the solution with source f(x, rho) (default 1)"""
    m = make_mesh(Rfun, n)
    e = fem.ElementTriP2(); ib = fem.Basis(m, e, intorder=intorder)
    w = N - 2
    @fem.BilinearForm
    def a(u, v, p): return dot(grad(u), grad(v)) * p.x[1] ** w
    @fem.LinearForm
    def l(v, p): return (v if f is None else f(p.x[0], p.x[1]) * v) * p.x[1] ** w
    # Robin part: boundary facets not on the axis
    fb = m.boundary_facets(); mid = m.p[:, m.facets[:, fb]].mean(axis=1)
    curved = fb[mid[1] > 1e-12]
    fbasis = fem.FacetBasis(m, e, facets=curved, intorder=intorder + 2)
    @fem.BilinearForm
    def rb(u, v, p): return beta * u * v * p.x[1] ** w
    K = a.assemble(ib) + rb.assemble(fbasis); F = l.assemble(ib)
    psi = fem.solve(K, F)
    return m, ib, psi

def distribution(ib, psi, N):
    """values and weights (N-dim measure) at quadrature points"""
    vals = ib.interpolate(psi).value  # (nelem, nqp)
    X = ib.global_coordinates().value  # (2, nelem, nqp)
    wts = ib.dx * X[1] ** (N - 2) * (2 * np.pi ** ((N - 1) / 2) / gamma((N - 1) / 2))  # |S^{N-2}| rho^{N-2}
    return vals.ravel(), wts.ravel()

def ball_R(vol, N): return (vol * gamma(N / 2 + 1) / np.pi ** (N / 2)) ** (1 / N)
def ball_psi_quantities(R, N, beta):
    """psi_B(r) = (R^2-r^2)/(2N) + R/(N beta). returns functions mu_B(t), H_B(t) = int (psi_B - t)_+"""
    wN = np.pi ** (N / 2) / gamma(N / 2 + 1)
    def r_of(t): return np.sqrt(np.clip(R**2 + 2 * R / beta - 2 * N * t, 0, R**2))
    def mu(t): return wN * r_of(t) ** N
    def H(t):
        r = r_of(t)  # int_{B_r} (psi - t) = int_0^r (psi(s)-t) N wN s^{N-1} ds
        c = R**2 / (2 * N) + R / (N * beta) - t
        return N * wN * (c * r**N / N - r ** (N + 2) / (2 * N * (N + 2)))
    return mu, H

def compare(Rfun, N, beta, n=60, nt=400, intorder=6):
    m, ib, psi = solve(Rfun, N, beta, n, intorder=intorder)
    v, wt = distribution(ib, psi, N)
    vol = wt.sum(); R = ball_R(vol, N); muB, HB = ball_psi_quantities(R, N, beta)
    o = np.argsort(-v); vs = v[o]; cw = np.cumsum(wt[o]); cvw = np.cumsum(wt[o] * vs)
    ts = np.linspace(vs[-1], vs[0], nt)
    # mu_Omega(t) = measure of {psi > t}; H_Omega(t) = int (psi - t)_+
    idx = np.searchsorted(-vs, -ts, side='left')  # count of vs > t
    muO = np.where(idx > 0, cw[np.maximum(idx - 1, 0)], 0.0)
    HO = np.where(idx > 0, cvw[np.maximum(idx - 1, 0)] - ts * muO, 0.0)
    out = dict(vol=vol, R=R, maxO=vs[0], maxB=R**2 / (2 * N) + R / (N * beta),
               dmu=np.max((muO - muB(ts)) / vol), dH=np.max((HO - HB(ts)) / HB(0 * ts + vs[-1]).clip(1e-300)),
               T_O=cvw[-1], T_B=HB(0.0))
    return out

def rearr_compare(Rfun, N, beta, n=40, ns=400, intorder=6):
    """psi_Omega^*(sigma) vs psi_B^*(sigma) and cumulative integrals, sigma in (0, |Omega|).
    returns max_sigma psi_O*/psi_B* - 1 (pointwise test) and max_sigma int_0^sigma psi_O* / int_0^sigma psi_B* - 1 (concentration test)"""
    m, ib, psi = solve(Rfun, N, beta, n, intorder=intorder)
    v, wt = distribution(ib, psi, N)
    o = np.argsort(-v); v = v[o]; wt = wt[o]; cw = np.cumsum(wt); vol = cw[-1]
    R = ball_R(vol, N); wN = np.pi ** (N / 2) / gamma(N / 2 + 1)
    sig = vol * (np.arange(1, ns + 1) / ns) ** 1.0
    sig = np.unique(np.concatenate([sig, vol * np.geomspace(1e-4, 1e-2, 40)]))
    i = np.minimum(np.searchsorted(cw, sig), len(v) - 1)
    pO = v[i]
    cO = np.concatenate([[0], np.cumsum(v * wt)])
    intO = cO[i] + v[i] * (sig - np.where(i > 0, cw[np.maximum(i - 1, 0)], 0))
    rho = (sig / wN) ** (1 / N); pB = (R * R - rho * rho) / (2 * N) + R / (N * beta)
    intB = wN * (rho ** N * (R * R / (2 * N) + R / (N * beta)) - N * rho ** (N + 2) / (2 * N * (N + 2)))
    return dict(point=float(np.max(pO / pB - 1)), conc=float(np.max(intO / intB - 1)), arg_point=float(sig[np.argmax(pO / pB)] / vol),
                arg_conc=float(sig[np.argmax(intO / intB)] / vol), maxratio=float(v[0] / (R * R / (2 * N) + R / (N * beta))))
