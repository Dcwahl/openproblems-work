"""Small numerical toolkit: labelled tensor factors, *-algebras, Wedderburn decompositions."""
import numpy as np

TOL = 1e-8
rng = np.random.default_rng(12345)

def haar(d):
    z = (rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))

def rand_state(d):
    v = rng.normal(size=d) + 1j * rng.normal(size=d)
    return v / np.linalg.norm(v)

# ---------- labelled spaces ----------
class Space:
    """Ordered list of (label, dim) tensor factors."""
    def __init__(self, facs):
        self.facs = list(facs)
    @property
    def labels(self): return [l for l, _ in self.facs]
    @property
    def dims(self): return [d for _, d in self.facs]
    @property
    def dim(self): return int(np.prod(self.dims)) if self.facs else 1
    def d(self, lab): return dict(self.facs)[lab]
    def sub(self, labs): return Space([(l, self.d(l)) for l in labs])

def embed(op, sp, labs):
    """op acts on factors labs (in that order); return operator on full space sp."""
    rest = [l for l in sp.labels if l not in labs]
    order = list(labs) + rest
    full = np.kron(op, np.eye(sp.sub(rest).dim))
    return permute_op(full, sp.sub(order), sp.labels)

def permute_op(op, sp_from, labels_to):
    """op on space with factor order sp_from.labels -> same operator, factors reordered to labels_to."""
    n = len(sp_from.facs)
    T = op.reshape(sp_from.dims + sp_from.dims)
    perm = [sp_from.labels.index(l) for l in labels_to]
    T = T.transpose(perm + [p + n for p in perm])
    D = sp_from.dim
    return T.reshape(D, D)

def slices(X, sp, out_labs):
    """Slices of X over factors out_labs: list of operators on remaining factors (order kept)."""
    rest = [l for l in sp.labels if l not in out_labs]
    Y = permute_op(X, sp, list(out_labs) + rest)
    do = sp.sub(out_labs).dim; dr = sp.sub(rest).dim
    Y = Y.reshape(do, dr, do, dr)
    return [Y[i, :, j, :] for i in range(do) for j in range(do)]

def local_part(X, sp, labs):
    """If X = x (on labs) ⊗ 1, return x; checks the claim."""
    rest = [l for l in sp.labels if l not in labs]
    dr = sp.sub(rest).dim
    Y = permute_op(X, sp, list(labs) + rest)
    dl = sp.sub(labs).dim
    Y4 = Y.reshape(dl, dr, dl, dr)
    x = np.einsum('iaja->ij', Y4) / dr
    err = np.linalg.norm(Y - np.kron(x, np.eye(dr)))
    return x, err

# ---------- linear algebra on operator spaces ----------
def span_basis(mats, tol=TOL):
    if not mats: return []
    M = np.array([m.reshape(-1) for m in mats])
    u, s, vh = np.linalg.svd(M, full_matrices=False)
    r = int((s > tol * max(1.0, s[0])).sum())
    n = mats[0].shape[0]
    return [vh[i].conj().reshape(n, n).conj() for i in range(r)]

def gen_algebra(gens, tol=TOL):
    n = gens[0].shape[0]
    B = span_basis([np.eye(n)] + list(gens) + [g.conj().T for g in gens], tol)
    while True:
        prods = [a @ b for a in B for b in B]
        B2 = span_basis(B + prods, tol)
        if len(B2) == len(B): return B2
        B = B2

def null_space_of(blocks, nvar, tol=1e-9):
    """blocks: list of matrices M_k (rows x nvar); return basis of common null space."""
    G = np.zeros((nvar, nvar), dtype=complex)
    for M in blocks: G += M.conj().T @ M
    w, v = np.linalg.eigh(G)
    scale = max(1.0, w[-1])
    return [v[:, i] for i in range(nvar) if w[i] < tol * scale]

def commutant_within(gens, basis):
    """Elements of span(basis) commuting with all gens."""
    nb = len(basis)
    blocks = []
    for g in gens:
        cols = [(b @ g - g @ b).reshape(-1) for b in basis]
        blocks.append(np.array(cols).T)
    ns = null_space_of(blocks, nb)
    out = [sum(c[i] * basis[i] for i in range(nb)) for c in ns]
    return span_basis(out)

def full_basis(n):
    out = []
    for i in range(n):
        for j in range(n):
            m = np.zeros((n, n), dtype=complex); m[i, j] = 1; out.append(m)
    return out

def herm_rand(basis):
    x = sum((rng.normal() + 1j * rng.normal()) * b for b in basis)
    return x + x.conj().T

def eig_groups(h, tol=1e-6):
    w, v = np.linalg.eigh(h)
    groups = []; cur = [0]
    for i in range(1, len(w)):
        if abs(w[i] - w[cur[-1]]) < tol: cur.append(i)
        else: groups.append(cur); cur = [i]
    groups.append(cur)
    return [(w[g[0]], v[:, g]) for g in groups]

def wedderburn(basis, n):
    """basis of a *-algebra A on C^n (unital on its support). Returns blocks:
    list of dicts with 'units' E[i][j] (n x n) matrix units; A acts on block as M_k ⊗ 1_m."""
    Z = commutant_within(basis, basis)  # centre
    support = sum(b @ b.conj().T for b in basis)
    sup_proj = sum(v @ v.conj().T for w, v in eig_groups(support) if abs(w) > 1e-6)
    h = herm_rand(Z)
    blocks = []
    for w, v in eig_groups(h):
        p = v @ v.conj().T
        if np.linalg.norm(p @ sup_proj - p) > 1e-6: continue  # outside support
        Ak = [p @ b @ p for b in basis]
        Ak = span_basis(Ak)
        a = herm_rand(Ak)
        evs = [vv @ vv.conj().T for ww, vv in eig_groups(p @ a @ p) if np.linalg.norm(vv.conj().T @ p @ vv - np.eye(vv.shape[1])) < 1e-6]
        k = len(evs)
        b = sum((rng.normal() + 1j * rng.normal()) * x for x in Ak)
        E1 = []
        for i in range(k):
            m = evs[0] @ b @ evs[i]
            nrm = np.sqrt(np.trace(m @ m.conj().T).real / np.trace(evs[0]).real)
            E1.append(m / nrm)
        units = [[E1[i].conj().T @ E1[j] for j in range(k)] for i in range(k)]
        blocks.append({'units': units, 'k': k, 'mult': int(round(np.trace(evs[0]).real))})
    return blocks

def check_units(blocks, n):
    err = 0
    tot = np.zeros((n, n), dtype=complex)
    for bl in blocks:
        U = bl['units']; k = bl['k']
        for i in range(k):
            tot += U[i][i]
            for j in range(k):
                err = max(err, np.linalg.norm(U[i][j].conj().T - U[j][i]))
                for l in range(k):
                    err = max(err, np.linalg.norm(U[i][j] @ U[j][l] - U[i][l]))
    return err, tot

def implement_hom(theta, dB, n):
    """theta: function on dB x dB matrix units |x><y| -> n x n, a unital *-hom.
    Returns unitary W: C^n -> C^dB ⊗ C^(n/dB) with W^† (Y⊗1) W = theta(Y)."""
    def eu(x, y):
        m = np.zeros((dB, dB), dtype=complex); m[x, y] = 1; return m
    Q0 = theta(eu(0, 0))
    w, v = np.linalg.eigh(Q0)
    g = v[:, w > 0.5]
    f = g.shape[1]
    assert f * dB == n, (f, dB, n)
    rows = []
    for x in range(dB):
        Tx0 = theta(eu(x, 0))
        for r in range(f):
            rows.append((Tx0 @ g[:, r]).conj())
    W = np.array(rows)  # row (x,r) = <x,r| W
    return W, f

def perm_matrix(sp_from, labels_to):
    """Permutation matrix mapping vectors in sp_from ordering to vectors in labels_to ordering."""
    n = len(sp_from.facs); D = sp_from.dim
    perm = [sp_from.labels.index(l) for l in labels_to]
    T = np.eye(D).reshape(sp_from.dims + sp_from.dims)
    return T.transpose(perm + list(range(n, 2 * n))).reshape(D, D)
