"""Pass-through family for #8: U|a1 a2 a3>|e> = |B1=a3, B2=a1, B3=a2> ⊗ R_a|e>, with
R_000=1, R_100=x, R_010=y, R_001=z, R_011=zy, R_101=xz, R_110=yx, R_111 = yx y†zy = xz x†yx = zy z†xz.
Causal structure #8 iff these three expressions agree. Solve for (x,y,z) in SU(2)^3."""
import memguard
import sys, numpy as np
from scipy.optimize import least_squares
from scipy.linalg import expm
I2 = np.eye(2); X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1]).astype(complex)
def su2(v): return expm(1j * (v[0] * X + v[1] * Y + v[2] * Z))
def R(x, y, z):
    d = lambda u: u.conj().T
    return {(0, 0, 0): I2, (1, 0, 0): x, (0, 1, 0): y, (0, 0, 1): z, (0, 1, 1): z @ y, (1, 0, 1): x @ z,
            (1, 1, 0): y @ x, (1, 1, 1): y @ x @ d(y) @ z @ y}
def resid(v):
    x, y, z = su2(v[0:3]), su2(v[3:6]), su2(v[6:9]); d = lambda u: u.conj().T
    r1 = y @ x @ d(y) @ z @ y - x @ z @ d(x) @ y @ x
    r2 = y @ x @ d(y) @ z @ y - z @ y @ d(z) @ x @ z
    return np.concatenate([r1.ravel().real, r1.ravel().imag, r2.ravel().real, r2.ravel().imag])
def build_U(x, y, z):
    """U: A1A2A3E (16) -> B1B2B3F (16), B1=a3, B2=a1, B3=a2, F=E."""
    Rs = R(x, y, z); U = np.zeros((16, 16), complex)
    for a1 in (0, 1):
        for a2 in (0, 1):
            for a3 in (0, 1):
                for e in (0, 1):
                    col = ((a1 * 2 + a2) * 2 + a3) * 2 + e
                    for f in (0, 1):
                        row = ((a3 * 2 + a1) * 2 + a2) * 2 + f
                        U[row, col] = Rs[(a1, a2, a3)][f, e]
    return U
def influence_check(U):
    """C_i = U†(L(B_i)⊗1)U must commute with L(A_i). Returns max commutator for each B_i with each A_j."""
    from qalg import Space, embed, full_basis
    spA = Space([('A1', 2), ('A2', 2), ('A3', 2), ('E', 2)]); spB = Space([('B1', 2), ('B2', 2), ('B3', 2), ('F', 2)])
    out = {}
    for b in ['B1', 'B2', 'B3']:
        Cs = [U.conj().T @ embed(m, spB, [b]) @ U for m in full_basis(2)]
        out[b] = {a: round(max(np.linalg.norm(c @ embed(m, spA, [a]) - embed(m, spA, [a]) @ c) for c in Cs for m in full_basis(2)), 6)
                  for a in ['A1', 'A2', 'A3', 'E']}
    return out
def angle(u):   # rotation half-angle in [0, pi/2] (u ∝ cos a + i sin a n.σ, up to phase)
    t = abs(np.trace(u)) / 2
    return np.arccos(min(1, t))
def axis(u):
    v = np.array([np.trace(u @ P).imag for P in (X, Y, Z)]) / 2
    return v / (np.linalg.norm(v) + 1e-15)
if __name__ == '__main__':
    rs = np.random.default_rng(int(sys.argv[1])); found = []
    for t in range(int(sys.argv[2])):
        r = least_squares(resid, rs.normal(size=9), xtol=1e-15, ftol=1e-15, gtol=1e-15)
        if np.linalg.norm(r.fun) > 1e-10: continue
        x, y, z = su2(r.x[0:3]), su2(r.x[3:6]), su2(r.x[6:9])
        comm = max(np.linalg.norm(a @ b - b @ a) for a, b in ((x, y), (y, z), (x, z)))
        ang = [angle(u) for u in (x, y, z)]
        ax = [axis(u) for u in (x, y, z)]
        dots = [abs(ax[0] @ ax[1]), abs(ax[1] @ ax[2]), abs(ax[0] @ ax[2])]
        print(f'sol {t}: |res| {np.linalg.norm(r.fun):.1e} noncomm {comm:.3f} half-angles/pi {np.round(np.array(ang) / np.pi, 4)} |axis dots| {np.round(dots, 4)}', flush=True)
        if comm > 0.1: found.append(r.x)
    np.save(f'passthru_sols_{sys.argv[1]}.npy', np.array(found))
