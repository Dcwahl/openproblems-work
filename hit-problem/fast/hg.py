"""Five variables: the products h_j g_d in Ext^5, in every stem up to 92. Which are nonzero, and which are in the image
of Tr_5? g_1 = g (stem 20), g_2 (stem 44) and g_3 (stem 92) are represented in the lambda algebra by c_1 (spanning
H^4 in stem 20), c_2 = theta c_1 and c_3 = theta c_2, as in h0g.py; h_j g_d is represented by lambda_(2^j - 1) c_d.
In each stem: is the cycle a boundary (then h_j g_d = 0), and is it in the span of the boundaries and the transfers
phi_5(f) of a basis of the domain (then h_j g_d is in the image of Tr_5)?
Stems 20, 44, 45 and 92 are in h0g.py and h1g.py; h_3 g_1 lies in stem 27, where Ext^5 is 0.
Needs the domains: python fast/scan_fast.py 5 N N noext for N = 21, 23, 35, 47, 51, 59, 75, 83, then
python fast/transfer_fast.py 5 N domain for N = 21, 35, 47, 75, 83 (a few seconds each; scan/f5/ from scan.py also works).
Usage: python hg.py   (about 15 seconds)"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path[:0] = [HERE, REPO]
import lambda_transfer as LT
from fastspike import Sparse
from lam import phi_stream

t0 = time.time()
def log(s): print(s + f"   ({time.time()-t0:.0f}s)", flush=True)
def theta(X): return {tuple(2 * i + 1 for i in J) for J in X}

def domain_f(n):
    """the A-annihilated duals of the GL_5-invariants in degree n ([] if there are none)"""
    q = os.path.join(HERE, "inv", f"5_{n}.json")
    if os.path.exists(q) and not json.load(open(q)): return []
    for fn in (os.path.join(HERE, "inv", f"5_{n}_f.json"), os.path.join(REPO, "scan", "f5", f"f_{n}.json")):
        if os.path.exists(fn): return [[tuple(m) for m in f] for f in json.load(open(fn))["f"]]
    sys.exit(f"missing the domain in degree {n}: run python fast/scan_fast.py 5 {n} {n} noext && python fast/transfer_fast.py 5 {n} domain")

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
c[2] = theta(c[1])
stem_g = {1: 20, 2: 44}

def h_times(j, X):
    out = set()
    for J in X: out ^= LT.lmul(2 ** j - 1, J)
    return out

# stem: {name: (nonzero, in the image)}
EXPECT = {21: {"h_1 g_1": (True, True)},
          23: {"h_2 g_1": (True, False)},
          35: {"h_4 g_1": (True, True)},
          47: {"h_2 g_2": (True, True)},
          51: {"h_5 g_1": (True, False), "h_3 g_2": (True, False)},
          59: {"h_4 g_2": (False, True)},
          75: {"h_5 g_2": (True, True)},
          83: {"h_6 g_1": (True, False)}}
for m, expect in EXPECT.items():
    cands = {f"h_{j} g_{d}": h_times(j, c[d]) for d in (1, 2) for j in range(8) if stem_g[d] + 2 ** j - 1 == m}
    assert set(cands) == set(expect)
    basis = LT.admissible(5, m)
    index = {J: i for i, J in enumerate(basis)}
    B = Sparse(len(basis))
    for K in LT.admissible(4, m + 1): B.insert([index[J] for J in LT.d(K)])
    T = Sparse(len(basis))
    for K in LT.admissible(4, m + 1): T.insert([index[J] for J in LT.d(K)])
    F = domain_f(m)
    for f in F:
        assert LT.is_primitive(set(f))
        p = phi_stream(set(f))
        assert not LT.d_elt(p)
        assert T.insert([index[J] for J in p]), "a transfer is zero or dependent"
    found = {}
    for name, y in cands.items():
        assert not LT.d_elt(y), name
        cols = [index[J] for J in y]
        found[name] = (bool(B.normal_form(cols)), not T.normal_form(cols))
    log(f"stem {m}: domain of dimension {len(F)}, its transfers independent; " + "; ".join(
        f"{name} {'is nonzero' if nz else '= 0'}, {'in' if im else 'NOT in'} the image of Tr_5" for name, (nz, im) in found.items()))
    assert found == expect, (m, found)
    if m == 51:
        same = not B.normal_form([index[J] for J in cands["h_5 g_1"] ^ cands["h_3 g_2"]])
        log(f"stem 51: h_5 g_1 + h_3 g_2 is {'a boundary, so h_5 g_1 = h_3 g_2' if same else 'NOT a boundary'}")
        assert same
print("OK: through stem 92, Tr_5 misses h_2 g_1 (23), h_5 g_1 = h_3 g_2 (51) and h_6 g_1 (83), and hits the other nonzero h_j g_d")
