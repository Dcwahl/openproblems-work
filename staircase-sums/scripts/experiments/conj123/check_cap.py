"""Cross-check (A) sequence subtraction vs (B) lattice-path DP; then test CGHMP (6.4) normalisation:
cap_X(T) - (T^2 + per*T)/(2 vol) eventually periodic mod vol (Wormleighton Thm 5.11 (club))."""
import sys
from fractions import Fraction as Fr
import numpy as np
from ech import per_vol, convex_weights, ech_convex, cap_from_seq, cap_lattice_paths

polys = {
    'B(1)': [(0, 1), (1, 0)],
    'P(1,1)': [(0, 1), (1, 1), (1, 0)],
    'E(1,2)': [(0, 1), (2, 0)],
    'E(3,4)': [(0, 3), (4, 0)],
    'P(1,2)': [(0, 2), (1, 2), (1, 0)],
    '(3;1)': [(0, 2), (1, 2), (3, 0)],
    'per4vol4 (0,2),(1,1),(2,0)?': [(0, 2), (2, 0)],  # placeholder replaced below
    'pentagon (0,2),(1,2),(2,1),(2,0)': [(0, 2), (1, 2), (2, 1), (2, 0)],
    'quad (0,3),(1,3),(4,0)': [(0, 3), (1, 3), (4, 0)],
    'quad (0,2),(2,1),(4,0)': [(0, 2), (2, 1), (4, 0)],
}
del polys['per4vol4 (0,2),(1,1),(2,0)?']
TD = int(sys.argv[1]) if len(sys.argv) > 1 else 24
for name, V in polys.items():
    per, vol = per_vol(V)
    b, bs = convex_weights(V)
    Tm = max(80, 8 * vol)
    K = (Tm * Tm + per * Tm) // (2 * vol) + 4 * per + 50
    c = ech_convex(b, bs, K, slack=4)
    capA = cap_from_seq(c, Tm)
    capB = cap_lattice_paths(V, TD)
    agree = np.array_equal(capA[:TD + 1], capB)
    # (6.4) residual
    G = [Fr(int(capA[T])) - Fr(T * T + per * T, 2 * vol) for T in range(Tm + 1)]
    # eventual periodicity mod vol: compare last two periods
    # find first T from which periodic up to 300
    T0 = None
    for t0 in range(0, Tm + 1 - vol):
        if all(G[t] == G[t + vol] for t in range(t0, Tm + 1 - vol)):
            T0 = t0
            break
    Gam = [str(g) for g in G[Tm - vol + 1:Tm + 1]]
    print(f'{name:36s} per={per} vol={vol} w=({b};{bs}) DP==seqsub(T<={TD}): {agree}  periodic mod vol from T0={T0} (checked to {Tm}); Gamma over last period: {Gam[:8]}{"..." if vol > 8 else ""}')
