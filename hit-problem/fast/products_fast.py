"""Which classes of the rank-k, degree-n domain of Tr_k are products of lower-rank classes? As ../products.py, but the
invariants come from ../data/rankK_N_q.txt, pairings are computed without expanding the product, and Tr is computed
(with the C elimination of the lambda-algebra boundaries) only for products that are nonzero in the domain.
Lower-rank domain bases come from inv/A_P_f.json (transfer_fast.py A P domain) if present, else from
../scan/fA/f_P.json, computed by ../scan.py if missing.
Usage: python products_fast.py K N [DIR]   (DIR holds rankK_N_q.txt; default ../data)"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path[:0] = [HERE, REPO]
from fastspike import Sparse
import lambda_transfer as LT
import scan
from certificates import read_blocks
from lam import phi_stream

def domain_basis(a, p):
    if a == 1: return [[(p,)]] if (p + 1) & p == 0 else []
    if p == 0: return []
    fast = os.path.join(HERE, "inv", f"{a}_{p}_f.json")      # written by transfer_fast.py A P domain
    if os.path.exists(fast): return [[tuple(m) for m in f] for f in json.load(open(fast))["f"]]
    fn = os.path.join(scan.OUT, f"f{a}", f"f_{p}.json")
    if not os.path.exists(fn):
        os.makedirs(os.path.dirname(fn), exist_ok=True)
        print(f"  (computing the domain in rank {a}, degree {p})", flush=True)
        scan.degree(a, p, save=fn)
    return [[tuple(m) for m in f] for f in json.load(open(fn))["f"]]

k, n = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time()
Q = read_blocks(os.path.join(sys.argv[3] if len(sys.argv) > 3 else os.path.join(REPO, "data"), f"rank{k}_{n}_q.txt"))
inv = [list(Q[f"q_{b}"]) for b in range(1, len(Q) + 1)]
print(f"rank {k}, degree {n}: {len(inv)} invariants", flush=True)
basis = LT.admissible(k, n); index = {J: i for i, J in enumerate(basis)}
S = Sparse(len(basis))
for K in LT.admissible(k - 1, n + 1): S.insert([index[J] for J in LT.d(K)])
print(f"Lambda^{k}_{n}: {len(basis)} words, boundaries of rank {S.rank()}   ({time.time()-t0:.0f}s)", flush=True)
seen = []
for a in range(1, k // 2 + 1):
    b = k - a
    for p in range(0, n + 1):
        q = n - p
        if a == b and p > q: continue
        Fa = domain_basis(a, p)
        if not Fa: continue
        Fb = domain_basis(b, q)
        for i, f in enumerate(Fa):
            fs = set(f)
            for j, g in enumerate(Fb):
                gs = set(g)
                pair = [sum(1 for e in Qb if e[:a] in fs and e[a:] in gs) % 2 for Qb in inv]
                note = ""
                if any(pair):
                    if len(f) * len(g) <= 3_000_000:
                        y = phi_stream([x + z for x in f for z in g])
                        nf = S.normal_form([index[J] for J in y])
                        note = ", Tr = 0" if not nf else ", Tr != 0"
                    else: note = f", Tr not computed ({len(f)} x {len(g)} terms)"
                    print(f"  D_{a}({p})[{i}] x D_{b}({q})[{j}] ({len(f)} x {len(g)} terms): pairing {pair}{note}   "
                          f"({time.time()-t0:.0f}s)", flush=True)
                seen.append(pair)
span = {0}
for v in seen:
    x = sum(c << t for t, c in enumerate(v))
    span |= {s ^ x for s in span}
print(f"{len(seen)} products; they span a subspace of dimension {len(span).bit_length() - 1} of the {len(inv)}-dimensional "
      f"domain   ({time.time()-t0:.0f}s)")
