"""CGHMP negative weight expansion for a general convex lattice polygon (b-triangle in AGL(2,Z) position,
corners chopped at all three corners), plus the elementary lower bound on cap_X from (2.7)."""
from math import gcd
from itertools import product
from ech import concave_weights


def h(P, n):
    return max(n[0] * x + n[1] * y for x, y in P)


def general_weights(P):
    best = None
    R = range(-3, 4)
    for a, b_, c, d in product(R, R, R, R):
        if a * d - b_ * c not in (1, -1):
            continue
        n1, n2 = (a, b_), (c, d)
        n3 = (-a - c, -b_ - d)
        bb = h(P, n1) + h(P, n2) + h(P, n3)
        if best is None or bb < best[0]:
            best = (bb, n1, n2)
    b, n1, n2 = best
    c1, c2 = h(P, n1), h(P, n2)
    Q = [(c1 - (n1[0] * x + n1[1] * y), c2 - (n2[0] * x + n2[1] * y)) for x, y in P]
    ws = []
    maps = [lambda u, v: (u, v),                 # corner (0,0)
            lambda u, v: (v, b - u - v),         # corner (b,0): (y, b-x-y)
            lambda u, v: (b - u - v, u)]         # corner (0,b): (b-x-y, x)
    for M in maps:
        R2 = [M(u, v) for u, v in Q]
        # CCW order
        A2 = sum(R2[i][0] * R2[(i + 1) % len(R2)][1] - R2[(i + 1) % len(R2)][0] * R2[i][1] for i in range(len(R2)))
        if A2 < 0:
            R2 = R2[::-1]
        n = len(R2)
        onv = [i for i in range(n) if R2[i][0] == 0]
        onu = [i for i in range(n) if R2[i][1] == 0]
        ia = min(onv, key=lambda i: R2[i][1])
        ic = min(onu, key=lambda i: R2[i][0])
        chain = [R2[ia]]
        i = ia
        while i != ic:
            i = (i + 1) % n
            chain.append(R2[i])
        ws += concave_weights(chain)
    return b, sorted(ws, reverse=True)


def pv(P):
    n = len(P)
    B = sum(gcd(abs(P[(i + 1) % n][0] - P[i][0]), abs(P[(i + 1) % n][1] - P[i][1])) for i in range(n))
    A2 = abs(sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)))
    return B, A2


def cap_lower_bound(b, bs, T, span=3):
    """max over (D, e_i) = (d*b + delta, d*b_i + eps_i), |delta|,|eps_i| <= span, with
    b*D - sum b_i e_i <= T of (D+1)(D+2)/2 - sum e_i(e_i+1)/2  (valid upper bounds on c_k from (2.7))."""
    vol = b * b - sum(w * w for w in bs)
    best = 0
    d0 = max(0, T // vol - 1)
    for d in (d0, d0 + 1):
        for delta in range(-span, span + 1):
            D = d * b + delta
            if D < 0:
                continue
            for eps in product(range(-span, span + 1), repeat=len(bs)):
                es = [d * w + e for w, e in zip(bs, eps)]
                if min(es, default=0) < 0:
                    continue
                cost = b * D - sum(w * e for w, e in zip(bs, es))
                if cost > T:
                    continue
                m = sum(e * (e + 1) // 2 for e in es)
                if m > D * (D + 3) // 2:
                    continue
                cnt = (D + 1) * (D + 2) // 2 - m
                best = max(best, cnt)
    return best


if __name__ == '__main__':
    tests = {
        'hexagon CP2#3': [(0, 0), (1, 0), (2, 1), (2, 2), (1, 2), (0, 1)],
        'reflexive quad per=vol=4': [(0, 0), (1, 0), (2, 2), (0, 1)],
        'E(3,4)': [(0, 0), (4, 0), (0, 3)],
        'per6 vol8 nonmono': [(0, 0), (2, 0), (4, 2), (0, 1)],
        'per8 vol16 r=2 nonmono': [(0, 0), (5, 0), (1, 3), (0, 1)],
        'per12 vol36 r=2 nonmono': [(0, 0), (5, 0), (5, 3), (2, 5), (0, 1)],
    }
    for name, P in tests.items():
        b, bs = general_weights(P)
        B, A2 = pv(P)
        print(f'{name:28s} weights ({b};{bs})  per from weights {3*b - sum(bs)} vs B={B};  vol {b*b - sum(w*w for w in bs)} vs 2A={A2}')
