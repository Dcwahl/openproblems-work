"""Ext_A^{s,t}(F2, F2) for the mod 2 Steenrod algebra A, by a minimal free resolution of F2 (small range only).

A has the Milnor basis Sq(r1, r2, ...) of degree sum r_i (2^i - 1). Products follow Milnor's formula: Sq(R) Sq(S) is
the sum over matrices X = (x_ij), i, j >= 0, x_00 omitted, with sum_j 2^j x_ij = r_i (i >= 1) and sum_i x_ij = s_j
(j >= 1), of Sq(T) with t_n = sum_{i+j=n} x_ij, with coefficient prod_n of the multinomial coefficient
(x_n0, x_(n-1)1, ..., x_0n) mod 2, which is 1 iff those numbers have pairwise disjoint binary digits.

A minimal resolution ... -> F_1 -> F_0 = A -> F2 is built one internal degree t at a time: the new generators of F_s
in degree t span a complement of the image of d_s inside the kernel of d_(s-1). Then dim Ext^{s,t} is the number of
generators of F_s in degree t.
Usage: python ext.py SMAX TMAX [s,t ...]     (prints the nonzero dim Ext^{s,t} by stem t - s, then each
requested s,t even when it is zero)"""
import sys
from functools import lru_cache

def milnor_basis(n):
    """all Milnor sequences R (tuples without trailing zeros) of degree n"""
    out = []
    def rec(i, rem, acc):
        if rem == 0:
            out.append(tuple(acc)); return
        d = (1 << i) - 1
        if d > rem: return
        for r in range(rem // d, -1, -1):
            rec(i + 1, rem - r * d, acc + [r])
    rec(1, n, [])
    return [tuple(R[:max([0] + [i + 1 for i, r in enumerate(R) if r])]) for R in out]

@lru_cache(maxsize=None)
def mult(R, S):
    """Sq(R) Sq(S) as a frozenset of Milnor sequences (mod 2)"""
    rows, cols = len(R), len(S)
    result = set()
    # choose rows i = 1..rows: x_i1..x_i,cols with sum_j 2^j x_ij <= r_i; x_i0 is the remainder
    def rec_row(i, X):
        if i > rows:
            # column sums: x_0j = s_j - sum_{i>=1} x_ij must be >= 0
            x0 = []
            for j in range(1, cols + 1):
                v = S[j - 1] - sum(X[k][j] for k in range(rows))
                if v < 0: return
                x0.append(v)
            full = [[None] + x0] + X                      # full[i][j]
            T = []
            for n in range(1, rows + cols + 1):
                acc, tot = 0, 0
                for a in range(0, n + 1):
                    b = n - a
                    if a > rows or b > cols: continue
                    v = full[a][b] if (a, b) != (0, 0) else 0
                    if v is None: v = 0
                    if acc & v: return                    # multinomial coefficient is even
                    acc |= v; tot += v
                T.append(tot)
            while T and T[-1] == 0: T.pop()
            result.symmetric_difference_update({tuple(T)})
            return
        r = R[i - 1]
        def rec_col(j, rem, row):
            if j > cols:
                rec_row(i + 1, X + [[rem] + row])         # x_i0 = rem
                return
            w = 1 << j
            for x in range(rem // w + 1):
                rec_col(j + 1, rem - x * w, row + [x])
        rec_col(1, r, [])
    rec_row(1, [])
    return frozenset(result)

def degree(R):
    return sum(r * ((1 << (i + 1)) - 1) for i, r in enumerate(R))

def resolve(smax, tmax):
    basis = {n: milnor_basis(n) for n in range(tmax + 1)}
    gens = [[] for _ in range(smax + 2)]       # gens[s] = list of (degree, image in F_(s-1) as frozenset of (g, R))
    # F_0: one generator in degree 0, mapping to 1 in F2 (augmentation); kernel of augmentation = A^+ * g0
    gens[0].append((0, None))
    ext = {}
    def free_basis(s, t):
        return [(g, R) for g, (d, _) in enumerate(gens[s]) if d <= t for R in basis[t - d]]
    def apply_d(s, elt):
        """d_s on an element of F_s (set of (g, R)): Sq(R) * d(g)"""
        out = set()
        for g, R in elt:
            for h, S in gens[s][g][1]:
                for T in mult(R, S): out ^= {(h, T)}
        return out
    for t in range(0, tmax + 1):
        for s in range(0, smax + 1):
            if s == 0:
                if t == 0: ext[(0, 0)] = 1
                continue
            # kernel of d_(s-1) in degree t (for s - 1 = 0, kernel of the augmentation: everything of positive degree)
            src = free_basis(s - 1, t)
            idx = {b: i for i, b in enumerate(src)}
            if s - 1 == 0:
                kernel = [1 << i for i, (g, R) in enumerate(src) if R != ()]
            else:
                tgt = free_basis(s - 2, t)
                tidx = {b: i for i, b in enumerate(tgt)}
                rows = []
                for i, b in enumerate(src):
                    v = 0
                    for e in apply_d(s - 1, {b}): v ^= 1 << tidx[e]
                    rows.append(v)
                kernel = nullspace(rows)
            # image of d_s from existing generators of F_s in degree t
            img = []
            for b in free_basis(s, t):
                v = 0
                for e in apply_d(s, {b}): v ^= 1 << idx[e]
                img.append(v)
            piv = {}
            for v in img: insert(piv, v)
            new = 0
            for v in kernel:
                w = reduce(piv, v)
                if w:
                    insert(piv, w)
                    gens[s].append((t, frozenset(src[i] for i in range(len(src)) if w >> i & 1)))
                    new += 1
            if new: ext[(s, t)] = new
    return ext

def insert(piv, v):
    while v:
        l = v.bit_length() - 1
        if l in piv: v ^= piv[l]
        else: piv[l] = v; return

def reduce(piv, v):
    """v modulo the span of piv (one row per leading bit); nonzero iff v is not in that span"""
    out = 0
    while v:
        l = v.bit_length() - 1
        if l in piv: v ^= piv[l]
        else: out |= 1 << l; v ^= 1 << l
    return out

def nullspace(rows):
    basis, ker = {}, []
    for t, r in enumerate(rows):
        combo = 1 << t
        while r:
            l = r.bit_length() - 1
            if l in basis: r ^= basis[l][0]; combo ^= basis[l][1]
            else: basis[l] = (r, combo); break
        if r == 0: ker.append(combo)
    return ker

if __name__ == "__main__":
    smax, tmax = int(sys.argv[1]), int(sys.argv[2])
    ext = resolve(smax, tmax)
    for (s, t), d in sorted(ext.items(), key=lambda x: (x[0][1] - x[0][0], x[0][0])):
        print(f"stem {t - s:3d}  s = {s}:  dim Ext^{{{s},{t}}} = {d}")
    for arg in sys.argv[3:]:                    # e.g. "6,39": report a bidegree even when it is zero
        s, t = map(int, arg.split(","))
        assert s <= smax and t <= tmax
        print(f"requested: dim Ext^{{{s},{t}}} = {ext.get((s, t), 0)}")
