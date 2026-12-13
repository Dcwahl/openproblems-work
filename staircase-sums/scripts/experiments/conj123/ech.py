"""Referee tools: ECH capacities of lattice convex toric domains.

Two independent methods:
 (A) negative weight expansion (Wormleighton Def 5.3/5.4 = CGHMP Sec 1) + sequence subtraction
     c(X) = c(B(b)) - #_i c(B(b_i))   (CGHMP (2.7) = Cristofaro-Gardiner [9, Thm A.1]);
 (B) direct lattice-path formula (CGHMP Thm 2.15): cap_X(T) = max{ L(Lambda) : l_Omega(Lambda) <= T }
     over ALL convex lattice paths (DP over primitive directions), exact for small T.

A convex domain Omega is given by its upper-boundary vertex list from (0, y0) to (x0, 0)
(concave, non-increasing), lattice points.
"""
from fractions import Fraction as Fr
from math import gcd, isqrt
import numpy as np


# ---------- geometry ----------
def per_vol(V):
    """V: upper boundary vertices (0,y0) ... (x0,0). Return (lattice perimeter incl. axes, 2*area)."""
    per = V[0][1] + V[-1][0]
    for (x1, y1), (x2, y2) in zip(V, V[1:]):
        per += gcd(abs(x2 - x1), abs(y2 - y1))
    a2 = 0  # shoelace with origin; axis edges contribute 0
    for (x1, y1), (x2, y2) in zip(V, V[1:]):
        a2 += x1 * y2 - x2 * y1
    return per, -a2  # traversed clockwise


def interior_points(V):
    per, vol = per_vol(V)
    I2 = vol - per + 2
    assert I2 % 2 == 0
    return I2 // 2


# ---------- weight expansions ----------
def _clean(P):
    """remove repeated and collinear points of a polyline"""
    Q = []
    for p in P:
        if Q and Q[-1] == p:
            continue
        Q.append(p)
    R = []
    for p in Q:
        while len(R) >= 2:
            (x1, y1), (x2, y2) = R[-2], R[-1]
            if (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1) == 0:
                R.pop()
            else:
                break
        R.append(p)
    return R


def concave_weights(C):
    """C: convex curve vertices from (0, yt) to (xe, 0) (region below it, in quadrant) -> weight list."""
    C = _clean(C)
    if len(C) < 2:
        return []
    if C[0][1] == 0 or C[-1][0] == 0:
        return []  # degenerate / empty
    a = min(x + y for x, y in C)
    out = [a]
    # touching set: vertices with x+y=a (could be an edge)
    idx = [i for i, (x, y) in enumerate(C) if x + y == a]
    i0, i1 = idx[0], idx[-1]
    # left piece: curve from (0,yt) to C[i0]; corner (0,a); map (x, y-a) -> (x, x + y - a)
    left = [(x, x + y - a) for (x, y) in C[:i0 + 1]]
    # in new coords: axes: x-axis corresponds to line x+y=a, y-axis to the y-axis above (0,a)
    # orientation: left[0] = (0, yt - a) on y-axis, left[-1] = (xq, 0) on x-axis
    out += concave_weights(left)
    # right piece: curve from C[i1] to (xe,0); corner (a,0); map (x-a, y) -> (x - a + y, y)
    right = [(x - a + y, y) for (x, y) in C[i1:]]
    out += concave_weights(right)
    return [w for w in out if w > 0]


def convex_weights(V):
    """V upper boundary of convex domain (0,y0) .. (x0,0). Returns (b, [b_i])."""
    V = _clean(V)
    b = max(x + y for x, y in V)
    idx = [i for i, (x, y) in enumerate(V) if x + y == b]
    i0, i1 = idx[0], idx[-1]
    ws = []
    # upper-left region: corner (0,b), edges e1=(0,-1)->(1,0), e2=(1,-1)->(0,1).
    # point (x,y) = (0,b) + s*e1 + t*e2 = (t, b - s - t): t = x, s = b - x - y. image (s, t).
    UL = [(b - x - y, x) for (x, y) in V[:i0 + 1]]  # from (b-y0, 0) to (0, x_touch)
    UL = UL[::-1]  # now from (0, x_touch) on y-axis to (b - y0, 0) on x-axis
    ws += concave_weights(UL)
    # lower-right region: corner (b,0): edges (-1,0)->(0,1)?, (-1,1)->(1,0)
    # (x,y) = (b,0) + s*(-1,1) + t*(-1,0) = (b - s - t, s): s = y, t = b - x - y. image (s, t).
    LR = [(y, b - x - y) for (x, y) in V[i1:]]  # from (y_touch, 0) to (0, b - x0)
    LR = LR[::-1]
    ws += concave_weights(LR)
    return b, sorted(ws, reverse=True)


# ---------- ECH capacities via sequence subtraction ----------
def ball_seq(b, K):
    """c_k(B(b)) for k = 0..K-1: b*d where d(d+1)/2 <= k <= d(d+3)/2"""
    out = np.empty(K, dtype=np.int64)
    k = 0
    d = 0
    while k < K:
        n = d + 1  # number of k with this d
        out[k:k + n] = b * d
        k += n
        d += 1
    return out


def seq_sum(S, T):
    K = min(len(S), len(T))
    out = np.full(K, -10 ** 18, dtype=np.int64)
    for m in range(K):
        np.maximum(out[m:], S[m] + T[:K - m], out=out[m:])
    return out


def ech_convex(b, bs, K, slack=6):
    """c_k(X) for k < K via (2.7). Uses S up to K*slack; checks min stabilisation."""
    M = K * slack
    S = ball_seq(b, K + M)
    if bs:
        Tt = ball_seq(bs[0], M)
        for w in bs[1:]:
            Tt = seq_sum(Tt, ball_seq(w, M))
    else:
        return S[:K].copy()
    out = np.empty(K, dtype=np.int64)
    argm = 0
    for k in range(K):
        vals = S[k:k + M] - Tt[:M]
        j = int(np.argmin(vals))
        out[k] = vals[j]
        argm = max(argm, j)
    assert argm < M * 0.8, ("subtraction window too small", argm, M)
    return out


def cap_from_seq(c, Tmax):
    """cap(T) = #{k : c_k <= T} for T = 0..Tmax (requires c_{K-1} > Tmax)."""
    assert c[-1] > Tmax, (c[-1], Tmax)
    return np.searchsorted(c, np.arange(Tmax + 1), side='right')


# ---------- direct lattice path DP (CGHMP Thm 2.15) ----------
def cap_lattice_paths(V, Tmax):
    """cap(T) = max{ L(Lambda) : l_Omega(Lambda) <= T } for T <= Tmax, over all convex lattice paths.
    Path edges: primitive (a, -c), a,c >= 0, with multiplicities; order forced by slope.
    l_Omega((a,-c)) = max over vertices w of (a*w_y + c*w_x) (support function)."""
    verts = list(V) + [(0, 0)]

    def h(a, c):
        return max(a * wy + c * wx for wx, wy in verts)

    dirs = []
    for a in range(0, Tmax + 1):
        for c in range(0, Tmax + 1):
            if (a, c) == (0, 0) or gcd(a, c) != 1:
                continue
            hv = h(a, c)
            if hv <= Tmax:
                dirs.append((a, c, hv))
    # process from steepest (largest c/a) to flattest; steeper edges are later in the path (lower).
    dirs.sort(key=lambda t: -Fr(t[1], t[0]) if t[0] else -Fr(10 ** 9))
    NEG = -1
    # state: dp[C][cost] = max V where V = 2A + x + y + sum m ; C = accumulated height
    dp = np.full((Tmax + 1, Tmax + 1), NEG, dtype=np.int64)
    dp[0, 0] = 0
    for (a, c, hv) in dirs:
        new = dp.copy()
        for m in range(1, Tmax // hv + 1):
            dc = m * c
            dcost = m * hv
            if dc > Tmax:
                break
            for C in range(0, Tmax + 1 - dc):
                row = dp[C, :Tmax + 1 - dcost]
                ok = row >= 0
                if not ok.any():
                    continue
                gain = 2 * m * a * C + m * m * a * c + m * a + m * c + m
                cand = np.where(ok, row + gain, NEG)
                tgt = new[C + dc, dcost:]
                np.maximum(tgt, cand, out=tgt)
        dp = new
    best = dp.max(axis=0)  # over C, for each exact cost
    best = np.maximum.accumulate(best)
    return best // 2 + 1  # L = V/2 + 1


if __name__ == '__main__':
    # sanity: ball, polydisk, E(1,2)
    tests = {
        'B(1)': [(0, 1), (1, 0)],
        'P(1,1)': [(0, 1), (1, 1), (1, 0)],
        'E(2,1) tri (0,1),(2,0)': [(0, 1), (2, 0)],
        'E(3,4)': [(0, 3), (4, 0)],
        'quad (0,2),(1,2),(3,0)': [(0, 2), (1, 2), (3, 0)],
    }
    for name, V in tests.items():
        per, vol = per_vol(V)
        b, bs = convex_weights(V)
        print(name, 'per', per, 'vol', vol, 'weights', (b, bs), 'check per', 3 * b - sum(bs), 'vol', b * b - sum(w * w for w in bs))
