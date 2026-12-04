"""Check spike.py against the full computation. The admissible monomials of (QP_k)_N found by spike.py, which keeps
only monomials of weight >= that of the minimal spike, must equal those found by hitlib from all monomials, support by
support. This tests the code and, in degree N, Singer's criterion itself. Both variants are compared: SpikeHitSpace
(all supports at once) and SplitSpike (one space per number of variables). Optionally also compares the dimensions
of the GL_k-invariants computed both ways.
Usage: python spike_check.py N [k=K] [inv]     (k defaults to 5)"""
import sys, time
from itertools import combinations
from hitlib import HitSpace
from spike import SpikeHitSpace, SplitSpike, invariants, split_invariants

N = int(sys.argv[1])
K = int(next((a[2:] for a in sys.argv[2:] if a.startswith("k=")), 5))
t0 = time.time()
full = set()
for s in range(1, K + 1):
    H = HitSpace(s, N, positive=True)
    adm = [H.mons[i] for i in H.nonpivots()]
    for J in combinations(range(K), s):
        for e in adm:
            v = [0] * K
            for j, a in zip(J, e): v[j] = a
            full.add(tuple(v))
    del H
S = SpikeHitSpace(K, N, log=lambda s: None)
spike = {S.mons[i] for i in S.nonpivots()}
X = SplitSpike(K, N, log=lambda s: None)
split = {X.monomial(b) for b in X.basis}
print(f"k = {K}, degree {N}: full {len(full)}, spike.py {len(spike)}, split {len(split)}, "
      f"identical admissible monomials: {full == spike == split}   ({time.time()-t0:.0f}s)")
assert full == spike == split
if "inv" in sys.argv:
    a, b = len(invariants(S)), len(split_invariants(X))
    print(f"  dim invariants: {a} (all supports at once), {b} (split)")
    assert a == b
