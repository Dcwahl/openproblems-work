"""Residual family of PROOF_rational.md: primitive lattice convex domains with per = 2(p+q), vol = 4pq,
a0 = p/q (p > q coprime). For each realisable weight class, test (6.3) exactly:
   c_k(E(u,v)) <= c_k(X)  for all k, with u = 2q, v = 2p
(equivalently cap_{E(2q,2p)}(T) >= cap_X(T) for all T). By Prop 2.8 + Thm 1.13 this is equivalent to
the staircase obstruction vanishing at a0 (c_X(a0) = sqrt(a0/vol)).
Also enumerates all realisable (per, vol) with rational a0 and checks Corollary R / the m-analysis."""
import sys
from fractions import Fraction as Fr
from math import gcd, isqrt
import numpy as np
from ech import per_vol, convex_weights, ech_convex


def primitive_dirs(maxs):
    D = []
    for a in range(0, maxs + 1):
        for c in range(0, maxs + 1):
            if (a, c) != (0, 0) and gcd(a, c) == 1 and a + c + 1 <= maxs:
                D.append((a, c))
    # flattest first: slope -c/a increasing in steepness
    D.sort(key=lambda t: Fr(t[1], t[0]) if t[0] else Fr(10 ** 9))
    return D


def domains(per):
    """all lattice convex domains (upper boundary) with lattice perimeter exactly per (incl. axes)."""
    D = primitive_dirs(per)
    out = []

    def rec(i, used, edges):
        if used == per:
            if edges:
                out.append(list(edges))
            return
        for j in range(i, len(D)):
            a, c = D[j]
            w = a + c + 1
            m = 1
            while used + m * w <= per:
                edges.append((a, c, m))
                rec(j + 1, used + m * w, edges)
                edges.pop()
                m += 1

    rec(0, 0, [])
    res = []
    for E in out:
        x0 = sum(a * m for a, c, m in E)
        y0 = sum(c * m for a, c, m in E)
        if x0 == 0 or y0 == 0:
            continue
        V = [(0, y0)]
        x, y = 0, y0
        for a, c, m in E:
            x += a * m
            y -= c * m
            V.append((x, y))
        res.append(V)
    return res


def is_primitive(V):
    per, vol = per_vol(V)
    g = V[0][1]
    g = gcd(g, V[-1][0])
    for (x1, y1), (x2, y2) in zip(V, V[1:]):
        g = gcd(g, gcd(abs(x2 - x1), abs(y2 - y1)))
    return g == 1


def N_ell(u, v, K):
    """first K ECH capacities of E(u,v), u,v positive integers"""
    vals = []
    M = int((2 * K * u * v) ** 0.5) + 2 * (u + v) + 10
    for m in range(0, M // u + 2):
        for n in range(0, M // v + 2):
            if m * u + n * v <= M:
                vals.append(m * u + n * v)
    vals.sort()
    assert len(vals) >= K
    return np.array(vals[:K], dtype=np.int64)


if __name__ == '__main__':
    maxper = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    print('== realisable (per, vol) with rational a0 among primitive lattice convex domains, per <=', maxper)
    seen = {}
    for per in range(3, maxper + 1):
        for V in domains(per):
            if not is_primitive(V):
                continue
            p_, vol = per_vol(V)
            assert p_ == per
            # r + 2 = per^2/vol ; a0 rational iff (r+2)(r-2) = r^2 - 4 square
            r = Fr(per * per, vol) - 2
            if r < 2:
                continue
            D = r * r - 4
            num, den = D.numerator, D.denominator
            if isqrt(num) ** 2 != num or isqrt(den) ** 2 != den:
                continue
            s = Fr(isqrt(num), isqrt(den))
            a0 = (r + s) / 2
            p, q = a0.numerator, a0.denominator
            L = Fr(p + q, per)
            key = (per, vol)
            w = convex_weights(V)
            seen.setdefault(key, {'a0': a0, 'L': L, 'weights': {}, })
            seen[key]['weights'].setdefault((w[0], tuple(w[1])), V)
    for (per, vol), info in sorted(seen.items()):
        a0, L = info['a0'], info['L']
        p, q = a0.numerator, a0.denominator
        resid = (per == 2 * (p + q) and vol == 4 * p * q)
        print(f'per={per:3d} vol={vol:4d} a0={str(a0):5s} L={str(L):6s} den(L)={L.denominator}  residual={resid}  #weight classes={len(info["weights"])}')
    print()
    print('== test (6.3) on every residual-family weight class (u, v) = (2q, 2p)')
    for (per, vol), info in sorted(seen.items()):
        a0 = info['a0']
        p, q = a0.numerator, a0.denominator
        if not (per == 2 * (p + q) and vol == 4 * p * q):
            continue
        cE = N_ell(2 * q, 2 * p, K)
        for (b, bs), V in sorted(info['weights'].items()):
            cX = ech_convex(b, list(bs), K, slack=10)
            bad = np.nonzero(cE > cX)[0]
            if len(bad):
                k = int(bad[0])
                msg = f'(6.3) FAILS at k={k}: c_k(E)={cE[k]} > c_k(X)={cX[k]}  => no staircase'
            else:
                msg = f'(6.3) HOLDS for all k < {K} (staircase obstruction vanishes; Sec 6 route inconclusive)'
            print(f'  per={per} vol={vol} a0={a0}  weights=({b};{list(bs)})  e.g. Omega upper boundary {V}:  {msg}')
