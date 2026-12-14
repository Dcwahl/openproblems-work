"""Referee's own helpers (independent of familyW/ and onset68/ code).
H_p by direct lattice counting; cap_X(t) by Proposition G1 via an exact knapsack with a rigorous D cutoff;
ECH capacities by (2.7) sequence subtraction (own implementation, used only as a cross-check)."""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')))
from certify import watchdog
import numpy as np

INF = 10 ** 15


def Hp(p, t):
    """H_p(t) = ehr_p(t) - D(t) + delta(t), every term by direct counting/definition."""
    ehr = 0
    n = 0
    while 2 * p * n <= t:
        ehr += (t - 2 * p * n) // 2 + 1
        n += 1
    D = -(-t // (4 * p)) if t % 2 == 0 else 0
    dl = 1 if (t % 2 == 0 and 0 < t % (4 * p) < 2 * p) else 0
    return ehr - D + dl


def tri(D):
    return (D + 1) * (D + 2) // 2


def mincost_table(bs, Rmax):
    """g[R] = min{ sum tau(e_i) : e >= 0, sum b_i e_i >= R } for 0 <= R <= Rmax (g[R]=0 for R<=0)."""
    g = np.zeros(Rmax + 1, dtype=np.int64)
    g[1:] = INF
    for b in bs:
        new = g.copy()
        e = 1
        while True:
            c = e * (e + 1) // 2
            shift = b * e
            # new[R] = min(new[R], c + g[max(R-shift,0)])
            src = np.concatenate([np.full(min(shift, Rmax + 1), g[0]), g[:max(Rmax + 1 - shift, 0)]])
            np.minimum(new, c + src, out=new)
            if shift > Rmax:
                break
            e += 1
        g = new
    return g


def capG1(b, bs, T):
    """cap_X(t) for 0<=t<=T by Prop. G1: max{Tri(D) - sum tau(e_i): D,e>=0, bD - sum b_i e_i <= t}.
    D cutoff: for bD >= t, value <= Tri(D) - (bD-t)^2/(2 sum b_i^2)  (tau(e)>=e^2/2, Cauchy-Schwarz)."""
    s2 = sum(x * x for x in bs)
    assert b * b > s2
    # find Dmax valid for all t <= T: need Tri(D) - (bD-T)^2/(2 s2) < 1 (cap >= 1 always via the origin)
    D = 0
    while True:
        if b * D >= T and tri(D) - (b * D - T) ** 2 / (2 * s2) < 0.5:
            # check monotone decrease from here on: derivative of D^2/2 - b^2 D^2/(2 s2) negative for large D
            f = lambda DD: tri(DD) - (b * DD - T) ** 2 / (2 * s2)
            if f(D + 1) <= f(D) and all(f(DD) < 0.5 for DD in range(D, D + 50)):   # concave & decreasing from D on
                break
        D += 1
    Dmax = D
    Rmax = b * Dmax
    g = mincost_table(bs, Rmax)
    cap = []
    for t in range(T + 1):
        best = None
        for DD in range(0, Dmax + 1):
            R = b * DD - t
            c = g[R] if R > 0 else 0
            if c >= INF:
                continue
            v = tri(DD) - int(c)
            if best is None or v > best:
                best = v
        cap.append(best)
    return cap


def ball_seq(b, K):
    out = []
    d = 0
    while len(out) < K:
        out += [b * d] * (d + 1)
        d += 1
    return out[:K]
