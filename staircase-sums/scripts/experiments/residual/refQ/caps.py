"""Referee's own capacity function cap_X(t) = max{ #lattice points under Lambda : l_Omega(Lambda) <= t },
over convex (concave-down, non-increasing) lattice paths from (0,Y) to (X,0)  [CGHMP Thm 2.15; monotone
paths suffice for monotone Omega].  Independent of lp.py / ech.py: the state is the current HEIGHT y,
points are counted column by column (no Pick), each primitive step is a separate transition
(unbounded knapsack in slope order).

Any path found gives a lower bound for cap (upper bound for c_k); exhaustiveness makes it exact.
"""
import numpy as np
from math import gcd
from fractions import Fraction as F


def h_support(V):
    pts = list(V) + [(0, 0)]
    return lambda a, b: max(b * x + a * y for x, y in pts)   # edge (a, -b): outward normal (b, a)


def cap_dp(V, T):
    h = h_support(V)
    xmax = max(x for x, y in V)
    ymax = max(y for x, y in V)
    Ymax = T // xmax
    dirs = []
    for a in range(0, T // ymax + 1):
        for b in range(0, Ymax + 1):
            if (a, b) == (0, 0) or gcd(a, b) != 1:
                continue
            hv = h(a, b)
            if hv <= T:
                dirs.append((a, b, hv))
    dirs.sort(key=lambda d: F(d[1], d[0]) if d[0] else F(10 ** 9))
    NEG = -(10 ** 9)
    dp = np.full((Ymax + 1, T + 1), NEG, dtype=np.int64)
    for Y in range(Ymax + 1):
        dp[Y, 0] = Y + 1                                     # column x = 0
    for a, b, hv in dirs:
        ceilsum = sum(-((-b * i) // a) for i in range(1, a + 1)) if a else 0
        if b == 0:                                           # horizontal: y unchanged
            orig = dp.copy()
            for y in range(Ymax + 1):
                g = 1
                while g * hv <= T:
                    cand = orig[y, :T + 1 - g * hv] + g * a * (y + 1)
                    np.maximum(dp[y, g * hv:], cand, out=dp[y, g * hv:])
                    g += 1
            continue
        for y in range(Ymax, b - 1, -1):                     # descending: allows repeated steps
            inc = a * (y + 1) - ceilsum
            cand = dp[y, :T + 1 - hv] + inc
            np.maximum(dp[y - b, hv:], cand, out=dp[y - b, hv:])
    best = np.maximum.accumulate(dp[0])
    return best


def ck_from_cap(cap, K):
    cap = np.asarray(cap)
    return np.searchsorted(cap, np.arange(1, K + 1), side='left')
