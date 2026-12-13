"""Referee: exact d(T) for all integer 0 <= T <= X, independent of intcase.py / qd.py.

u = (per - sqrt(Dl))/2, v = (per + sqrt(Dl))/2, Dl = per^2 - 4 vol (non-square), so u + v = per, u v = vol.
count(T) = #{(m,n) >= 0 : m u + n v <= T}.  Points: z = n per + k u (k >= 0) or z = m per + l v (l >= 1).
ceil(n per + k u) = n per + ceil(k u); ceil(k u), ceil(l v) computed EXACTLY with integer square roots.
Returns E[T] = 2 vol * d(T) as exact int64 (d(T) = count(T) - (T^2 + per T)/(2 vol)).
"""
import numpy as np
from math import isqrt


def floor_ksqrt(k, Dl):
    """exact floor(k*sqrt(Dl)) for an int64 array k >= 0 (Dl not a square)."""
    k = np.asarray(k, dtype=np.int64)
    t = np.floor(k.astype(np.float64) * np.sqrt(Dl)).astype(np.int64)
    k2D = k * k * Dl  # < 9.2e18 for our ranges (asserted by caller)
    for _ in range(4):
        hi = t * t > k2D
        t[hi] -= 1
        lo = (t + 1) * (t + 1) <= k2D
        t[lo] += 1
    assert np.all(t * t <= k2D) and np.all((t + 1) * (t + 1) > k2D)
    return t


def exact_E(per, vol, X):
    Dl = per * per - 4 * vol
    assert Dl > 0 and isqrt(Dl) ** 2 != Dl
    s = Dl ** .5
    u = (per - s) / 2
    v = (per + s) / 2
    K = int(X / u) + 2
    L = int(X / v) + 2
    assert float(K) ** 2 * Dl < 9e18
    k = np.arange(1, K + 1, dtype=np.int64)
    tk = floor_ksqrt(k, Dl)
    ck = (k * per - tk + 1) // 2          # ceil(k u)
    l = np.arange(1, L + 1, dtype=np.int64)
    tl = floor_ksqrt(l, Dl)
    el = (l * per + tl) // 2 + 1          # ceil(l v)
    B = np.zeros(X + 1, dtype=np.int64)
    B[0] += 1                              # k = 0 line: z = n per, ceil = z
    for arr in (ck, el):
        arr = arr[arr <= X]
        np.add.at(B, arr, 1)
    # D[t] = #{points with ceil(z) = t} = B[t] + D[t - per]
    D = B.copy()
    for t0 in range(per, X + 1, per):
        D[t0:t0 + per] += D[t0 - per:t0][:len(D[t0:t0 + per])]
    count = np.cumsum(D)
    T = np.arange(X + 1, dtype=np.int64)
    E = 2 * vol * count - T * T - per * T
    return E, dict(u=u, v=v, Dl=Dl, tk=tk, ck=ck, k=k)


def naive_E(per, vol, X):
    """direct enumeration with exact comparisons (small X only)."""
    Dl = per * per - 4 * vol
    out = []
    for T in range(X + 1):
        c = 0
        n = 0
        # n v <= T  <=>  n (per + sqrt Dl) <= 2T  <=> n sqrt(Dl) <= 2T - n per
        while True:
            lhs = 2 * T - n * per
            if lhs < 0 or n * n * Dl > lhs * lhs:
                break
            # m u <= T - n v  <=> m (per - sqrtD) <= 2T - n per - n sqrtD  <=> (m - n) sqrtD >= m per + n per - 2T
            # count m >= 0 with that; scan
            m = 0
            while True:
                A = m * per + n * per - 2 * T   # need (m - n) sqrtD >= A
                c_ = m - n
                ok = (c_ >= 0 and (A <= 0 or c_ * c_ * Dl >= A * A)) or (c_ < 0 and A < 0 and c_ * c_ * Dl <= A * A)
                if not ok:
                    break
                m += 1
            c += m
            n += 1
        out.append(2 * vol * c - T * T - per * T)
    return np.array(out, dtype=np.int64)


if __name__ == '__main__':
    for per, vol in [(6, 4), (10, 20), (12, 16), (9, 9), (32, 64), (33, 99), (35, 49), (36, 48), (13, 13), (40, 80), (44, 121)]:
        Dl = per * per - 4 * vol
        if isqrt(Dl) ** 2 == Dl:
            print(per, vol, 'square disc, skip'); continue
        X = 400
        E1, _ = exact_E(per, vol, X)
        E2 = naive_E(per, vol, X)
        print(per, vol, 'r =', per * per / vol - 2, 'beta =', per / vol, 'mismatches (T<=%d):' % X, int(np.sum(E1 != E2)))
