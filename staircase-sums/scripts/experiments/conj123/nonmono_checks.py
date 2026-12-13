from fractions import Fraction as Fr
import numpy as np
from ech import ech_convex, cap_from_seq
from genweights import general_weights, pv, cap_lower_bound
from residual import N_ell

cases = {
    'reflexive quad per=vol=4 (r=2)': [(0, 0), (1, 0), (2, 2), (0, 1)],
    'per6 vol8 a0=2 (residual, nonmono)': [(0, 0), (2, 0), (4, 2), (0, 1)],
    'per8 vol16 a0=1 (r=2, L=1/4)': [(0, 0), (5, 0), (1, 3), (0, 1)],
    'per12 vol36 a0=1 (r=2, L=1/6)': [(0, 0), (5, 0), (5, 3), (2, 5), (0, 1)],
    'E(3,4) (residual, monotone)': [(0, 0), (4, 0), (0, 3)],
}
K = 4000
for name, P in cases.items():
    b, bs = general_weights(P)
    per, vol = pv(P)
    c = ech_convex(b, bs, K, slack=4)
    Tm = int(c[-1]) - 1
    cap = cap_from_seq(c, Tm)
    G = [Fr(int(cap[T])) - Fr(T * T + per * T, 2 * vol) for T in range(Tm + 1)]
    T0 = next(t0 for t0 in range(Tm + 1 - vol) if all(G[t] == G[t + vol] for t in range(t0, Tm + 1 - vol)))
    Gam = [str(G[t]) for t in range(Tm - (Tm % vol) - vol, Tm - (Tm % vol))][:12]
    # a0 and ellipsoid (u,v)
    r = Fr(per * per, vol) - 2
    from math import isqrt
    D = r * r - 4
    s = Fr(isqrt(D.numerator), isqrt(D.denominator)); a0 = (r + s) / 2
    p, q = a0.numerator, a0.denominator
    u, v = Fr(per * q, p + q), Fr(per * p, p + q)
    assert u.denominator == 1 and v.denominator == 1
    cE = N_ell(int(u), int(v), K)
    bad = np.nonzero(cE > c)[0]
    res63 = f'FAILS first at k={int(bad[0])} (c_k(E)={cE[bad[0]]} > c_k(X)={c[bad[0]]})' if len(bad) else f'HOLDS for all k<{K}'
    # elementary lower bound vs exact cap
    worst = None
    for T in range(5 * vol, min(Tm, 12 * vol)):
        lb = cap_lower_bound(b, bs, T, span=2)
        assert lb <= cap[T], (T, lb, cap[T])
        gap = Fr(lb) - Fr(T * T + per * T, 2 * vol)
        worst = gap if worst is None or gap < worst else worst
    print(f'{name}: weights ({b};{bs}) per={per} vol={vol} a0={a0} E(u,v)=E({u},{v})')
    print(f'   cap_X - (T^2+per T)/(2vol): periodic mod vol from T0={T0} (to T={Tm}); Gamma (one period, from class 0): {Gam}')
    print(f'   (6.3) c_k(E(u,v)) <= c_k(X): {res63}')
    print(f'   elementary LB from (2.7): LB <= cap everywhere; min over T in [5vol,12vol) of LB - S(T) = {worst} (bounded below)')
