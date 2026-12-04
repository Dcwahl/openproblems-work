"""Five variables, degrees N = 2m + 5 with mu(N) = 5 (Kameko's degrees). Kameko's squaring a^(z) -> a^(2z+1) is then an
isomorphism from the domain of Tr_5 in degree m onto the domain in degree N, and Tr_5(Sq^0 x) = Sq^0 Tr_5(x), where Sq^0
on Ext is theta: lambda_i -> lambda_(2i+1) on the lambda algebra (h1g.py checks this in degrees 45 and 93; sq0 checks
in other degrees agree). So Tr_5 is injective in degree N exactly when the cycles theta(phi_5(f_i)), for a basis f_i of
the domain in degree m, are linearly independent modulo the boundaries d(Lambda^4_(N+1)) in Lambda^5_N. M:2 applies
the squaring twice (N = 2(2m + 5) + 5), and so on. The boundary words are indexed as they appear, so Lambda^5_N is
never listed.
Needs the domain in degree m: python fast/scan_fast.py 5 m m noext && python fast/transfer_fast.py 5 m domain
(scan/f5/ from scan.py also works).
Usage: python kameko5.py M[:STEPS] [M[:STEPS] ...]    e.g. python kameko5.py 47 49 53   (degrees 99, 103, 111)"""
import json, os, sys, time
from functools import lru_cache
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
def theta(X): return {tuple(2 * i + 1 for i in J) for J in X}

def domain_f(n):
    for fn in (os.path.join(HERE, "inv", f"5_{n}_f.json"), os.path.join(REPO, "scan", "f5", f"f_{n}.json")):
        if os.path.exists(fn): return [[tuple(m) for m in f] for f in json.load(open(fn))["f"]]
    sys.exit(f"missing the domain in degree {n}: run python fast/scan_fast.py 5 {n} {n} noext && "
             f"python fast/transfer_fast.py 5 {n} domain")

@lru_cache(maxsize=None)
def count(left, rem, last):
    """number of admissible words (x_1 .. x_left) with sum rem and x_1 <= 2*last"""
    if left == 0: return 1 if rem == 0 else 0
    top = rem if last is None else min(rem, 2 * last)
    return sum(count(left - 1, rem - x, x) for x in range(top + 1))

def words(s, n):
    """the admissible words of length s and stem n, generated one at a time"""
    acc = []
    def rec(rem, left):
        if left == 0:
            if rem == 0: yield tuple(acc)
            return
        for x in range((rem if not acc else min(rem, 2 * acc[-1])) + 1):
            acc.append(x); yield from rec(rem - x, left - 1); acc.pop()
    yield from rec(n, s)

def pack(J):
    v = 0
    for x in J: v = (v << 9) | x
    return v

results = []
phis = {}
for arg in sys.argv[1:]:
    m, steps = (map(int, arg.split(":")) if ":" in arg else (int(arg), 1))
    N = m
    for _ in range(steps):
        assert mu(2 * N + 5) == 5, f"mu({2 * N + 5}) != 5"
        N = 2 * N + 5
    if m not in phis:
        F = domain_f(m)
        phis[m] = []
        for f in F:
            assert LT.is_primitive(set(f))
            p = phi_stream(set(f)); assert not LT.d_elt(p); phis[m].append(p)
        LT.phi.cache_clear(); LT.rmul.cache_clear(); LT.lmul.cache_clear(); LT.d.cache_clear()   # memory
        log(f"degree {m}: domain of dimension {len(F)}")
    vecs = []
    for p in phis[m]:
        for _ in range(steps): p = theta(p)
        vecs.append(p)
    S = Sparse(count(5, N, None))
    index = {}
    for i, K in enumerate(words(4, N + 1)):
        img = LT.d(K)
        if img: S.insert([index.setdefault(pack(J), len(index)) for J in img])
        if i % 50000 == 0:
            LT.d.cache_clear()
            if LT.lmul.cache_info().currsize > 400_000: LT.lmul.cache_clear(); LT.rmul.cache_clear()
    nb = S.rank()
    rank = sum(bool(S.insert([index.setdefault(pack(J), len(index)) for J in v])) for v in vecs)
    LT.d.cache_clear()
    log(f"degree {N} (Kameko's squaring applied {steps} time(s) to degree {m}): boundaries of rank {nb}; "
        f"the {len(vecs)} transfers are independent: {rank == len(vecs)}, so Tr_5 is "
        f"{'injective' if rank == len(vecs) else 'NOT INJECTIVE'} in degree {N}")
    results.append((N, rank == len(vecs)))
print("OK" if all(ok for _, ok in results) else "NOT INJECTIVE somewhere", [N for N, _ in results])
