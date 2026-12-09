"""Proposition 8 (crown.md §7): linear staircases have no three-cut 2-dimensional subquotient.

A linear staircase has sites W_1..W_6 combined by a DIRECT SUM, W = W_1 (+) ... (+) W_6, and invertible gates acting on
W_a (+) W_b. Examples are the one-excitation sector of an ordinary staircase, and the symplectic action of a Clifford
staircase. Put A = L(x) - 1, B = L(y) - 1, C = L(z) - 1, and A' = L(x)^-1 - 1, etc. The proof has two steps:
  (i)  BAC = ACB = CBA = 0 and CA'B = BC'A = AB'C = 0 hold identically (subspace chase).
  (ii) A triple in GL(2, F) satisfying these six identities has a commuting pair (rank cases).
This script checks:
  1. the six identities exactly, over F_7, for random gates with k = 1, 2, 3, plus two products that are NOT identities;
  2. step (ii) exhaustively over GL(2,3) (48^3 triples) and SL(2,5) (120^3), and over GL(2,5) (480^3) with --full;
  3. a fact about the SL(2,5) = 2I homomorphisms from crown.md §4. Every three-cut one violates the forward identities
     BAC = ACB = CBA = 0, even after rescaling each generator by a nonzero scalar (a character of Gamma).
The proof is by Gemini 4 Neon (2026-12-09), checked by Claude; see crown.md §7."""
import sys, itertools, numpy as np

def inv_mod(M, p):
    n = len(M); A = np.hstack([M % p, np.eye(n, dtype=np.int64)])
    for c in range(n):
        r = next(i for i in range(c, n) if A[i, c] % p); A[[c, r]] = A[[r, c]]
        A[c] = A[c] * pow(int(A[c, c]), -1, p) % p
        for i in range(n):
            if i != c and A[i, c]: A[i] = (A[i] - A[i, c] * A[c]) % p
    return A[:, n:]

def rand_gl(n, p, rng):
    while True:
        M = rng.integers(0, p, (n, n))
        try: inv_mod(M, p); return M
        except StopIteration: pass

def linear_staircase(k, p, rng):
    n = 6 * k; I = np.eye(n, dtype=np.int64)
    def gate(a, b):
        G = I.copy(); idx = [*range((a - 1) * k, a * k), *range((b - 1) * k, b * k)]
        G[np.ix_(idx, idx)] = rand_gl(2 * k, p, rng); return G
    g = {nm: gate(*s) for nm, s in [('tau1', (6, 1)), ('phi2', (1, 2)), ('tau3', (2, 3)),
                                     ('phi1', (3, 4)), ('tau2', (4, 5)), ('phi3', (5, 6))]}
    iv = lambda M: inv_mod(M, p)
    return iv(g['phi2']) @ g['tau1'] % p, iv(g['phi3']) @ g['tau2'] % p, iv(g['phi1']) @ g['tau3'] % p

def check_identities(p=7, seed=0):
    rng = np.random.default_rng(seed)
    for k in (1, 2, 3):
        x, y, z = linear_staircase(k, p, rng); I = np.eye(6 * k, dtype=np.int64); iv = lambda M: inv_mod(M, p)
        r1 = y @ x @ iv(y) @ z @ y % p; r2 = x @ z @ iv(x) @ y @ x % p; r3 = z @ y @ iv(z) @ x @ z % p
        assert (r1 == r2).all() and (r2 == r3).all(), "relations of Gamma"
        A, B, C = (x - I) % p, (y - I) % p, (z - I) % p; Ai, Bi, Ci = (iv(x) - I) % p, (iv(y) - I) % p, (iv(z) - I) % p
        ids = [B @ A @ C, A @ C @ B, C @ B @ A, C @ Ai @ B, B @ Ci @ A, A @ Bi @ C]
        assert all(not (M % p).any() for M in ids), f"identity fails at k={k}"
        assert (A @ B @ C % p).any() and (C @ A @ B % p).any(), "control products unexpectedly vanish"
    print(f"1. six identities hold exactly over F_{p} for random linear staircases, k = 1, 2, 3 (controls ABC, CAB nonzero)")

def group(p, special):
    G = [np.array(m, dtype=np.int64).reshape(2, 2) for m in itertools.product(range(p), repeat=4)]
    d = lambda m: (m[0, 0] * m[1, 1] - m[0, 1] * m[1, 0]) % p
    return np.array([m for m in G if (d(m) == 1 if special else d(m) != 0)])

def check_2x2(p, special):
    M = group(p, special); n = len(M); E = np.eye(2, dtype=np.int64)
    det = (M[:, 0, 0] * M[:, 1, 1] - M[:, 0, 1] * M[:, 1, 0]) % p
    di = np.array([pow(int(t), -1, p) for t in det])
    Mi = np.stack([np.stack([M[:, 1, 1], -M[:, 0, 1]], -1), np.stack([-M[:, 1, 0], M[:, 0, 0]], -1)], 1) * di[:, None, None] % p
    D, Di = (M - E) % p, (Mi - E) % p
    mm = lambda P, Q: np.einsum('...ij,...jk->...ik', P, Q) % p
    z0 = lambda T: ~T.reshape(T.shape[:-2] + (4,)).any(-1)
    sat = bad = 0
    for i in range(n):
        a, ai, b, bi, c, ci = D[i], Di[i], D[:, None], Di[:, None], D[None, :], Di[None, :]
        ok = (z0(mm(mm(b, a), c)) & z0(mm(mm(a, c), b)) & z0(mm(mm(c, b), a))
              & z0(mm(mm(c, ai), b)) & z0(mm(mm(b, ci), a)) & z0(mm(mm(a, bi), c)))
        if not ok.any(): continue
        X, Y, Z = M[i], M[:, None], M[None, :]
        comm = z0(mm(X, Y) - mm(Y, X)) | z0(mm(Y, Z) - mm(Z, Y)) | z0(mm(Z, X) - mm(X, Z))
        sat += int(ok.sum()); bad += int((ok & ~comm).sum())
    name = f"{'SL' if special else 'GL'}(2,{p})"
    assert bad == 0, f"{name}: {bad} triples satisfy the identities without a commuting pair"
    print(f"2. {name}: all {n}^3 triples; {sat} satisfy the six identities; every one has a commuting pair")

def check_sl25_threecut():
    p = 5; M = group(p, True); n = len(M); key = {tuple(m.ravel()): i for i, m in enumerate(M)}
    mul = np.array([[key[tuple((a @ b % p).ravel())] for b in M] for a in M]); e = key[(1, 0, 0, 1)]
    inv = np.array([list(mul[i]).index(e) for i in range(n)]); neg = key[(4, 0, 0, 4)]
    X, Y, Z = [t.ravel() for t in np.meshgrid(np.arange(n), np.arange(n), np.arange(n), indexing='ij')]
    m = mul
    r1 = m[m[m[m[Y, X], inv[Y]], Z], Y]; r2 = m[m[m[m[X, Z], inv[X]], Y], X]; r3 = m[m[m[m[Z, Y], inv[Z]], X], Z]
    ok = (r1 == r2) & (r2 == r3)
    cut = lambda a, b: (m[a, b] != m[b, a]) & (m[a, b] != m[neg, m[b, a]])
    three = ok & cut(X, Y) & cut(Y, Z) & cut(Z, X)
    T = np.stack([X[three], Y[three], Z[three]], 1); E = np.eye(2, dtype=np.int64); worst = 0
    for t in T:
        for lam in itertools.product(range(1, p), repeat=3):
            a, b, c = [(l * M[i] - E) % p for l, i in zip(lam, t)]
            if not ((b @ a @ c % p).any() or (a @ c @ b % p).any() or (c @ b @ a % p).any()): worst += 1
    assert worst == 0
    print(f"3. all {len(T)} three-cut homs Gamma -> SL(2,5) violate BAC = ACB = CBA = 0 under all 64 scalar twists")

if __name__ == '__main__':
    check_identities()
    check_2x2(3, False); check_2x2(5, True)
    if '--full' in sys.argv: check_2x2(5, False)
    check_sl25_threecut()
    print("all checks passed")
