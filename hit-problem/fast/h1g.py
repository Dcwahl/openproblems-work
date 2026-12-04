"""Five variables, Kameko's Sq^0 on the classes of fast/h0g.py: a^(z) -> a^(2z+1) sends the A-annihilated element f
dual to the invariant in degree n = 20, 44 to an A-annihilated element Sq^0 f in degree 2n + 5 = 45, 93. Tr_5 turns
Kameko's Sq^0 into Sq^0 on Ext (theta: lambda_i -> lambda_(2i+1) in the lambda algebra), so Tr_5(Sq^0 [f]) should be
Sq^0(h_0 g_d) = h_1 g_(d+1). Checked directly, with c_d as in h0g.py:
  1. lambda_1 c_(d+1) is a cycle and not a boundary, so h_1 g_(d+1) != 0;
  2. phi_5(Sq^0 f) + lambda_1 c_(d+1) is a boundary, so Tr_5(Sq^0 [f]) = h_1 g_(d+1); in particular Sq^0 [f] != 0.
Needs inv/5_20_f.json and inv/5_44_f.json (python transfer_fast.py 5 N domain).
Usage: python h1g.py   (about 10 seconds)"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import lambda_transfer as LT
from fastspike import Sparse
from lam import phi_stream

t0 = time.time()
def log(s): print(s + f"   ({time.time()-t0:.0f}s)", flush=True)
def theta(X): return {tuple(2 * i + 1 for i in J) for J in X}

class Boundaries:
    """span of d(Lambda^(s-1)_(n+1)) inside Lambda^s_n, C elimination"""
    def __init__(self, s, n):
        self.basis = LT.admissible(s, n)
        self.index = {J: i for i, J in enumerate(self.basis)}
        self.S = Sparse(len(self.basis))
        for K in LT.admissible(s - 1, n + 1): self.S.insert([self.index[J] for J in LT.d(K)])
    def contains(self, X): return not self.S.normal_form([self.index[J] for J in X])

def h4_basis(n):
    """cycles of Lambda^4_n that are independent modulo boundaries (as in h0g.py)"""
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

H20 = h4_basis(20)
assert len(H20) == 1
c = {1: H20[0]}
c[2] = theta(c[1]); c[3] = theta(c[2])
for d in (1, 2, 3): assert not LT.d_elt(c[d])
for d, n in ((1, 20), (2, 44)):
    m = 2 * n + 5
    f = [tuple(e) for e in json.load(open(os.path.join(HERE, "inv", f"5_{n}_f.json")))["f"][0]]
    g = {tuple(2 * e + 1 for e in T) for T in f}
    assert LT.is_primitive(g)
    y = set()
    for J in c[d + 1]: y ^= LT.lmul(1, J)
    assert not LT.d_elt(y)
    p = phi_stream(g)
    assert not LT.d_elt(p)
    B = Boundaries(5, m)
    nonzero, same = not B.contains(y), B.contains(p ^ y)
    log(f"degree {m} = 2*{n} + 5: lambda_1 c_{d+1} ({len(y)} words) is {'not a boundary, so h_1 g_' + str(d + 1) + ' != 0' if nonzero else 'a boundary'}; "
        f"phi_5(Sq^0 f) ({len(g)} terms -> {len(p)} words) + lambda_1 c_{d+1} is "
        f"{'a boundary, so Tr_5(Sq^0 [f]) = h_1 g_' + str(d + 1) if same else 'NOT a boundary'}")
    assert nonzero and same
print("OK: in degrees 45 and 93, Tr_5 sends Kameko's Sq^0 of the classes of degrees 20 and 44 to h_1 g_2 and h_1 g_3")
