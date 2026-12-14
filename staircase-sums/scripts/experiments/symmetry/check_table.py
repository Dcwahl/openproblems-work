"""Check A3_v2 Theorem 4.1 / Lemma 2.1 against the certified table:
 - cells == 2q, n0 == 0
 - rho_exact == 1/eps0 where eps0 = fundamental totally positive unit (<1) of O = Z + Z delta
 - L (table, = L*P) == LP from the CF of delta (sum a_j if period even, 2 sum a_j if odd)
Uses exact integer arithmetic for the CF of 1/delta = (P + sqrt D)/Q."""
import json, sys
from math import isqrt
from fractions import Fraction as Fr
rows = [json.loads(l) for l in open(sys.argv[1])]
bad = 0
for r in rows:
    p, q = map(int, r['r'].split('/')); D = p*p - 4*q*q; sD = isqrt(D)
    N0 = (p + sD) // 2 if (p + sD) % 2 == 0 or True else None
    # floor(q a) = floor((p + sqrt D)/2)
    N0 = (p + sD) // 2 if sD*sD != D else None
    # careful floor((p+sqrtD)/2): sqrt D irrational, so floor = (p + isqrt(D)) // 2
    m0 = p - 2*N0                     # delta = (m0 + sqrt D)/2
    # 1/delta = 2/(m0 + sqrtD) = 2(sqrtD - m0)/(D - m0^2) ; write x = (P + sqrtD)/Q
    P, Q = -m0, (D - m0*m0)//2
    assert (D - m0*m0) % 2 == 0
    # ensure Q | D - P^2 (standard form); multiply if needed
    if (D - P*P) % Q != 0:
        P, Q, Dm = P*abs(Q), Q*abs(Q), D*Q*Q
    else:
        Dm = D
    sDm = isqrt(Dm)
    seen = {}; cf = []
    while (P, Q) not in seen:
        seen[(P, Q)] = len(cf)
        a = (P + sDm) // Q if Q > 0 else -((-(P + sDm) - 1) // (-Q) ) - 1
        # robust floor of (P + sqrt Dm)/Q
        import decimal
        a = (P + sDm) // Q if Q > 0 else None
        if a is None:
            raise SystemExit('Q<0 unexpected')
        cf.append(a)
        P = a*Q - P; Q = (Dm - P*P)//Q
    start = seen[(P, Q)]
    assert start == 0, ('not purely periodic', r['r'], cf, start)
    s = len(cf)
    # unit from period matrix C = prod [[a,1],[1,0]] acting on (1/delta, 1): eigenvalue lam = C[1][0]*x + C[1][1] where x = 1/delta?
    # Use: C (1, delta)^T = lam (1, delta)^T ; lam = C00 + C01*delta  (as in A3_v2 Thm 4.1(3))
    import numpy as np
    C = [[1,0],[0,1]]
    for a in (cf if s % 2 == 0 else cf + cf):
        C = [[C[0][0]*a + C[0][1], C[0][0]], [C[1][0]*a + C[1][1], C[1][0]]]
    # lam = C00 + C01*delta, delta = (m0 + sqrt D)/2 -> lam = (2 C00 + C01 m0)/2 + C01/2 sqrtD
    lam = (Fr(2*C[0][0] + C[0][1]*m0, 2), Fr(C[0][1], 2))
    LP = sum(cf) * (1 if s % 2 == 0 else 2)
    rho = (Fr(r['rho_exact'][0]), Fr(r['rho_exact'][1]))
    ok = (r['cells'] == 2*q and r['n0'] == 0 and rho == lam and r['L'] == LP)
    if not ok:
        bad += 1; print('MISMATCH', r['r'], 'cells', r['cells'], 'L', r['L'], 'LP', LP, 'rho', rho, 'lam', lam, 'cf', cf)
print('rows', len(rows), 'mismatches', bad)
