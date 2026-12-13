"""Referee checks on exact d(T) (exact_d.py):
 (a) Lemma III.1: R(X) = sum_{T<=X} d(T) - (X/per)(A_u(floor(X/u)) - A_u(floor(X/v))) should be O(X);
 (b) Cor III.2: sum_{T<=X} d(T) / X bounded;
 (c) running min / max of d(T) vs log X;
 (d) per-class Cesaro means (1/H) sum_{n<H} d(n per + j) (mu_j = 0 => bounded) and their sum over j.
"""
import sys
import numpy as np
from exact_d import exact_E

pairs = [(32, 64), (33, 99), (35, 49), (36, 48), (44, 121), (12, 16), (6, 4), (9, 9), (13, 13)]
Xmax = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000
for per, vol in pairs:
    E, info = exact_E(per, vol, Xmax)
    d = E / (2.0 * vol)
    u, v, Dl = info['u'], info['v'], info['Dl']
    k = info['k']
    # {k u} = k u - floor(k u); floor(k u) = ceil(k u) - 1 (k u irrational)
    # k u = (k per - k sqrtD)/2 ; k sqrtD = tk + f_k
    fk = k.astype(np.float64) * np.sqrt(Dl) - info['tk']          # frac of k sqrtD in [0,1)
    ku_frac = ((k * per - info['tk']).astype(np.float64) - fk) / 2.0 - (info['ck'] - 1)
    assert np.all(ku_frac > -1e-6) and np.all(ku_frac < 1 + 1e-6)
    psi = ku_frac - 0.5
    C = np.cumsum(psi)
    Acum = np.cumsum(C)
    def A(M):
        return Acum[M - 1] / M
    S = np.cumsum(d)
    rows = []
    for X in [10 ** 4, 10 ** 5, 10 ** 6, Xmax]:
        if X > Xmax: continue
        Kx, Lx = int(X // u), int(X // v)
        pred = (X / per) * (A(Kx) - A(Lx))
        rows.append('X=%.0e sum/X=%+.4f pred/X=%+.4f R/X=%+.4f Au(K)=%+.3f Au(L)=%+.3f min=%+.3f max=%+.3f' % (
            X, S[X] / X, pred / X, (S[X] - pred) / X, A(Kx), A(Lx), d[:X + 1].min(), d[:X + 1].max()))
    print('per %d vol %d r %g beta %g' % (per, vol, per * per / vol - 2, per / vol))
    for rr in rows: print('   ', rr)
    # per-class Cesaro means at a few H
    H = (Xmax + 1) // per
    cls = d[:H * per].reshape(H, per)
    means = {}
    for Hh in [H // 100, H // 10, H]:
        m = cls[:Hh].mean(axis=0)
        means[Hh] = m
    m_last = means[H]
    print('    class means at H=%d: max|mean_j| = %.3f, sum_j mean_j = %+.4f; at H/100: max %.3f sum %+.4f' % (
        H, np.abs(m_last).max(), m_last.sum(), np.abs(means[H // 100]).max(), means[H // 100].sum()))
    # j = 1 walk extremes vs log
    w1 = cls[:, 1]
    print('    j=1 walk: min %.3f max %.3f over n<%d; at n<H/100: min %.3f max %.3f' % (w1.min(), w1.max(), H, w1[:H // 100].min(), w1[:H // 100].max()))
    sys.stdout.flush()
