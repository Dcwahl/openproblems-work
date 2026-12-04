"""Five variables, Sum's degrees n_d = 2^(d+3) + 2^(d+2) - 4 = 20, 44, 92 (arXiv:2408.06669 v3, Conjecture 1.7 and
the paragraph before it): Tr_5 sends the one-dimensional domain to h_0 g_d, which is not zero.

In the lambda algebra (lambda_transfer.py; boundaries eliminated with the C engine):
  1. H^4 in stems 20 and 44 is one-dimensional. A cycle c_1 representing g_1 is found by elimination.
  2. theta(lambda_I) = lambda_(2I+1) commutes with d (checked on every admissible word of length <= 4 in stems < 24).
     c_2 = theta(c_1) and c_3 = theta(c_2) are cycles. c_2 is not a boundary, so it spans H^4 in stem 44 (= g_2).
     H^4 in stem 92 is one-dimensional too (python lambda_ext_c.py 4 92), and c_3 is not a boundary (step 3), so
     c_3 represents g_3.
  3. lambda_0 c_d is not a boundary, so h_0 g_d != 0 (and c_d is not a boundary).
  4. phi_5(f) + lambda_0 c_d is a boundary, where f is the A-annihilated element dual to the invariant
     (inv/5_N_f.json, written by transfer_fast.py 5 N domain). So Tr_5([f]) = h_0 g_d.
Usage: python h0g.py   (about 10 seconds)"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import lambda_transfer as LT
from fastspike import Sparse
from lam import phi_stream

t0 = time.time()
def log(s): print(s + f"   ({time.time()-t0:.0f}s)", flush=True)
def theta(X): return {tuple(2 * i + 1 for i in J) for J in X}
def word(J): return "".join(f"λ_{i}" for i in J)

bad = sum(theta(LT.d(J)) != set(LT.d(tuple(2 * i + 1 for i in J)))
          for s in range(1, 5) for n in range(24) for J in LT.admissible(s, n))
log(f"theta commutes with d on all admissible words of length <= 4 in stems < 24: {bad == 0}")
assert bad == 0

class Boundaries:
    """span of d(Lambda^(s-1)_(n+1)) inside Lambda^s_n, C elimination"""
    def __init__(self, s, n):
        self.basis = LT.admissible(s, n)
        self.index = {J: i for i, J in enumerate(self.basis)}
        self.S = Sparse(len(self.basis))
        for K in LT.admissible(s - 1, n + 1): self.S.insert([self.index[J] for J in LT.d(K)])
    def contains(self, X): return not self.S.normal_form([self.index[J] for J in X])

def h4_basis(n):
    """cycles of Lambda^4_n that are independent modulo boundaries"""
    basis = LT.admissible(4, n)
    out = LT.Elim(LT.admissible(5, n - 1))
    cycles = []
    for i, J in enumerate(basis):
        v, tr = out.reduce(out.vec(LT.d(J)), track=1 << i)
        if v:
            l = v.bit_length() - 1
            out.piv[l], out.combo[l] = v, tr
        else:
            cycles.append(tr)
    B = LT.Elim(basis)
    for K in LT.admissible(3, n + 1): B.insert(B.vec(LT.d(K)))
    H = [c for c in cycles if B.insert(c)]
    return [{basis[j] for j in range(len(basis)) if h >> j & 1} for h in H]

H20, H44 = h4_basis(20), h4_basis(44)
log(f"H^4 in stem 20: dimension {len(H20)}; in stem 44: dimension {len(H44)}")
assert len(H20) == len(H44) == 1
c = {1: H20[0]}
c[2] = theta(c[1]); c[3] = theta(c[2])
for d in (1, 2, 3): assert not LT.d_elt(c[d])
assert not Boundaries(4, 44).contains(c[2])
for d in (1, 2, 3): log(f"c_{d} = " + " + ".join(word(J) for J in sorted(c[d])))

for d, n in ((1, 20), (2, 44), (3, 92)):
    y = set()
    for J in c[d]: y ^= LT.lmul(0, J)
    assert not LT.d_elt(y)
    B = Boundaries(5, n)
    f = [tuple(e) for e in json.load(open(os.path.join(HERE, "inv", f"5_{n}_f.json")))["f"][0]]
    p = phi_stream(f)
    assert not LT.d_elt(p)
    h0g, same = not B.contains(y), B.contains(p ^ y)
    log(f"degree {n}: lambda_0 c_{d} ({len(y)} words) is {'not a boundary, so h_0 g_' + str(d) + ' != 0' if h0g else 'a boundary'}; "
        f"phi_5(f) ({len(f)} terms -> {len(p)} words) + lambda_0 c_{d} is {'a boundary, so Tr_5([f]) = h_0 g_' + str(d) if same else 'NOT a boundary'}")
    assert h0g and same
print("OK: in degrees 20, 44 and 92, Tr_5 sends the domain onto the line of h_0 g_d")
