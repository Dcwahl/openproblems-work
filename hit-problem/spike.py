"""(QP_k)_N and its GL_k-invariants, using Singer's criterion to discard most monomials.

Singer's criterion (W. M. Singer, Math. Z. 1991; stated e.g. as Theorem 2.? in Sum, arXiv:2408.06669): let z be the
minimal spike of degree N, the monomial with exponents 2^t1 - 1, ..., 2^th - 1 where t1 > ... > t_(h-1) >= th > 0
and h <= k. Every monomial whose weight vector is smaller than that of z is hit.

So P^< (the span of those monomials) lies inside the hit space H, and QP = P/H = (P/P^<) / (H/P^<). We keep only the
columns of weight >= omega(z) and project every hit generator Sq^(2^j)(m) onto them. Eliminating with columns sorted by
(weight vector, exponent vector), as in hitlib, a column is a pivot iff some hit element has that monomial as its
leading (largest) term, because adding terms below omega(z) never changes a leading term >= omega(z). The non-pivot
columns are therefore exactly the admissible monomials in the sense of Kameko and Sum, and their number is dim (QP_k)_N.
Only the last statement (that nothing below omega(z) survives) uses Singer's theorem.

The hit generators are found backwards: x^t is a term of Sq^r(x^b) iff c = t - b >= 0 has |c| = r and each c_i is a
bitwise submask of b_i = t_i - c_i (Cartan formula and Lucas' theorem), so every relevant pair (b, r) is reached from
some kept column t.

Usage: python spike.py N [k=K] [inv] [list FILE]    (k defaults to 5; "inv" also computes the GL_k-invariants; "list"
writes the admissible monomials, one exponent vector per line)"""
import sys, time
from itertools import combinations
from collections import Counter, defaultdict
from hitlib import weight

def min_spike(N, k):
    """exponent vector of Singer's minimal spike of degree N in P_k, or None if there is none"""
    found = []
    def rec(rem, ts):
        if rem == 0:
            found.append(tuple(ts)); return
        if len(ts) == k: return
        hi = ts[-1] if ts else rem.bit_length()
        for t in range(hi, 0, -1):
            v = (1 << t) - 1
            if v > rem: continue
            if ts and t == ts[-1] and rem != v: continue      # only the last two exponents may be equal
            rec(rem - v, ts + [t])
    rec(N, [])
    assert len(found) <= 1, found
    if not found: return None
    ts = found[0]
    return tuple((1 << t) - 1 for t in ts) + (0,) * (k - len(ts))

def weight_vectors(N, k, length=8):
    out = []
    def rec(i, R, acc):
        if R == 0:
            out.append(tuple(acc + [0] * (length - i))); return
        if i == length: return
        for w in range(R % 2, min(k, R) + 1, 2):
            rec(i + 1, (R - w) // 2, acc + [w])
    rec(0, N, [])
    return out

def monomials_of_weight(w, k):
    res = [(0,) * k]
    for j, wj in enumerate(w):
        if wj:
            res = [tuple(a | (1 << j) if i in S else a for i, a in enumerate(e))
                   for e in res for S in combinations(range(k), wj)]
    return res

def _submask_parts(a):
    """all c with c a bitwise submask of a - c (so x^(a-c) contributes x^a to Sq^c(x^(a-c)))"""
    return [c for c in range(a // 2 + 1) if c & (a - c) == c]

class SpikeHitSpace:
    def __init__(self, k, N, positive=False, log=print):
        """positive: only monomials using all k variables (P_k^+). Their hit generators are again positive, because
        Sq^r(x^b) has the same variables as x^b."""
        assert N < 256
        self.k, self.N, self.positive = k, N, positive
        z = min_spike(N, k)
        self.spike = z
        if z is None:                      # mu(N) > k: everything is hit (Wood's theorem); nothing to keep
            self.wmin, self.mons, self.col, self.piv, self.nrows = None, [], {}, {}, 0
            return
        self.wmin = weight(z)
        mons = [e for w in weight_vectors(N, k) if w >= self.wmin for e in monomials_of_weight(w, k)
                if not positive or all(e)]
        mons.sort(key=lambda e: (weight(e), e))
        self.mons, self.col = mons, {e: i for i, e in enumerate(mons)}
        self.piv, self.nrows = {}, 0
        parts = {}
        r = 1
        while 2 * r <= N:
            rows = defaultdict(list)
            for i, t in enumerate(mons):
                lists = []
                for a in t:
                    if a not in parts: parts[a] = _submask_parts(a)
                    lists.append(parts[a])
                last = set(lists[-1])
                def rec(v, rem, acc):
                    if v == k - 1:
                        if rem in last: rows[acc + (t[v] - rem,)].append(i)
                        return
                    for c in lists[v]:
                        if c > rem: break
                        rec(v + 1, rem - c, acc + (t[v] - c,))
                rec(0, r, ())
            for z, cols in rows.items():
                row = 0
                for i in cols: row |= 1 << i
                self._insert(row, (r, z))
            self.nrows += len(rows)
            log(f"  Sq^{r}: {len(rows)} generators, rank so far {len(self.piv)}")
            r *= 2

    def _insert(self, row, gen=None):
        """gen = (r, z): the generator Sq^r(x^z) this row came from (used by subclasses that keep certificates)"""
        piv = self.piv
        while row:
            lead = row.bit_length() - 1
            p = piv.get(lead)
            if p is None:
                piv[lead] = row; return
            row ^= p

    def dim_Q(self):
        return len(self.mons) - len(self.piv)

    def nonpivots(self):
        return [i for i in range(len(self.mons)) if i not in self.piv]

    def project(self, terms):
        """the bitset of a polynomial (list of exponent vectors, mod 2), dropping terms below the minimal spike's
        weight, which are hit by Singer's criterion"""
        v, col = 0, self.col
        for e in terms:
            i = col.get(e)
            if i is not None: v ^= 1 << i
            else: assert weight(e) < self.wmin and sum(e) == self.N and (all(e) or not self.positive)
        return v

    def normal_form(self, v):
        out = 0
        while v:
            lead = v.bit_length() - 1
            p = self.piv.get(lead)
            if p is None: out |= 1 << lead; v ^= 1 << lead
            else: v ^= p
        return out

class SplitSpike:
    """All of P_k in degree N as the direct sum, over the sets J of variables used, of copies of P_|J|^+ (Steenrod
    squares never change which variables occur). One SpikeHitSpace per size |J|; a polynomial is reduced piece by
    piece. A basis of (QP_k)_N is given by the pairs (J, admissible monomial of P_|J|^+)."""
    def __init__(self, k, N, log=print):
        self.k, self.N, self.sp = k, N, {}
        for s in range(1, k + 1):
            S = SpikeHitSpace(s, N, positive=True, log=log)
            log(f"P_{s}^+: kept {len(S.mons)}, rank {len(S.piv)}, dim QP_{s}^+ = {S.dim_Q()}")
            if S.dim_Q(): self.sp[s] = S
        self.basis = [(J, i) for s, S in self.sp.items() for i in S.nonpivots() for J in combinations(range(k), s)]
        self.pos = {b: t for t, b in enumerate(self.basis)}

    def dim_Q(self):
        return len(self.basis)

    def monomial(self, b):
        J, i = b
        e = [0] * self.k
        for j, a in zip(J, self.sp[len(J)].mons[i]): e[j] = a
        return tuple(e)

    def coords(self, terms):
        """coordinates of the class of a polynomial (list of exponent vectors, mod 2) in the basis self.basis"""
        byJ = defaultdict(list)
        for e in terms:
            J = tuple(j for j, a in enumerate(e) if a)
            byJ[J].append(tuple(e[j] for j in J))
        out = 0
        for J, ts in byJ.items():
            S = self.sp.get(len(J))
            if S is None: continue          # every monomial using |J| variables is hit in this degree
            v = S.normal_form(S.project(ts))
            while v:
                lead = v.bit_length() - 1
                out |= 1 << self.pos[(J, lead)]; v ^= 1 << lead
        return out

def split_invariants(X):
    """basis of (QP_k)_N^GL_k for a SplitSpike X, each element as a list of admissible monomials"""
    n = len(X.basis)
    rows = []
    for t, b in enumerate(X.basis):
        r = 0
        for g, img in enumerate(gl_images(X.monomial(b))):
            r |= (X.coords(img) ^ (1 << t)) << (g * n)
        rows.append(r)
    return [[X.monomial(X.basis[t]) for t in range(n) if combo >> t & 1] for combo in kernel(rows)]

# ---- GL_k(F2): generated by the transposition (1 2), the cycle (1 2 ... k) and the transvection x1 -> x1 + x2 ----
def gl_images(e):
    k = len(e)
    swap = (e[1], e[0]) + e[2:]
    cyc = (e[-1],) + e[:-1]            # x_i -> x_(i+1): the exponent of x_(i+1) becomes e_i
    a1, tv, c = e[0], [], e[0]
    while True:                        # (x1 + x2)^a1 = sum over submasks c of a1 of x1^c x2^(a1 - c)  (Lucas)
        tv.append((c, e[1] + a1 - c) + e[2:])
        if c == 0: break
        c = (c - 1) & a1
    return [[swap], [cyc], tv]

def kernel(rows):
    """basis of {x : sum_t x_t rows[t] = 0}, as bitsets over t"""
    basis, ker = {}, []
    for t, r in enumerate(rows):
        combo = 1 << t
        while r:
            lead = r.bit_length() - 1
            if lead in basis: r ^= basis[lead][0]; combo ^= basis[lead][1]
            else: basis[lead] = (r, combo); break
        if r == 0: ker.append(combo)
    return ker

def invariants(H):
    """basis of (QP_k)_N^GL_k, each element as a list of admissible monomials"""
    nonpiv = H.nonpivots()
    pos = {c: t for t, c in enumerate(nonpiv)}
    n = len(nonpiv)
    def coords(v):
        nf, out = H.normal_form(v), 0
        while nf:
            lead = nf.bit_length() - 1
            out |= 1 << pos[lead]; nf ^= 1 << lead
        return out
    rows = [0] * n
    for t, c in enumerate(nonpiv):
        imgs = gl_images(H.mons[c])
        r = 0
        for g, img in enumerate(imgs):
            r |= (coords(H.project(img)) ^ (1 << t)) << (g * n)
        rows[t] = r
    return [[H.mons[nonpiv[t]] for t in range(n) if combo >> t & 1] for combo in kernel(rows)]

if __name__ == "__main__":
    N = int(sys.argv[1]); args = sys.argv[2:]
    K = int(next((a[2:] for a in args if a.startswith("k=")), 5))
    t0 = time.time()
    H = SpikeHitSpace(K, N, log=lambda s: print(s + f"   ({time.time()-t0:.0f}s)", flush=True))
    print(f"degree {N}: minimal spike {H.spike}, weight {H.wmin and H.wmin[:max(i for i, x in enumerate(H.wmin) if x) + 1]}")
    print(f"kept monomials {len(H.mons)}, hit generators {H.nrows}, rank {len(H.piv)}")
    graded, support = Counter(), Counter()
    adm = [H.mons[i] for i in H.nonpivots()]
    for e in adm:
        w = weight(e); graded[w[:max(i for i, x in enumerate(w) if x) + 1]] += 1
        support[sum(1 for a in e if a)] += 1
    for w in sorted(graded, reverse=True): print("  weight", w, ":", graded[w])
    print("  by number of variables used:", dict(sorted(support.items())))
    print(f"dim (QP_{K})_{N} = {H.dim_Q()}   ({time.time()-t0:.0f}s)", flush=True)
    if "list" in args:
        with open(args[args.index("list") + 1], "w") as f:
            for e in adm: f.write(" ".join(map(str, e)) + "\n")
    if "inv" in args:
        inv = invariants(H)
        print(f"dim (QP_{K})_{N}^GL_{K} = {len(inv)}   ({time.time()-t0:.0f}s)")
        for p in inv:
            hw = max(weight(e) for e in p)
            print(f"  invariant: {len(p)} admissible terms, highest weight {hw[:max(i for i, x in enumerate(hw) if x) + 1]}")
