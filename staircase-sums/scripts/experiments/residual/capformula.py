"""Library for the 'max-plus dual' of CGHMP (2.7).

Identity (Proposition 1 of the report): for a convex toric domain with integral weights (b; b_1..b_n),
    cap_X(t) = max{ Q(D,e) : (D,e) in Z_{>=0}^{1+n}, b D - sum b_i e_i <= t },   t >= 0 integer,
    Q(D,e) = (D+1)(D+2)/2 - sum_i e_i(e_i+1)/2.
Equivalently cap_X(t) = max_{A >= 0} [ Tri(floor((t+A)/b)) - Pmin[A] ],
    Pmin[A] = min{ sum e_i(e_i+1)/2 : e >= 0, sum b_i e_i = A }   (a knapsack table).

All arithmetic exact (ints / Fractions).
"""
from fractions import Fraction as Fr
from math import isqrt, floor, ceil, gcd
from itertools import product
import numpy as np


def tri(D):
    """(D+1)(D+2)/2 = cap_{B(1)}(D) for D >= -1 (0 at D = -1)."""
    return (D + 1) * (D + 2) // 2


def invariants(b, bs):
    per = 3 * b - sum(bs)
    vol = b * b - sum(w * w for w in bs)
    return per, vol


def S(t, b, bs):
    per, vol = invariants(b, bs)
    return Fr(t * t + per * t, 2 * vol)


def Q(D, e):
    return tri(D) - sum(x * (x + 1) // 2 for x in e)


# ---------------- exact cap via the identity ----------------
def pmin_table(bs, Amax):
    """Pmin[A] = min sum e_i(e_i+1)/2 over e >= 0 with sum b_i e_i = A (inf if impossible).
    Equal weights are grouped: for multiplicity mu and group total s the minimum is the balanced split."""
    from collections import Counter
    INF = 10 ** 18
    P = np.full(Amax + 1, INF, dtype=np.int64)
    P[0] = 0
    for w, mu in sorted(Counter(bs).items()):
        new = P.copy()
        s = 1
        while w * s <= Amax:
            q, r = divmod(s, mu)
            cost = r * (q + 1) * (q + 2) // 2 + (mu - r) * q * (q + 1) // 2
            sh = w * s
            np.minimum(new[sh:], P[:Amax + 1 - sh] + cost, out=new[sh:])
            s += 1
        P = new
    return P


def cap_identity(b, bs, Tmax, Amax=None):
    """cap(t) for t = 0..Tmax from the identity; returns (cap array, argmax-A array, Amax).
    Checks that the maximising A stays well inside [0, Amax]."""
    per, vol = invariants(b, bs)
    if Amax is None:
        # e* ~ (t/vol) b_i  =>  A* ~ t * sum b_i^2 / vol ; generous margin
        Amax = int(2 * (Tmax + 4 * b) * (sum(w * w for w in bs) / vol + 1)) + 50 * b
    P = pmin_table(bs, Amax)
    ok = P < 10 ** 17
    As = np.nonzero(ok)[0]
    Ps = P[As]
    cap = np.zeros(Tmax + 1, dtype=np.int64)
    arg = np.zeros(Tmax + 1, dtype=np.int64)
    for t in range(Tmax + 1):
        Dv = (t + As) // b
        vals = (Dv + 1) * (Dv + 2) // 2 - Ps
        j = int(np.argmax(vals))
        cap[t] = vals[j]
        arg[t] = As[j]
    assert arg.max() < 0.6 * Amax, ('A window too small', arg.max(), Amax)
    # RIGOROUS window certificate (Lemma 2): an orthant point at level L in (t-b, t] with A = sum b_i e_i
    # >= A*(L) := (L + per/2) w2/vol - sum(b_i)/2 has |e - e*(L)| >= (A - A*(L))/sqrt(w2), hence
    # Q <= S(L) + C - vol (A - A*(L))^2 / (2 b^2 w2) <= S(t) + C - vol (A - A*(t))^2/(2 b^2 w2)  (A >= A*(t)).
    # (S(L) <= S(t) for 0 < L <= t; levels L <= 0 give Q <= cap_X(0) = 1 <= truncated max, as c_1(X) > 0.)
    # So A > Amax cannot beat the truncated maximum if (Amax - A*(t))^2 >= 2 b^2 w2 (S(t) + C - cap(t)) / vol.
    w2 = sum(w * w for w in bs)
    C = C_const(b, bs)
    for t in range(Tmax + 1):
        Ast = Fr(2 * t + per, 2) * w2 / vol - Fr(sum(bs), 2)
        need = Fr(2 * b * b * w2, vol) * (S(t, b, bs) + C - int(cap[t]))
        assert Amax >= Ast and (Amax - Ast) ** 2 >= need, ('window not certified', t)
    return cap, arg, Amax


# ---------------- unconstrained level maxima (one period) ----------------
def C_const(b, bs):
    """sup of Q - S over the real level set: per^2/(8 vol) + (n-1)/8."""
    per, vol = invariants(b, bs)
    return Fr(per * per, 8 * vol) + Fr(len(bs) - 1, 8)


def vstar(L, b, bs):
    """real maximiser (D*, e*) of Q on the level bD - sum b_i e_i = L."""
    per, vol = invariants(b, bs)
    M = Fr(2 * L + per, 2)
    return M * b / vol - Fr(3, 2), [M * w / vol - Fr(1, 2) for w in bs]


def apriori_gap(b, bs):
    """a priori bound for C - phi_unc(L), all L:  (1/8) sum_i (b^2 - b_i^2)  (Babai nearest plane)."""
    return Fr(sum(b * b - w * w for w in bs), 8)


def F_unc(L, b, bs, gap):
    """max Q over ALL integer (D,e) with bD - sum b_i e_i = L, by exhaustive search in the ball
    |e - e*|^2 <= 2 b^2 gap / vol, which contains every point with Q >= S(L) + C - gap (Lemma 2 (c)).
    Requires gap >= C - phi_unc(L) (e.g. the a priori gap). Exact integer arithmetic (numpy int64).
    Returns (F, list of maximisers)."""
    per, vol = invariants(b, bs)
    n = len(bs)
    N = 2 * vol
    E = [(2 * L + per) * w - vol for w in bs]          # e*_i = E_i / N
    R2 = Fr(2 * b * b, vol) * gap
    B = int(floor(R2 * N * N))                          # sum (N e_i - E_i)^2 <= B
    R = isqrt(int(ceil(R2))) + 1
    axes = [np.arange(int(floor(Fr(Ei, N) - R)), int(ceil(Fr(Ei, N) + R)) + 1, dtype=np.int64) for Ei in E]
    grids = np.meshgrid(*axes, indexing='ij')
    es = [g.ravel() for g in grids]
    dist = sum((N * x - Ei) ** 2 for x, Ei in zip(es, E))
    num = L + sum(w * x for w, x in zip(bs, es))
    keep = (dist <= B) & (num % b == 0)
    es = [x[keep] for x in es]
    D = num[keep] // b
    val = (D + 1) * (D + 2) // 2 - sum(x * (x + 1) // 2 for x in es)
    best = int(val.max())
    idx = np.nonzero(val == best)[0]
    arg = [(int(D[i]), tuple(int(x[i]) for x in es)) for i in idx]
    # the search ball must lie strictly inside the box (it does by construction of R)
    return best, arg


def phi_period(b, bs, gap=None):
    """phi(r) = F_unc(r) - S(r), r = 0..vol-1 (vol-periodic). Returns list of (phi, maximisers)."""
    per, vol = invariants(b, bs)
    if gap is None:
        gap = apriori_gap(b, bs)
    out = []
    for r in range(vol):
        F, arg = F_unc(r, b, bs, gap)
        assert F is not None
        out.append((F - S(r, b, bs), arg))
    return out


def onset(b, bs, m):
    """L0 (Prop. 3): for every integer L >= L0, every integer (D,e) on level L with Q >= S(L)+m has
    D >= 0 and all e_i >= 0.  Conditions: M b_min/vol >= 1/2 + R and M b/vol >= 3/2 + R*sqrt(sum b_i^2)/b,
    with M = L + per/2, R^2 = 2 b^2 (C - m)/vol.  Returned as the least integer L satisfying both
    (checked with exact squares)."""
    per, vol = invariants(b, bs)
    C = C_const(b, bs)
    R2 = Fr(2 * b * b, vol) * (C - m)
    w2 = sum(w * w for w in bs)
    bmin = min(bs)

    def ok(L):
        M = Fr(2 * L + per, 2)
        x = M * bmin / vol - Fr(1, 2)          # need x >= R  <=> x >= 0 and x^2 >= R2
        y = M * b / vol - Fr(3, 2)             # need y >= R*sqrt(w2)/b <=> y>=0 and y^2 >= R2*w2/b^2
        return x >= 0 and x * x >= R2 and y >= 0 and y * y >= R2 * w2 / (b * b)
    L = -per
    while not ok(L):
        L += 1
    # ok is monotone in L (both sides increase), so L is the least
    return L


# ---------------- H_p of Theorem P ----------------
def ehr_p(p, t):
    M, rho = divmod(t, 2 * p)
    return p * M * (M + 1) // 2 + (M + 1) * (rho // 2 + 1)


def H(p, t):
    d = -(-t // (4 * p)) if t % 2 == 0 else 0
    dl = 1 if (t % 2 == 0 and 0 < t % (4 * p) < 2 * p) else 0
    return ehr_p(p, t) - d + dl


def ehr_p_direct(p, t):
    return sum(1 for n in range(t // (2 * p) + 1) for m in range((t - 2 * p * n) // 2 + 1))


def apriori_onsets(b, bs):
    """Theorem G with no lattice computation: gap0 = (1/8) sum(b^2 - b_i^2) >= C - phi everywhere.
    L0 = onset(b, bs, C - gap0);  t1 = least integer t >= max(L0, 1) with
        (2t - 1 + per)/(2 vol) >= gap0   and   S(t) + C - gap0 >= 1.
    Then cap_X(t) = S(t) + phi(t mod vol) for all t >= t1."""
    per, vol = invariants(b, bs)
    C = C_const(b, bs)
    g0 = apriori_gap(b, bs)
    L0 = onset(b, bs, C - g0)
    t = max(L0, 1)
    while not (Fr(2 * t - 1 + per, 2 * vol) >= g0 and S(t, b, bs) + C - g0 >= 1):
        t += 1
    return g0, L0, t


def ball_points(center, R2):
    """all integer vectors e with sum (e_i - c_i)^2 <= R2 (center: Fractions, R2: Fraction); numpy int64 array."""
    n = len(center)
    den = 1
    for c in center:
        den = den * c.denominator // gcd(den, c.denominator)
    Cn = [int(c * den) for c in center]                 # e_i - c_i = (den e_i - Cn_i)/den
    B = int(floor(R2 * den * den))
    pts = np.zeros((1, 0), dtype=np.int64)
    rem = np.array([B], dtype=np.int64)
    for i in range(n):
        R = isqrt(int(ceil(R2))) + 1
        cand = np.arange(int(floor(center[i] - R)), int(ceil(center[i] + R)) + 1, dtype=np.int64)
        d2 = (den * cand - Cn[i]) ** 2
        ok = d2[None, :] <= rem[:, None]
        ii, jj = np.nonzero(ok)
        pts = np.concatenate([pts[ii], cand[jj][:, None]], axis=1)
        rem = rem[ii] - d2[jj]
    return pts


def F_unc_ball(L, b, bs, gap):
    """same as F_unc but enumerates the ball directly (fast for larger n)."""
    per, vol = invariants(b, bs)
    Dst, est = vstar(L, b, bs)
    R2 = Fr(2 * b * b, vol) * gap
    P = ball_points(est, R2)
    w = np.array(bs, dtype=np.int64)
    num = L + P @ w
    keep = num % b == 0
    P, D = P[keep], num[keep] // b
    val = (D + 1) * (D + 2) // 2 - ((P * (P + 1)) // 2).sum(axis=1)
    best = int(val.max())
    idx = np.nonzero(val == best)[0]
    return best, [(int(D[i]), tuple(int(x) for x in P[i])) for i in idx]


def F_orthant_levels(b, bs, Lmax, Amax):
    """F(L) = max{Q(D,e): D,e >= 0, bD - sum b_i e_i = L}, L = 0..Lmax (None if empty), via the knapsack."""
    P = pmin_table(bs, Amax)
    out = []
    for L in range(Lmax + 1):
        A = np.arange((-L) % b, Amax + 1, b)
        A = A[P[A] < 10 ** 17]
        D = (L + A) // b
        vals = (D + 1) * (D + 2) // 2 - P[A]
        out.append(int(vals.max()) if len(vals) else None)
    return out


def balanced_cost(s, mu):
    """min of sum_{i<=mu} e_i(e_i+1)/2 over INTEGER e (any sign) with sum e_i = s: the balanced split
    (convexity of e(e+1)/2 on Z).  Vectorised over numpy s."""
    q, r = np.divmod(s, mu)
    return r * (q + 1) * (q + 2) // 2 + (mu - r) * q * (q + 1) // 2


def F_unc_grouped(L, b, bs, gap):
    """F_unc(L) with equal weights grouped.  Search region: for group j (weight w_j, multiplicity mu_j,
    group sum s_j), Cauchy-Schwarz gives sum_{i in j}(e_i - e*_j)^2 >= (s_j - mu_j e*_j)^2/mu_j, so every point
    of the ball |e - e*|^2 <= R^2 (Lemma 2(c)) has sum_j (s_j - mu_j e*_j)^2/mu_j <= R^2.  Returns F only."""
    from collections import Counter
    per, vol = invariants(b, bs)
    grp = sorted(Counter(bs).items())
    M = Fr(2 * L + per, 2)
    R2 = Fr(2 * b * b, vol) * gap
    cen = [mu * (M * w / vol - Fr(1, 2)) for w, mu in grp]      # centre of s_j
    # scaled ellipsoid: sum (s_j - cen_j)^2 / mu_j <= R2  ->  enumerate recursively with numpy
    den = 1
    for c in cen:
        den = den * c.denominator // gcd(den, c.denominator)
    lcm_mu = 1
    for _, mu in grp:
        lcm_mu = lcm_mu * mu // gcd(lcm_mu, mu)
    # integer form: sum (lcm_mu/mu_j) (den s_j - den cen_j)^2 <= R2 * lcm_mu * den^2
    B = int(floor(R2 * lcm_mu * den * den))
    pts = np.zeros((1, 0), dtype=np.int64)
    rem = np.array([B], dtype=np.int64)
    for (w, mu), c in zip(grp, cen):
        Rj = isqrt(int(ceil(R2 * mu))) + 1
        cand = np.arange(int(floor(c - Rj)), int(ceil(c + Rj)) + 1, dtype=np.int64)
        d2 = (lcm_mu // mu) * (den * cand - int(c * den)) ** 2
        ok = d2[None, :] <= rem[:, None]
        ii, jj = np.nonzero(ok)
        pts = np.concatenate([pts[ii], cand[jj][:, None]], axis=1)
        rem = rem[ii] - d2[jj]
    wv = np.array([w for w, _ in grp], dtype=np.int64)
    num = L + pts @ wv
    keep = num % b == 0
    pts, D = pts[keep], num[keep] // b
    val = (D + 1) * (D + 2) // 2
    for j, (w, mu) in enumerate(grp):
        val = val - balanced_cost(pts[:, j], mu)
    return int(val.max())
