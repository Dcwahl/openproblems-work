"""dim (QP_k)_N and its weight-graded pieces, via the support decomposition
P_k = (+)_J P_J^+ (Steenrod squares never change which variables occur), so dim QP_k(w) = sum_s C(k,s) dim QP_s^+(w).
Usage: python total.py k N [plus]   (with "plus": only P_k^+, the monomials containing every variable)"""
import sys, time
from math import comb
from collections import Counter
from hitlib import HitSpace, weight
k, N = int(sys.argv[1]), int(sys.argv[2]); plus = sys.argv[3:4] == ["plus"]
total, graded = 0, Counter()
for s in ([k] if plus else range(1, k + 1)):
    t0 = time.time()
    H = HitSpace(s, N, positive=True)
    d = H.dim_Q(); total += comb(k, s) * d
    for i in H.nonpivots(): graded[weight(H.mons[i])] += comb(k, s)
    print(f"dim (QP_{s}^+)_{N} = {d}   (monomials {len(H.mons)}, hit rank {len(H.piv)}, {time.time()-t0:.0f}s)", flush=True)
    del H
for w in sorted(graded, reverse=True):
    print("  weight", w[:max(i for i, x in enumerate(w) if x) + 1], ":", graded[w])
print(f"dim (QP_{k}{'^+' if plus else ''})_{N} = {total}")
