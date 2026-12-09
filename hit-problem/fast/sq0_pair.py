"""Kameko's squaring on the kernel of Tr_K, and the Kameko chain it starts. For degree M: the kernel of Tr_K on the
domain (combinations of the basis f_i whose phi_K is a boundary in Lambda^K_M), the squares Sq^0 f_i (a^(z) ->
a^(2z+1)), and their pairings with the GL_K-invariants in degree N = 2M + K (fast/inv/K_N.json, from
scan_fast.py). A square that pairs to 1 with some invariant is nonzero in the domain in degree N. If it is the square
of a kernel class, Tr_K kills it (fast/sq0_chain.py checks this at chain level; it also follows from
Tr_K Sq^0 = Sq^0 Tr_K), so Tr_K is not injective in degree N. If moreover mu(2^i (N + K) - K) = K for i >= 1,
Kameko's isomorphisms carry it on to a nonzero kernel class in each of those degrees.
The script also prints the pairing matrix of all the Sq^0 f_i with the invariants: rank = number of invariants means
the squares span the domain in degree N.
Needs the domain in degree M (scan_fast.py K M M noext, transfer_fast.py K M domain) and the invariants in degree N
(scan_fast.py K N N noext).
Usage: python fast/sq0_pair.py K M [M ...]"""
import itertools, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path[:0] = [HERE, REPO]
import lambda_transfer as LT
from fastspike import Sparse
from lam import phi_stream

t0 = time.time()
def log(s): print(s + f"   ({time.time()-t0:.0f}s)", flush=True)
def alpha(x): return bin(x).count("1")
def mu(n):
    r = 0
    while alpha(n + r) > r: r += 1
    return r

def load(k, n, suffix):
    for d in (os.path.join(HERE, "inv"),):
        fn = os.path.join(d, f"{k}_{n}{suffix}.json")
        if os.path.exists(fn):
            x = json.load(open(fn))
            if suffix == "_f": x = x["f"]
            elif isinstance(x, dict): x = x["inv"]
            return [[tuple(m) for m in p] for p in x]
    return None

def xor_all(sets):
    out = set()
    for s in sets: out ^= s
    return out

k = int(sys.argv[1])
for m in map(int, sys.argv[2:]):
    N = 2 * m + k
    F = load(k, m, "_f")
    if not F: log(f"k={k}, m={m}: no domain"); continue
    basis = LT.admissible(k, m)
    index = {J: i for i, J in enumerate(basis)}
    S = Sparse(len(basis))
    for K in LT.admissible(k - 1, m + 1): S.insert([index[J] for J in LT.d(K)])
    phis = [phi_stream(set(f)) for f in F]
    for p in phis: assert not LT.d_elt(p)
    kernel = [c for c in itertools.product((0, 1), repeat=len(F))
              if any(c) and not S.normal_form([index[J] for J in xor_all(p for p, ci in zip(phis, c) if ci)])]
    log(f"k={k}, m={m}: domain of dimension {len(F)}; kernel of Tr_{k}: combinations {kernel}")
    Q = load(k, N, "")
    if Q is None: log(f"  degree {N}: invariants not computed yet"); continue
    chain = [(2 ** i) * (N + k) - k for i in range(1, 6)]
    # the whole domain: pairings of Sq^0 f_i (all basis classes) with the invariants in degree N
    Qs = [set(q) for q in Q]
    P = [[sum(tuple(2 * e + 1 for e in mm) in qs for mm in f) & 1 for qs in Qs] for f in F]
    def rank2(rows):
        rows = [int("".join(map(str, r)) or "0", 2) for r in rows]; r = 0
        for b in range(len(Q) - 1, -1, -1):
            piv = next((x for x in rows if x >> b & 1), None)
            if piv is None: continue
            rows = [x ^ piv if x >> b & 1 and x != piv else x for x in rows if x != piv]; r += 1
        return r
    rk = rank2(P)
    log(f"  degree {N}: {len(Q)} invariants; pairing matrix of Sq^0 f_i with them {P}, rank {rk}: Sq^0 maps the "
        f"degree-{m} domain {'ONTO' if rk == len(Q) else 'not onto'} the degree-{N} domain, "
        f"{'injectively' if rk == len(F) else 'NOT injectively'}")
    for c in kernel:
        g = {tuple(2 * e + 1 for e in mm) for mm in xor_all(set(f) for f, ci in zip(F, c) if ci)}
        assert LT.is_primitive(g)
        v = [sum(mm in qs for mm in g) & 1 for qs in Qs]
        if any(v):
            log(f"  Sq^0 of kernel class {c}: degree {N} (mu {mu(N)}, {len(Q)} invariants), pairings {v} -> NONZERO, "
                f"so Tr_{k} is NOT INJECTIVE in degree {N}")
            mus = [mu(n) for n in chain]
            log(f"  Kameko chain {chain}: mu {mus}" + (f" -> all {k}: Tr_{k} is not injective in every degree "
                f"2^i ({N + k}) - {k}, i >= 0" if all(x == k for x in mus) else ""))
        else:
            log(f"  Sq^0 of kernel class {c}: degree {N} ({len(Q)} invariants), pairings {v} -> zero in the domain")
