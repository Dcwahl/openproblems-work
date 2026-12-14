"""All monotone lattice domains of height <= YMAX with weights (p+4; p, 2^4): edges (a,-c) primitive, c >= 0,
flattest first, lattice perimeter (incl. axes) = 2p + 4."""
import sys
from math import gcd
from fractions import Fraction as Fr
from certq import R
from ech import convex_weights, per_vol
def run(p, YMAX):
    per = 2 * p + 4; target = (p + 4, [p, 2, 2, 2, 2]); found = []
    dirs = sorted([(a, c) for a in range(0, per) for c in range(0, YMAX + 1) if (a, c) != (0, 0) and gcd(a, c) == 1],
                  key=lambda t: Fr(t[1], t[0]) if t[0] else Fr(10 ** 9))
    def rec(i, used, Y, edges):
        # used = sum of m over edges (boundary lattice length); axes add x0 + y0
        X = sum(a * m for a, c, m in edges)
        if edges and used + X + Y == per and X > 0 and Y > 0:
            V = [(0, Y)]; x, y = 0, Y
            for a, c, m in edges:
                x += a * m; y -= c * m; V.append((x, y))
            if per_vol(V) == (per, 8 * p):
                w = convex_weights(V)
                if (w[0], list(w[1])) == target: found.append(V)
        for j in range(i, len(dirs)):
            a, c = dirs[j]; m = 1
            while used + m + X + m * a + Y + m * c <= per and Y + m * c <= YMAX:
                edges.append((a, c, m)); rec(j + 1, used + m, Y + m * c, edges); edges.pop(); m += 1
    rec(0, 0, 0, [])
    return found
for p in [7, 9, 11, 13, 15, 17]:
    f = run(p, 7)
    print(p, len(f), f[:3], flush=True)
