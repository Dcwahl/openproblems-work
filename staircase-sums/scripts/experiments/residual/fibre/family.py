"""Family (p+2q; p, q^4), coprime p > 3q: W ~ F, kappa_+ = 1/(2(qM+p)) (M = floor(p/q)), kappa_- = 0,
both strict w.r.t. -+1/(4p); binding right class pulls back to (M+2; M,1^4 | 2^M, 1, 0..); a left flat class exists.
Exact integer/Fraction arithmetic. Also checks per/vol of the polygon (0,0),(0,2q),(p-3q,2q),(p+q,q),(p+q,0)."""
import os, sys
from fractions import Fraction as Fr
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frame import *
from binding import inv
from ech import per_vol
Q = int(sys.argv[1]); P = int(sys.argv[2])
n = bad = 0
for q in range(2, Q + 1):
    for p in range(3 * q + 1, P + 1):
        if gcd(p, q) != 1: continue
        b, bs = p + 2 * q, [p, q, q, q, q]
        V = [(0, 2 * q), (p - 3 * q, 2 * q), (p + q, q), (p + q, 0)]
        assert per_vol(V) == (2 * (p + q), 4 * p * q)
        W, ops, Wr, fib, i1 = frame(b, bs, p, q)
        M = p // q
        ok = fib
        if fib:
            cR, kR, infoR = constraints(b, bs, p, q, 1)
            cL, kL, infoL = constraints(b, bs, p, q, -1)
            ok = kR[0] == Fr(1, 2 * (q * M + p)) and kL[0] == 0 and kR[0] > Fr(1, 4 * p) and kL[0] > Fr(-1, 4 * p)
            # right binding class pulled back
            PA, PB, UF, tau, i1, _ = infoR
            target = [M + 2, M, 1, 1, 1, 1] + [2] * M + [1] + [0] * (len(W) - 7 - M)
            found = False
            for (nm, cm, cs) in cR:
                if cm > 0 and Fr(-cs, cm) == kR[0] and nm.startswith('E'):
                    i = int(nm[1:]); e = [0] * len(W); e[i] = -1
                    E = inv(ops, e)
                    if E == target: found = True
            ok = ok and found
        n += 1
        if not ok: bad += 1; print('BAD', p, q, fib, flush=True)
print('family members checked', n, 'bad', bad)
