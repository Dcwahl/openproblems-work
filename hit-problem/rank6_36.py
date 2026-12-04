"""Six variables, degree 36: dim (QP_6)_36, its GL_6-invariants, and Phuc's polynomials zeta_1, zeta_2
(arXiv:2509.09455v12, Theorem 1.2: the invariants are spanned by [zeta_1], [zeta_2]; with Ext_A^{6,42} one-dimensional
this makes Singer's transfer Tr_6 non-injective).
Uses spike.py's SplitSpike: one Singer-criterion-reduced space per number of variables used.
Usage: python rank6_36.py      (about 5 minutes, 1.6 GB)"""
import os, time
from spike import SplitSpike, split_invariants, gl_images

HERE = os.path.dirname(os.path.abspath(__file__))
def read_blocks(path):
    out, cur = {}, None
    for line in open(path):
        line = line.split("#")[0].strip()
        if not line: continue
        if not line[0].isdigit(): cur = out.setdefault(line, []); continue
        cur.append(tuple(int(x) for x in line.split()))
    return out

t0 = time.time()
X = SplitSpike(6, 36, log=lambda s: print(s, flush=True) if s.startswith("P_") else None)
print(f"dim (QP_6)_36 = {X.dim_Q()}   ({time.time()-t0:.0f}s)", flush=True)
Z = read_blocks(os.path.join(HERE, "data", "phuc36_zeta.txt"))
c = {k: X.coords(v) for k, v in Z.items()}
c1, c2 = c["zeta_1"], c["zeta_2"]
indep = c1 != 0 and c2 != 0 and c1 != c2
print(f"[zeta_1] and [zeta_2] are nonzero and linearly independent: {indep}")
names = ["swap x1 <-> x2", "cycle x_i -> x_(i+1)", "transvection x1 -> x1 + x2"]
allinv = True
for k, v in Z.items():
    for g in range(3):
        img = [m for e in v for m in gl_images(e)[g]]
        ok = X.coords(img) == c[k]
        allinv &= ok
        print(f"  {k}: {names[g]}: g(zeta) - zeta is hit: {ok}", flush=True)
inv = split_invariants(X)
print(f"dim (QP_6)_36^GL_6 = {len(inv)}   ({time.time()-t0:.0f}s)")
span = {0}
for p in inv:
    v = X.coords(p); span |= {a ^ v for a in span}
inside = c1 in span and c2 in span
print(f"[zeta_1], [zeta_2] lie in the invariant space: {inside}")
assert indep and allinv and inside and len(inv) == 2
print("OK")
