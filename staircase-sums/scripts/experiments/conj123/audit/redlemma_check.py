"""Item 2 checks (exact integers).
(1) Reduction lemma: enumerate ALL smooth half-fans (0,-1)=v_0,v_1,...,v_k,v_{k+1}=(0,1) with v_1..v_k in the open
    right half-plane, k <= KMAX, |coords| <= CMAX; run the blow-down rule of the written proof
    (j = LAST index attaining max first coordinate; check b_j = 1; delete v_j) until k = 1.
(2) Theorem H end-to-end: random width-2 lattice polygons Omega with B = 2p+2, 2Area = 4p, and random lattice
    polygons Lambda (incl. segments/points): check #(Lambda cap Z^2) <= H_p(l_Omega(Lambda))."""
import random, sys
from math import gcd

def det(u, v): return u[0] * v[1] - u[1] * v[0]

def halffans(KMAX, CMAX):
    out = []
    def dfs(seq):
        if len(seq) - 1 > KMAX + 1: return
        u, v = seq[-2], seq[-1]
        # next w with det(v,w)=1: w = b v - u
        for b in range(-2 * CMAX, 2 * CMAX + 1):
            w = (b * v[0] - u[0], b * v[1] - u[1])
            if w == (0, 1):
                out.append(seq[1:]); continue
            if w[0] <= 0 or abs(w[0]) > CMAX or abs(w[1]) > CMAX: continue
            # angle must increase: w strictly ccw of v and still right half-plane (x>0) => fine
            dfs(seq + [w])
    for c in range(-CMAX, CMAX + 1):
        dfs([(0, -1), (1, c)])
    return out

def blowdown_run(rays):
    seq = [(0, -1)] + list(rays) + [(0, 1)]
    steps = 0
    while len(seq) > 3:
        k = len(seq) - 2
        xs = [seq[i][0] for i in range(1, k + 1)]
        M = max(xs)
        j = max(i for i in range(1, k + 1) if seq[i][0] == M)
        u, v, w = seq[j - 1], seq[j], seq[j + 1]
        # b_j defined by u + w = b v
        assert det(v, (u[0] + w[0], u[1] + w[1])) == 0
        bj = (u[0] + w[0]) // v[0] if v[0] else None
        assert (u[0] + w[0], u[1] + w[1]) == (bj * v[0], bj * v[1])
        assert bj == 1, (seq, j, bj)
        seq = seq[:j] + seq[j + 1:]
        assert all(det(seq[i], seq[i + 1]) == 1 for i in range(len(seq) - 1))
        assert (0, 1) in seq and (0, -1) in seq
        steps += 1
    assert seq[1][0] == 1
    return steps

# ---------- (2) Theorem H ----------
def hull(pts):
    pts = sorted(set(pts))
    if len(pts) <= 2: return pts
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

def edges(P):
    """edges (as vectors) of a convex lattice polygon given ccw; degenerate: segment -> two opposite edges"""
    if len(P) == 1: return []
    if len(P) == 2: return [(P[1][0]-P[0][0], P[1][1]-P[0][1]), (P[0][0]-P[1][0], P[0][1]-P[1][1])]
    return [(P[(i+1) % len(P)][0]-P[i][0], P[(i+1) % len(P)][1]-P[i][1]) for i in range(len(P))]

def ell(Om, Lam):
    tot = 0
    for e in edges(Lam):
        g = gcd(abs(e[0]), abs(e[1])); d = (e[0] // g, e[1] // g)
        nu = (d[1], -d[0])                         # outer normal for ccw orientation
        tot += g * max(nu[0] * x + nu[1] * y for (x, y) in Om)
    return tot

def counts(P):
    if len(P) == 1: return 1, 1, 0
    B = sum(gcd(abs(e[0]), abs(e[1])) for e in edges(P)) if len(P) > 2 else gcd(abs(P[1][0]-P[0][0]), abs(P[1][1]-P[0][1]))
    if len(P) == 2: return B + 1, B + 1, 0
    A2 = abs(sum(P[i][0]*P[(i+1) % len(P)][1] - P[(i+1) % len(P)][0]*P[i][1] for i in range(len(P))))
    I = (A2 - B + 2) // 2
    return I + B, B, A2

def Hp(p, t):
    ehr = sum(t // 2 - p * n + 1 for n in range(0, t // (2 * p) + 1))
    D = (-(-t // (4 * p))) if t % 2 == 0 else 0
    dl = 1 if (t % 2 == 0 and 0 < t % (4 * p) < 2 * p) else 0
    return ehr - D + dl

def width2_polys(R, rng, n):
    out = []
    while len(out) < n:
        a1, a2 = sorted(rng.randint(-R, R) for _ in range(2))
        c1, c2 = sorted(rng.randint(-R, R) for _ in range(2))
        m1, m2 = sorted(rng.randint(-R, R) for _ in range(2))
        P = hull([(a1, 1), (a2, 1), (c1, -1), (c2, -1), (m1, 0), (m2, 0)])
        if len(P) < 3: continue
        tot, B, A2 = counts(P); I = tot - B; p = I
        if p >= 2 and B == 2 * p + 2 and A2 == 4 * p:
            out.append((P, p))
    return out

if __name__ == '__main__':
    KMAX, CMAX = 7, 9
    hf = halffans(KMAX, CMAX)
    st = [blowdown_run(r) for r in hf]
    print('reduction lemma: half-fans enumerated:', len(hf), ' max k:', max(len(r) for r in hf),
          ' all reduced to one ray by the b_j=1 rule; total blow-downs', sum(st))
    rng = random.Random(12345)
    polys = width2_polys(6, rng, 60)
    viol = 0; tests = 0; tight = 0
    for (Om, p) in polys:
        for _ in range(300):
            k = rng.randint(1, 7)
            pts = [(rng.randint(-5, 5), rng.randint(-5, 5)) for _ in range(k)]
            Lam = hull(pts)
            L = ell(Om, Lam)
            # lattice points of Lam
            if len(Lam) >= 3:
                xs = [x for x, _ in Lam]; ys = [y for _, y in Lam]
                def inside(x, y):
                    for i in range(len(Lam)):
                        a, b = Lam[i], Lam[(i+1) % len(Lam)]
                        if (b[0]-a[0])*(y-a[1]) - (b[1]-a[1])*(x-a[0]) < 0: return False
                    return True
                npts = sum(1 for x in range(min(xs), max(xs)+1) for y in range(min(ys), max(ys)+1) if inside(x, y))
            else:
                npts = counts(Lam)[0]
            tests += 1
            if npts > Hp(p, L): viol += 1
            if npts == Hp(p, L): tight += 1
    print('Theorem H: width-2 polygons', len(polys), ' (p range %d..%d)' % (min(p for _, p in polys), max(p for _, p in polys)),
          ' tests', tests, ' violations', viol, ' tight', tight)
