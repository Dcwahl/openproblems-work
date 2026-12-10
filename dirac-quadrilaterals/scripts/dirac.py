"""Lowest eigenvalue of the 2D Dirac operator with infinite-mass boundary conditions on a convex quadrilateral,
and the bound of Antunes-Bento-Krejcirik's quadrilateral conjecture.

H = [[m, -i(d1 - i d2)], [-i(d1 + i d2), -m]] on L^2(Q; C^2), boundary condition u2 = i(n1 + i n2) u1 (n = outward normal).
For a convex polygon H is self-adjoint on D = {u in H^1(Q; C^2): boundary condition}, and
    E(m) := lambda_1(m)^2 - m^2 = inf_{u in D} ||Hu||^2 / ||u||^2 - m^2.
Discretisation: P2 Lagrange elements on the image of a (corner-graded) tensor mesh of the unit square under the bilinear map
onto Q. On each side the boundary condition is imposed at the nodes; since n is constant on a side and u is quadratic along
it, the condition then holds on the whole side, and both components vanish at the corners. So the trial space lies in D,
and every Rayleigh quotient ||Hu||^2/||u||^2 - m^2 of a trial spinor is an upper bound for E(m). ||Hu||^2 is assembled from H
itself (exact quadrature for these polynomial degrees), not from any identity."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.optimize import brentq
from skfem import MeshTri, Basis, FacetBasis, ElementTriP2, BilinearForm
from skfem.helpers import dot, grad

@BilinearForm
def mass(u, v, w): return u * v
@BilinearForm
def stiff(u, v, w): return dot(grad(u), grad(v))
def _dd(a, b):
    @BilinearForm
    def f(u, v, w): return v.grad[a] * u.grad[b]          # entry (i, j) = int d_a phi_i d_b phi_j
    return f
def _pd(a):
    @BilinearForm
    def f(u, v, w): return v * u.grad[a]                  # entry (i, j) = int phi_i d_a phi_j
    return f

def grid(n, grade):
    x = np.linspace(0, 1, n + 1)
    return (1 - np.cos(np.pi * x)) / 2 if grade else x

def mesh_of(Q, n, grade=True):
    """Mesh of the convex quadrilateral Q (4 x 2, counter-clockwise) as the bilinear image of a tensor mesh."""
    m0 = MeshTri.init_tensor(grid(n, grade), grid(n, grade)); s, t = m0.p
    Q = np.asarray(Q, float)
    P = ((1 - s) * (1 - t)) * Q[0][:, None] + (s * (1 - t)) * Q[1][:, None] + (s * t) * Q[2][:, None] + ((1 - s) * t) * Q[3][:, None]
    return MeshTri(P, m0.t)

def area_perimeter(Q):
    x, y = np.asarray(Q, float).T
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))), np.sum(np.hypot(np.roll(x, -1) - x, np.roll(y, -1) - y))

def is_convex_ccw(Q, eps=0.0):
    Q = np.asarray(Q, float); v = np.roll(Q, -1, 0) - Q
    cr = v[:, 0] * np.roll(v, -1, 0)[:, 1] - v[:, 1] * np.roll(v, -1, 0)[:, 0]
    return bool((cr > eps).all())

class DiracFEM:
    """Assembled trial space for a fixed quadrilateral and mesh; matrices for any mass m."""
    def __init__(self, Q, n, grade=True):
        Q = np.asarray(Q, float); assert is_convex_ccw(Q), "Q must be convex and counter-clockwise"
        self.Q, self.mesh = Q, mesh_of(Q, n, grade)
        b = Basis(self.mesh, ElementTriP2()); self.basis = b
        self.M = mass.assemble(b); K = [[_dd(a, c).assemble(b) for c in (0, 1)] for a in (0, 1)]
        D = [_pd(a).assemble(b) for a in (0, 1)]
        self.Lp = K[0][0] + K[1][1] + 1j * (K[0][1] - K[1][0])     # ((d1 - i d2) phi_j, (d1 - i d2) phi_i)
        self.Lm = K[0][0] + K[1][1] + 1j * (K[1][0] - K[0][1])     # ((d1 + i d2) phi_j, (d1 + i d2) phi_i)
        self.C0 = (-1j * (D[0] - 1j * D[1]) - 1j * (D[0].T - 1j * D[1].T)).tocsr()   # cross terms, times m
        self.K = K
        X = b.doflocs; N = X.shape[1]; self.N = N
        side = -np.ones(N, int); corner = np.zeros(N, bool); normals = []
        for k in range(4):
            A, B = Q[k], Q[(k + 1) % 4]; e = B - A; L = np.hypot(*e)
            on = np.abs(e[0] * (X[1] - A[1]) - e[1] * (X[0] - A[0])) / L < 1e-9 * L
            corner |= on & (side >= 0); side[on & (side < 0)] = k
            normals.append(np.array([e[1], -e[0]]) / L)          # outward for counter-clockwise Q
        for k in range(4): corner |= np.hypot(X[0] - Q[k][0], X[1] - Q[k][1]) < 1e-12
        self.side, self.corner, self.normals = side, corner, normals
        bnd = side >= 0; free1 = np.where(~corner)[0]; free2 = np.where(~bnd)[0]
        pos1 = -np.ones(N, int); pos1[free1] = np.arange(len(free1))
        rows = list(free1) + list(N + free2); cols = list(range(len(free1))) + list(len(free1) + np.arange(len(free2)))
        vals = [1.0 + 0j] * (len(free1) + len(free2))
        for d in np.where(bnd & ~corner)[0]:                       # u2 = i (n1 + i n2) u1 at boundary nodes
            nn = normals[side[d]]; rows.append(N + d); cols.append(pos1[d]); vals.append(1j * (nn[0] + 1j * nn[1]))
        self.T = sp.csc_matrix((np.array(vals, complex), (rows, cols)), shape=(2 * N, len(free1) + len(free2)))
        self.Mf = sp.bmat([[self.M, None], [None, self.M]]).tocsc()

    def H2(self, m):
        """Matrix of u -> ||Hu||^2 on all of (P2)^2 (before imposing the boundary condition)."""
        C = m * self.C0
        return sp.bmat([[m * m * self.M + self.Lp, C], [C.conj().T, self.Lm + m * m * self.M]]).tocsc()

    def upper_E(self, m, return_vector=False):
        """Rayleigh quotient ||Hu||^2/||u||^2 - m^2 of the computed ground state u (an explicit element of D): >= E(m)."""
        Af = self.H2(m); T = self.T
        A = (T.conj().T @ Af @ T).tocsc(); B = (T.conj().T @ self.Mf @ T).tocsc()
        A = (A + A.conj().T) / 2; B = (B + B.conj().T) / 2
        w, V = sla.eigsh(A, k=1, M=B, sigma=0.0, which='LM')
        u = T @ V[:, 0]
        rq = (np.vdot(u, Af @ u) / np.vdot(u, self.Mf @ u)).real - m * m
        return (rq, u) if return_vector else rq

    def identity_defect(self, m):
        """max |A - A_id| on the trial space, A_id from ||grad u||^2 + m^2||u||^2 + m||u||^2_boundary (relative to max |A|)."""
        fb = FacetBasis(self.mesh, ElementTriP2()); Bd = mass.assemble(fb)
        S = self.K[0][0] + self.K[1][1] + m * m * self.M + m * Bd
        T = self.T
        A = T.conj().T @ self.H2(m) @ T; A2 = T.conj().T @ sp.bmat([[S, None], [None, S]]) @ T
        return abs(A - A2).max() / abs(A).max()

def E_upper(Q, m, n=24, grade=True):
    return DiracFEM(Q, n, grade).upper_E(m)

def dirichlet_upper(Q, n=48):
    """Rayleigh quotient of the computed P2 Dirichlet ground state (uniform mesh): >= lambda_D(Q)."""
    b = Basis(mesh_of(Q, n, grade=False), ElementTriP2()); K = stiff.assemble(b); M = mass.assemble(b)
    I = b.complement_dofs(b.get_dofs())
    w, V = sla.eigsh(K[I][:, I], k=1, M=M[I][:, I], sigma=0.0, which='LM')
    x = np.zeros(K.shape[0]); x[I] = V[:, 0]
    return (x @ (K @ x)) / (x @ (M @ x))

def nu1(t):
    """Root in [pi/2, pi) of tan(nu)/nu = -1/t; nu1(0) = pi/2."""
    if t == 0: return np.pi / 2
    return brentq(lambda v: np.tan(v) / v + 1 / t, np.pi / 2 + 1e-15, np.pi - 1e-15, xtol=1e-15, rtol=1e-15)

def f_ab(a, b, m):
    """Bound of the paper's rectangle theorem: min{(nu1(ma)/a)^2 + (pi/b)^2, (pi/a)^2 + (nu1(mb)/b)^2}."""
    return min((nu1(m * a) / a) ** 2 + (np.pi / b) ** 2, (np.pi / a) ** 2 + (nu1(m * b) / b) ** 2)

def rect_of(Q):
    """Sides a >= b of the rectangle with the same area and perimeter as Q."""
    A, P = area_perimeter(Q); d = np.sqrt(max(P * P - 16 * A, 0.0)); return (P + d) / 4, (P - d) / 4

def conj_bound(Q, m):
    a, b = rect_of(Q); return f_ab(a, b, m)

def af_bound(Q):
    """Antunes-Freitas: pi^2 (P^2 - 8A) / (4A^2) = pi^2 (1/a^2 + 1/b^2), the m -> infinity limit of conj_bound."""
    A, P = area_perimeter(Q); return np.pi ** 2 * (P * P - 8 * A) / (4 * A * A)
