"""Kameko's squaring and the transfer at chain level, without the theorem that they commute.
For the domain basis f_1 .. f_D of Tr_K in degree M (fast/inv/K_M_f.json) and N = 2M + K, the squares
g_i = Sq^0 f_i (a^(z) -> a^(2z+1) on every term) are A-annihilated in degree N. For every nonzero combination c of
the basis, the script reports whether phi_K(sum c_i f_i) is a boundary in Lambda^K_M (then that class is in the
kernel of Tr_K) and whether phi_K(sum c_i g_i) is a boundary in Lambda^K_N (then Tr_K kills its square). It also
checks phi_K(g_i) = theta(phi_K(f_i)) modulo boundaries (theta: lambda_i -> lambda_(2i+1), Sq^0 on Ext).
The boundary words of Lambda^K_N are indexed as they appear, so Lambda^K_N is never listed.
Needs the domain in degree M: python fast/scan_fast.py K M M noext && python fast/transfer_fast.py K M domain.
Usage: python fast/sq0_chain.py K M     (K = 6, M = 40 or 41: about 2 minutes, 1 GB)"""
import itertools, json, os, sys, time
from functools import lru_cache
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path[:0] = [HERE, REPO]
import lambda_transfer as LT
from fastspike import Sparse
from lam import phi_stream

t0 = time.time()
def log(s): print(s + f"   ({time.time()-t0:.0f}s)", flush=True)
def theta(X): return {tuple(2 * i + 1 for i in J) for J in X}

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

def boundaries(k, n):
    """d(Lambda^(k-1)_(n+1)) in Lambda^k_n, eliminated as it is generated"""
    S, index = Sparse(count(k, n, None)), {}
    for i, K in enumerate(words(k - 1, n + 1)):
        img = LT.d(K)
        if img: S.insert([index.setdefault(pack(J), len(index)) for J in img])
        if i % 50000 == 0:
            LT.d.cache_clear()
            if LT.lmul.cache_info().currsize > 400_000: LT.lmul.cache_clear(); LT.rmul.cache_clear()
    LT.d.cache_clear()
    return S, index

def is_boundary(S, index, y):
    return not S.normal_form([index.setdefault(pack(J), len(index)) for J in y])

def combine(ys, c):
    out = set()
    for ci, y in zip(c, ys):
        if ci: out ^= y
    return out

k, m = int(sys.argv[1]), int(sys.argv[2])
N = 2 * m + k
fn = os.path.join(HERE, "inv", f"{k}_{m}_f.json")
if not os.path.exists(fn):
    sys.exit(f"missing {fn}: run python fast/scan_fast.py {k} {m} {m} noext && python fast/transfer_fast.py {k} {m} domain")
F = [set(map(tuple, f)) for f in json.load(open(fn))["f"]]
G = [{tuple(2 * z + 1 for z in T) for T in f} for f in F]
for g in G: assert LT.is_primitive(g)
PF, PG = [phi_stream(f) for f in F], [phi_stream(g) for g in G]
for y in PF + PG: assert not LT.d_elt(y)
LT.rmul.cache_clear(); LT.lmul.cache_clear(); LT.d.cache_clear()
log(f"degree {m}: {len(F)} classes ({[len(f) for f in F]} terms); their squares in degree {N} are A-annihilated; "
    f"phi_{k}: {[len(y) for y in PF]} and {[len(y) for y in PG]} words")
combos = [c for c in itertools.product((0, 1), repeat=len(F)) if any(c)]
S, index = boundaries(k, m)
kernel_m = [c for c in combos if is_boundary(S, index, combine(PF, c))]
log(f"stem {m}: boundaries of rank {S.rank()}; the classes sum c_i f_i with Tr_{k} = 0: c in {[list(c) for c in kernel_m]}")
del S, index
S, index = boundaries(k, N)
kernel_N = [c for c in combos if is_boundary(S, index, combine(PG, c))]
log(f"stem {N}: boundaries of rank {S.rank()}; the squares sum c_i Sq^0 f_i with Tr_{k} = 0: c in {[list(c) for c in kernel_N]}")
same = all(is_boundary(S, index, theta(PF[i]) ^ PG[i]) for i in range(len(F)))
log(f"stem {N}: phi_{k}(Sq^0 f_i) = theta phi_{k}(f_i) modulo boundaries for every i: {same}")
assert same
print(json.dumps({"k": k, "m": m, "N": N, "kernel_m": kernel_m, "kernel_N_of_squares": kernel_N}), flush=True)
