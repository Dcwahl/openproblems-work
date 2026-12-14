"""Referee: ECH capacities of a (possibly NON-monotone) lattice convex toric domain directly from the
lattice-path formula (CGHMP Thm 2.15 = [CG1] Cor. A.5), with NO weight expansion and NO (2.7):

   cap_X(t) = max{ #(P cap Z^2) : P convex lattice polygon, 0 in P subset R^2_{>=0}, sum_edges h_Omega(n_e) <= t }

(n_e = outward normal of the edge vector, same lattice length; axis edges cost 0).  All convex polygons are
allowed, including non-monotone ones and degenerate ones (segments, the point).  DP over primitive edge directions
in angular order [0, 270 deg], state = current vertex (px,py) and cost; value = 2A + B (Pick), from the origin.

Compared with: (i) my own (2.7) implementation (seq subtraction, certified window) for the CGHMP weight expansion
(AGL position) and for the standard-position expansion; (ii) H_2 (by direct lattice counting); (iii) footnote 9.
"""
import os, sys, time, math
_H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(_H, '..', '..')))
from certify import watchdog
watchdog(2000)
from math import gcd, atan2, pi, sqrt
from fractions import Fraction as Fr
import numpy as np


def lp_cap(Om, T):
    """Om: vertices of Omega (lattice, convex, contains 0, in the quadrant). Returns cap[0..T]."""
    h = lambda n0, n1: max(n0 * x + n1 * y for x, y in Om)
    width = lambda n0, n1: h(n0, n1) + h(-n0, -n1)
    # box: every point q of a feasible P has |q| * width_Omega(q-perp) = width(-qy, qx) <= T
    big = 4 * T + 4
    X = max(qx for qx in range(big) if width(0, qx) <= T)          # q = (qx, 0)
    Y = max(qy for qy in range(big) if width(-qy, 0) <= T)
    pts = [(qx, qy) for qx in range(big) for qy in range(big) if width(-qy, qx) <= T]
    X = max(p[0] for p in pts); Y = max(p[1] for p in pts)
    dirs = []
    for a in range(-X, X + 1):
        for c in range(-Y, Y + 1):
            if (a, c) == (0, 0) or gcd(abs(a), abs(c)) != 1:
                continue
            ang = atan2(c, a) % (2 * pi)
            if ang > 1.5 * pi + 1e-12:
                continue
            hv = h(c, -a)                  # outward normal of a CCW edge (a,c) is (c,-a)
            if hv > T:
                continue
            dirs.append((ang, a, c, hv))
    dirs.sort()
    NEG = np.int64(-1)
    dp = np.full((X + 1, Y + 1, T + 1), NEG, dtype=np.int64)
    dp[0, 0, 0] = 0
    PX, PY = np.meshgrid(np.arange(X + 1), np.arange(Y + 1), indexing='ij')
    for ang, a, c, hv in dirs:
        CR = PX * c - PY * a               # cross(p, nu)
        new = dp.copy()
        m = 1
        while True:
            da, dc, dcost = m * a, m * c, m * hv
            if abs(da) > X or abs(dc) > Y or dcost > T:
                break
            # source p with p + m nu in box
            sx0, sx1 = max(0, -da), min(X, X - da)
            sy0, sy1 = max(0, -dc), min(Y, Y - dc)
            if sx0 <= sx1 and sy0 <= sy1:
                src = dp[sx0:sx1 + 1, sy0:sy1 + 1, :T + 1 - dcost]
                gain = (m * CR[sx0:sx1 + 1, sy0:sy1 + 1] + m)[:, :, None]
                cand = np.where(src >= 0, src + gain, NEG)
                tgt = new[sx0 + da:sx1 + da + 1, sy0 + dc:sy1 + dc + 1, dcost:]
                np.maximum(tgt, cand, out=tgt)
            m += 1
        dp = new
    V = dp[0, 0, :]
    best = np.maximum.accumulate(V)
    assert (best[best >= 0] % 2 == 0).all()
    return best // 2 + 1, (X, Y, len(dirs))


# ---------------- my own (2.7) ----------------
def ball(b, K):
    out = np.empty(K, dtype=np.int64); k = d = 0
    while k < K:
        out[k:k + d + 1] = b * d; k += d + 1; d += 1
    return out


def cap27(b, bs, Tmax):
    """cap_X(t), t <= Tmax, from (2.7) with a certified window (own implementation)."""
    w = sqrt(sum(x * x for x in bs))
    # c_k <= ... we need all k with c_k <= Tmax: K s.t. c_{K-1} > Tmax; window M with sqrt(2M)(b-w)-1.5b > c_{K-1}
    K = 64
    while True:
        Mw = 16
        while True:
            Mw *= 2
            SB = ball(b, K + Mw)
            Tt = np.zeros(Mw, dtype=np.int64) if not bs else None
            for x in bs:
                Bx = ball(x, Mw)
                if Tt is None:
                    Tt = Bx.copy(); continue
                new = np.full(Mw, -1, dtype=np.int64)
                for j in range(Mw):               # max-plus convolution
                    np.maximum(new[j:], Tt[j] + Bx[:Mw - j], out=new[j:])
                Tt = new
            c = np.array([int((SB[k:k + Mw] - Tt).min()) for k in range(K)])
            if math.sqrt(2 * Mw) * (b - w) - 1.5 * b > c[-1]:
                break
        if c[-1] > Tmax:
            break
        K *= 2
    return np.searchsorted(c, np.arange(Tmax + 1), side='right'), c


def H(p, t):
    ehr = sum(1 for n in range(t // (2 * p) + 1) for m in range((t - 2 * p * n) // 2 + 1))
    D = -(-t // (4 * p)) if t % 2 == 0 else 0
    dl = 1 if (t % 2 == 0 and 0 < t % (4 * p) < 2 * p) else 0
    return ehr - D + dl


if __name__ == '__main__':
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    t0 = time.time()
    # sanity: monotone domains vs ech.py's monotone DP
    sys.path.insert(0, os.path.join(_H, '..', 'conj123'))
    from ech import cap_lattice_paths, convex_weights
    for name, V in {'B(1)': [(0, 1), (1, 0)], 'P(1,2)': [(0, 2), (1, 2), (1, 0)], 'E(3,4)': [(0, 3), (4, 0)],
                    'pent': [(0, 2), (1, 2), (2, 1), (2, 0)], '(5;1)': [(0, 4), (1, 4), (5, 0)]}.items():
        Om = [(0, 0)] + V[::-1]
        Tm = 40
        capG, info = lp_cap(Om, Tm)
        capM = cap_lattice_paths(V, Tm)
        b, bs = convex_weights(V)
        c27, _ = cap27(b, bs, Tm)
        print('mono %-6s general-LP == monotone-LP: %s, == own (2.7) (%d;%s): %s' %
              (name, np.array_equal(capG, capM), b, bs, np.array_equal(capG, c27)))
    # footnote 9: reflexive (3;1^5) quad, non-monotone: cap = T^2/8 + T/2 + Gamma_{T mod 4}
    Om = [(0, 0), (1, 0), (2, 2), (0, 1)]
    Tm = 60
    capG, info = lp_cap(Om, Tm)
    Gam = [Fr(1), Fr(3, 8), Fr(1, 2), Fr(3, 8)]
    fn9 = [Fr(t * t, 8) + Fr(t, 2) + Gam[t % 4] for t in range(Tm + 1)]
    c27, _ = cap27(3, [1, 1, 1, 1, 1], Tm)
    print('refl (3;1^5) quad (non-monotone): general-LP == footnote 9 formula for t<=%d: %s; == own (2.7): %s  (box %s)'
          % (Tm, all(capG[t] == fn9[t] for t in range(Tm + 1)), np.array_equal(capG, c27), info))
    # (6,8)
    Om = [(0, 0), (2, 0), (4, 2), (0, 1)]
    capG, info = lp_cap(Om, T)
    cAGL, cAGLc = cap27(4, [2, 1, 1, 1, 1], T)
    cSTD, cSTDc = cap27(6, [4, 2, 2, 1, 1, 1, 1], T)
    Hs = np.array([H(2, t) for t in range(T + 1)])
    print('(6,8) Omega = conv{(0,0),(2,0),(4,2),(0,1)}, t <= %d (box X,Y,#dirs = %s):' % (T, info))
    print('   general LP == (2.7) with CGHMP weights (4;2,1,1,1,1): %s' % np.array_equal(capG, cAGL))
    print('   general LP == (2.7) with standard-position weights (6;4,2,2,1,1,1,1): %s' % np.array_equal(capG, cSTD))
    print('   general LP == H_2: %s' % np.array_equal(capG, Hs))
    print('   c_1, c_7 from LP: %d, %d' % (next(t for t in range(T + 1) if capG[t] >= 2), next(t for t in range(T + 1) if capG[t] >= 8)))
    # does a monotone-path restriction suffice here? (Hutchings' remark is for monotone Omega)
    print('   first values cap(0..20):', list(capG[:21]))
    print('done [%.1fs]' % (time.time() - t0))
