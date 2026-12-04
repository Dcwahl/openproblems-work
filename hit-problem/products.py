"""Which classes of the transfer's domain in rank k, degree n are products of lower-rank classes?

The domains, summed over all ranks, form an algebra: H_*(BV_a) (x) H_*(BV_b) = H_*(BV_(a+b)) by concatenating
divided-power monomials, which preserves A-annihilated elements and passes to GL-coinvariants. Singer's transfer is
an algebra map. So a product of lower-rank classes that is nonzero in the domain while the product of their images
in Ext vanishes lies in the kernel of Tr_k.

For each splitting k = a + b, n = p + q, this takes the domain bases computed by scan.py (scan/fA/f_P.json, computed
here if missing; in rank 1 the classes are u_j = a^(2^j - 1) in degree 2^j - 1), forms every product f (x) g, and
prints its pairings with the basis q_1, q_2, ... of the GL_k-invariants of (QP_k)_n (the class of a product is
determined by these pairings) and whether Tr_k of it is 0. A rank-a class of degree 0 (u_0^a) needs no separate
treatment: its products are products with u_0 = a^(0) of rank-(k - 1) classes, which are listed.

The invariants are read from data/rankK_N_q.txt when that file exists (six variables, degrees 31, 33, 35, 40), and
otherwise from scan/fK/f_N.json (computed here if missing).

Usage: python products.py K N   (rank 6, degrees 31-40: about 20 minutes the first time, while the lower-rank
bases are computed; then seconds to a minute)"""
import sys, os, json
import lambda_transfer as LT
import scan
from certificates import read_blocks

def domain_basis(a, p):
    if a == 1:
        return [[(p,)]] if (p + 1) & p == 0 else []
    if p == 0:
        return []
    fn = os.path.join(scan.OUT, f"f{a}", f"f_{p}.json")
    if not os.path.exists(fn):
        os.makedirs(os.path.dirname(fn), exist_ok=True)
        print(f"  (computing the domain in rank {a}, degree {p})", flush=True)
        scan.degree(a, p, save=fn)
    return [[tuple(m) for m in f] for f in json.load(open(fn))["f"]]

def invariants(k, n):
    fq = os.path.join(scan.REPO, "data", f"rank{k}_{n}_q.txt")
    if os.path.exists(fq):
        return [set(q) for q in read_blocks(fq).values()]
    fn = os.path.join(scan.OUT, f"f{k}", f"f_{n}.json")
    if not os.path.exists(fn):
        os.makedirs(os.path.dirname(fn), exist_ok=True)
        scan.degree(k, n, save=fn)
    return [set(map(tuple, q)) for q in json.load(open(fn))["inv"]]

def main(k, n):
    inv = invariants(k, n)
    names = [f"q_{b + 1}" for b in range(len(inv))]
    B = LT.Elim(LT.admissible(k, n))
    for K in LT.admissible(k - 1, n + 1): B.insert(B.vec(LT.d(K)))
    print(f"rank {k}, degree {n}: invariants {names}; products f (x) g and their pairings <f (x) g, q_b>:", flush=True)
    seen = []
    for a in range(1, k // 2 + 1):
        b = k - a
        for p in range(0, n + 1):
            q = n - p
            if a == b and p > q: continue
            Fa = domain_basis(a, p)
            Fb = domain_basis(b, q) if Fa else []
            for i, f in enumerate(Fa):
                for j, g in enumerate(Fb):
                    w = [x + y for x in f for y in g]
                    assert LT.is_primitive(w)
                    pair = [len(Q.intersection(w)) % 2 for Q in inv]
                    y = LT.phi_elt(w)
                    assert not LT.d_elt(y)
                    r, _ = B.reduce(B.vec(y), full=True)
                    print(f"  D_{a}({p})[{i}] x D_{b}({q})[{j}]: pairing {pair}, "
                          f"Tr_{k} = {'0 (boundary)' if r == 0 else 'nonzero'}", flush=True)
                    seen.append(pair)
    span = {0}
    for v in seen:
        x = sum(c << t for t, c in enumerate(v))
        span |= {s ^ x for s in span}
    print(f"the products span a subspace of dimension {len(span).bit_length() - 1} of the "
          f"{len(inv)}-dimensional domain")
    return seen

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
