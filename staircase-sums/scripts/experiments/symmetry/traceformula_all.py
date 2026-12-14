import os
"""REPORT4 Theorem 3(2): tr(A(1)^n) = eps^-n + eps^n + k_n for n = 1..3, all table r (exact integers via mod 2^61-1,
values are < modulus for n=1; for n = 2, 3 compared mod the prime)."""
import json, sys
from weighted import build, PR
from qd import QD
from fractions import Fraction as Fr
def matmul(A, B):
    n = len(A); return [[sum(A[i][k] * B[k][j] for k in range(n)) % PR for j in range(n)] for i in range(n)]
rs = [json.loads(l)['r'] for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'results', 'table_q12_r10_all.jsonl'))]
bad = 0
for pq in rs:
    p, q = map(int, pq.split('/'))
    res = build(p, q, mode='mod', TS=[1]); nc = res['nc']; eps = res['eps']
    A1 = [[w.vals[d][0][0] for d in range(nc)] for w in res['words']]
    X, Y = 2 * eps.a, -2 * eps.b; cc = (X + Y * p) / 2; assert cc.denominator == 1; cc = int(cc)
    P = A1; e = QD(1); ok = True
    for n in range(1, 4):
        e = e * eps
        tr = sum(P[i][i] for i in range(nc)) % PR
        kn = 2 * sum(1 for j in range(1, q) if (j * (pow(cc, n, q) - 1)) % q == 0)
        val = e + QD(1) / e + kn; assert val.b == 0 and val.a.denominator == 1
        ok = ok and (tr == int(val.a) % PR)
        P = matmul(P, A1)
    if not ok: bad += 1; print('FAIL', pq, flush=True)
print('checked', len(rs), 'failures', bad)
