"""Referee's own ECH capacities of a monotone lattice convex toric domain X_Omega via convex lattice paths
(Hutchings: c_k(X_Omega) = min{ l_Omega(Lambda) : L(Lambda) >= k+1 }), written independently of ech.py.

Two methods:
  brute(V, T): explicit enumeration of all convex lattice paths with l_Omega <= T; lattice points counted
               directly by testing half-planes (no Pick).
  dp(V, T):    DP over primitive directions processed from the TOP-LEFT (state = current x-coordinate W),
               2A computed from horizontal slices (mirror of ech.py, which builds from the bottom).
V = upper boundary vertices (0,y0) ... (x0,0), lattice points, non-increasing concave.
"""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _H)
from math import gcd
from fractions import Fraction as Fr
import numpy as np


def hfun(V):
    pts = list(V) + [(0, 0)]
    return lambda a, c: max(c * x + a * y for x, y in pts)   # edge (a,-c), outward normal (c,a)


def directions(V, T):
    h = hfun(V)
    D = []
    for a in range(0, T + 1):
        for c in range(0, T + 1):
            if (a, c) == (0, 0) or gcd(a, c) != 1:
                continue
            hv = h(a, c)
            if hv <= T:
                D.append((a, c, hv))
    D.sort(key=lambda t: Fr(t[1], t[0]) if t[0] else Fr(10 ** 9))   # flattest first (horizontal first)
    return D


def brute(V, T):
    """best[t] = max #lattice points over convex lattice paths with l_Omega <= t, t = 0..T."""
    D = directions(V, T)
    best = [1] * (T + 1)   # empty path: the origin alone, L = 1, cost 0

    def count(verts):
        # region under the path: x >= 0, y >= 0, and c*x + a*y <= c*vx + a*vy for each edge
        X = verts[-1][0]; Y = verts[0][1]
        cons = []
        for (x1, y1), (x2, y2) in zip(verts, verts[1:]):
            a, c = x2 - x1, y1 - y2
            cons.append((c, a, c * x1 + a * y1))
        n = 0
        for x in range(X + 1):
            for y in range(Y + 1):
                if all(c * x + a * y <= rhs for c, a, rhs in cons):
                    n += 1
        return n

    def rec(i, edges, cost):
        if edges:
            Y = sum(m * c for a, c, m in edges)
            verts = [(0, Y)]
            x, y = 0, Y
            for a, c, m in edges:
                x += m * a; y -= m * c
                verts.append((x, y))
            L = count(verts)
            for t in range(cost, T + 1):
                if best[t] < L:
                    best[t] = L
        for j in range(i, len(D)):
            a, c, hv = D[j]
            m = 1
            while cost + m * hv <= T:
                edges.append((a, c, m))
                rec(j + 1, edges, cost + m * hv)
                edges.pop()
                m += 1

    rec(0, [], 0)
    return best


def dp(V, T):
    D = directions(V, T)
    NEG = -1
    # dp[W, cost] = max of 2A + B_path where B_path = sum m (lattice length along path) + X + Y
    dpa = np.full((T + 1, T + 1), NEG, dtype=np.int64)
    dpa[0, 0] = 0
    Wv = np.arange(T + 1, dtype=np.int64)
    for a, c, hv in D:
        new = dpa.copy()
        m = 1
        while m * hv <= T:
            dW, dcost = m * a, m * hv
            if dW > T:
                break
            src = dpa[:T + 1 - dW, :T + 1 - dcost]
            gain = (2 * m * c * Wv[:T + 1 - dW] + m * m * a * c + m * (1 + a + c))[:, None]
            cand = np.where(src >= 0, src + gain, NEG)
            tgt = new[dW:, dcost:]
            np.maximum(tgt, cand, out=tgt)
            m += 1
        dpa = new
    best = np.maximum.accumulate(dpa.max(axis=0))
    return best // 2 + 1


def caps_from_best(best, K):
    """c_k = min t with best[t] >= k+1, for k < K (requires best[-1] >= K)."""
    best = np.asarray(best)
    assert best[-1] >= K, (best[-1], K)
    return np.searchsorted(best, np.arange(1, K + 1), side='left')
