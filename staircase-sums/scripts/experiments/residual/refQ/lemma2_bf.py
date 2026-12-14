"""Referee: independent brute force of Lemmas 1-3 of Theorem Q (no code from q2/).
Exact Fractions / integers throughout.

Setting: a0 = p/q (gcd 1, p > q >= 1), line (m' + n' z)/c, c = 2(q m' + p n'), delta = p n' - q m'.
ehr_z(t) = #{(m,n) >= 0 : c(m + n z) <= t (m' + n' z)}
E0(t)    = #{(m,n) >= 0 : 2qm + 2pn <= t}
L0(t)    = #{n : n* < n <= t/2p, x0(n) in Z},  n* = t n'/c, x0(n) = t/(2q) - n p/q
H        = E0 - L0
Checks, per (params, t, z):
  (lim)   ehr_{a0+eps}(t) = H(t)                        [Lemma 1]
  (star)  ehr_z - H = sum_{n<n*} g(n) - sum_{n>n*} e(n), with g, e computed row by row
  (pair)  for every loss row n* < n <= N: e(n) <= g(N - n), 0 <= N-n < n*
  (N)     N exists, N <= 2n*, N >= floor(2n*) - (q-1), pN = t mod q
  (unp)   loss rows n > N: x0(n) < -t delta/(q c) + (q-1)p/q
  (iii)   q >= 2, delta >= 1, t >= t1: ehr_z >= H for all z > a0
  (iv)    q >= 2, delta >= 1, m' >= 1, s <= s0, any t: ehr_z >= H, and every e(n) = 0 when t < t1
  (i)     q = 1, delta >= 0: ehr_z >= H;   (ii) m' = 0: ehr_z >= H
  (L3)    (H - S)(t + 4pq) - (H - S)(t) = 0 (t odd), in {0,1} (t even), when delta >= 0
"""
import os, sys, random
from fractions import Fraction as F
from math import gcd, floor, ceil
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')))
from certify import watchdog
watchdog(2000)


def ehr(p, q, mp, np_, t, z):
    c = 2 * (q * mp + p * np_)
    R = F(t) * (mp + np_ * z) / c
    tot = 0
    n = 0
    while n * z <= R:
        tot += floor(R - n * z) + 1
        n += 1
    return tot


def E0(p, q, t):
    return sum(1 for n in range(t // (2 * p) + 1) for m in range((t - 2 * p * n) // (2 * q) + 1))


def L0(p, q, mp, np_, t):
    c = 2 * (q * mp + p * np_)
    nstar = F(t * np_, c)
    cnt = 0
    for n in range(0, t // (2 * p) + 1):
        x0 = F(t, 2 * q) - F(n * p, q)
        if n > nstar and x0.denominator == 1:
            cnt += 1
    return cnt


from functools import lru_cache
@lru_cache(maxsize=None)
def H(p, q, mp, np_, t):
    return E0(p, q, t) - L0(p, q, mp, np_, t)


def S(p, q, t):
    return F(t * t + 2 * (p + q) * t, 8 * p * q)


def nint_open_closed(a, b):   # #Z cap (a, b], also restricted to >= 0
    if b <= a:
        return 0
    lo = max(floor(a) + 1, 0)
    hi = floor(b)
    return max(0, hi - lo + 1)


def nint_open_open(a, b):     # #Z>=0 cap (a, b)
    if b <= a:
        return 0
    lo = max(floor(a) + 1, 0)
    hi = ceil(b) - 1
    return max(0, hi - lo + 1)


def rows(p, q, mp, np_, t, z):
    c = 2 * (q * mp + p * np_)
    nstar = F(t * np_, c)
    s = z - F(p, q)
    x0 = lambda n: F(t, 2 * q) - F(n * p, q)
    xz = lambda n: x0(n) + s * (nstar - n)
    nmax = int(F(t) * (mp + np_ * z) / c / F(p, q)) + 3
    nmax = max(nmax, t // (2 * p) + 3)
    g = {n: nint_open_closed(x0(n), xz(n)) for n in range(0, nmax) if n < nstar}
    e = {n: nint_open_open(xz(n), x0(n)) for n in range(0, nmax) if n > nstar}
    return nstar, x0, g, e


def check(p, q, mp, np_, t, z, fails, tag):
    c = 2 * (q * mp + p * np_)
    d = p * np_ - q * mp
    h = H(p, q, mp, np_, t)
    v = ehr(p, q, mp, np_, t, z)
    nstar, x0, g, e = rows(p, q, mp, np_, t, z)
    if v - h != sum(g.values()) - sum(e.values()):
        fails.append(('star', p, q, mp, np_, t, z))
    # N
    pbar = pow(p, -1, q) if q > 1 else 0
    target = (pbar * t) % q
    fl = floor(2 * nstar)
    N = fl - ((fl - target) % q)
    if not (N <= 2 * nstar and N >= fl - (q - 1) and (p * N - t) % q == 0):
        fails.append(('N', p, q, mp, np_, t))
    for n, en in e.items():
        if n <= N:
            m2 = N - n
            if not (0 <= m2 < nstar):
                fails.append(('range', p, q, mp, np_, t, n, N))
                continue
            if (x0(n) + x0(m2)).denominator != 1:
                fails.append(('frac', p, q, mp, np_, t, n))
            if en > g[m2]:
                fails.append(('pair', p, q, mp, np_, t, z, n, en, g[m2]))
        else:
            if d >= 0 and not (x0(n) < F(-t * d, q * c) + F((q - 1) * p, q)):
                fails.append(('unp', p, q, mp, np_, t, n))
    return v, h, e


def main():
    random.seed(20261214)
    fails = []
    cnt = {k: 0 for k in ('lim', 'i', 'ii', 'iii', 'iv', 'iv_e0', 'L3', 'beyond_s0_fail', 'tlt1_fail')}
    params = set()
    while len(params) < 70:
        q = random.choice([1, 2, 2, 3, 3, 4, 5, 6])
        p = random.randint(q + 1, 4 * q + 9)
        if gcd(p, q) != 1:
            continue
        np_ = random.choice([1, 1, 1, 2, 3])
        mmax = (np_ * p) // q
        mp = random.randint(0, mmax)
        if (q * mp + p * np_) == 0:
            continue
        params.add((p, q, mp, np_))
    params = sorted(params) + [(7, 2, 3, 1), (9, 2, 4, 1), (11, 2, 5, 1), (10, 3, 3, 1), (7, 2, 0, 1), (5, 3, 4, 3)]
    for (p, q, mp, np_) in params:
        c = 2 * (q * mp + p * np_)
        d = p * np_ - q * mp
        a0 = F(p, q)
        t1 = ceil(F(c * p * (q - 1), d)) if d > 0 else None
        s0 = F(d, 2 * q * q * (q - 1) * mp) if (q > 1 and mp > 0 and d > 0) else None
        Tm = 150 if t1 is None else min(max(150, t1 + 60), 450)
        # Lemma 1
        for t in range(0, Tm, 3):
            if ehr(p, q, mp, np_, t, a0 + F(1, 10 ** 12)) != H(p, q, mp, np_, t):
                fails.append(('lim', p, q, mp, np_, t))
            cnt['lim'] += 1
        # Lemma 3
        if d >= 0:
            per = 4 * p * q
            for t in range(0, 120):
                inc = (H(p, q, mp, np_, t + per) - S(p, q, t + per)) - (H(p, q, mp, np_, t) - S(p, q, t))
                if (t % 2 and inc != 0) or (t % 2 == 0 and inc not in (0, 1)):
                    fails.append(('L3', p, q, mp, np_, t, inc))
                cnt['L3'] += 1
        # Lemma 2 cases + structure
        svals = [F(1, 10 ** 9), F(1, 1000), F(1, 37), F(1, 5), F(1, 2), F(1), F(7, 3), F(10), F(61, 2)]
        for t in list(range(0, Tm, 1 if Tm <= 200 else 2)):
            zs = []
            if q == 1 or mp == 0 or (t1 is not None and t >= t1):
                zs = [a0 + s for s in svals] + [a0 + F(random.randint(1, 10 ** 6), random.randint(1, 10 ** 4)) for _ in range(2)]
            if s0 is not None:
                zs += [a0 + s0, a0 + s0 * F(random.randint(1, 999), 1000), a0 + s0 * F(1, 7)]
                # also just beyond s0 when t < t1 (expected to fail sometimes: informational)
                zb = a0 + s0 * F(random.randint(1001, 30000), 1000)
                if t1 is not None and t < t1:
                    v, h, e = check(p, q, mp, np_, t, zb, [], 'b')
                    if v < h:
                        cnt['beyond_s0_fail'] += 1
            if t1 is not None and t < t1 and q > 1:
                # informational: large s, t < t1
                v = ehr(p, q, mp, np_, t, a0 + F(1, 2))
                if v < H(p, q, mp, np_, t):
                    cnt['tlt1_fail'] += 1
            for z in zs:
                v, h, e = check(p, q, mp, np_, t, z, fails, '')
                s = z - a0
                case = None
                if q == 1 and d >= 0:
                    case = 'i'
                elif mp == 0:
                    case = 'ii'
                elif q >= 2 and d >= 1 and t1 is not None and t >= t1:
                    case = 'iii'
                elif s0 is not None and s <= s0:
                    case = 'iv'
                if case:
                    cnt[case] += 1
                    if v < h:
                        fails.append(('L2' + case, p, q, mp, np_, t, z))
                if s0 is not None and s <= s0 and t1 is not None and t < t1:
                    cnt['iv_e0'] += 1
                    if any(e.values()):
                        fails.append(('iv_e0', p, q, mp, np_, t, z))
    print('params', len(params))
    print('counts', cnt)
    print('failures', len(fails), fails[:12])


if __name__ == '__main__':
    main()
