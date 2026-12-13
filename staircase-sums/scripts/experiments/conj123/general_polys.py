"""Brute-force convex lattice polygons (any shape) with a smooth (unimodular) vertex = CGHMP convex toric
domains after an AGL(2,Z) move. Report which (B=per, 2A=vol) with rational a0 are realisable, and whether
a monotone (Wormleighton-type) representative exists."""
from fractions import Fraction as Fr
from math import gcd, isqrt
from itertools import combinations
import sys

def hull(pts):
    pts = sorted(set(pts))
    if len(pts) < 3: return pts
    def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

def invariants(H):
    n = len(H); B = 0; A2 = 0; smooth = False; mono_any = False
    for i in range(n):
        x1, y1 = H[i]; x2, y2 = H[(i+1) % n]
        B += gcd(abs(x2-x1), abs(y2-y1)); A2 += x1*y2 - x2*y1
    for i in range(n):
        p, a, c = H[i], H[i-1], H[(i+1) % n]
        e1 = (a[0]-p[0], a[1]-p[1]); e2 = (c[0]-p[0], c[1]-p[1])
        g1 = gcd(abs(e1[0]), abs(e1[1])); g2 = gcd(abs(e2[0]), abs(e2[1]))
        e1 = (e1[0]//g1, e1[1]//g1); e2 = (e2[0]//g2, e2[1]//g2)
        if abs(e1[0]*e2[1] - e1[1]*e2[0]) == 1:
            smooth = True
            # put p at origin, e2 -> (1,0), e1 -> (0,1) ; check monotone (non-increasing upper boundary)
            # M maps e2->(1,0), e1->(0,1): M = inverse of [e2 e1]
            d = e2[0]*e1[1] - e1[0]*e2[1]
            def M(v):
                return ((e1[1]*v[0] - e1[0]*v[1]) // d, (-e2[1]*v[0] + e2[0]*v[1]) // d)
            Q = [M((q[0]-p[0], q[1]-p[1])) for q in H]
            # monotone iff every edge not on axes has dx*dy <= 0
            ok = True
            m = len(Q)
            for j in range(m):
                u, v = Q[j], Q[(j+1) % m]
                dx, dy = v[0]-u[0], v[1]-u[1]
                if (u[1] == 0 and v[1] == 0) or (u[0] == 0 and v[0] == 0): continue
                if dx * dy > 0: ok = False
            mono_any = mono_any or ok
    return B, abs(A2), smooth, mono_any

N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
grid = [(x, y) for x in range(N+1) for y in range(N+1)]
found = {}
import random
# enumerate hulls of subsets of size 3..6 containing (0,0) — exhaustive over vertex sets is heavy; use all
# subsets of size <= 5 of the grid
cnt = 0
for k in range(2, 6):
    for S in combinations(grid[1:], k):
        H = hull([(0, 0)] + list(S))
        if len(H) < 3: continue
        B, A2, smooth, mono = invariants(H)
        if not smooth: continue
        r = Fr(B*B, A2) - 2
        if r < 2: continue
        D = r*r - 4
        if isqrt(D.numerator)**2 != D.numerator or isqrt(D.denominator)**2 != D.denominator: continue
        key = (B, A2)
        f = found.setdefault(key, [False, None])
        if mono: f[0] = True
        if f[1] is None: f[1] = H
for (B, A2), (mono, H) in sorted(found.items()):
    r = Fr(B*B, A2) - 2; s = Fr(isqrt((r*r-4).numerator), isqrt((r*r-4).denominator)); a0 = (r+s)/2
    p, q = a0.numerator, a0.denominator
    print(f'per={B:3d} vol={A2:3d} a0={str(a0):4s} residual={B == 2*(p+q) and A2 == 4*p*q}  monotone rep exists={mono}  e.g. {H}')
