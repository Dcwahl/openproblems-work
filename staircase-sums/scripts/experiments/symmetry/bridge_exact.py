import os
"""Exact bridge check for small r:
 (1) A_P(y) from the repo engine (PROOF.md cells at level n0 = 0, words from level L) equals A_R4(y) computed
     directly from the definition in report1/REPORT4 (itinerary of eps0 * I_c under R_delta until return to
     [0, eps0), weights = prefix sums of F), entry by entry as Laurent polynomials;
 (2) along the way: return point = eps0 * R_delta(y) and excursion sum = F(y) (the (A3) identity) at every midpoint;
 (3) tr(A(y)^n) is palindromic (y <-> 1/y) as an exact Laurent polynomial for n = 1..2q;
 (4) tr(A(1)^n) = eps^-n + eps^n + k_n (REPORT4 Thm 3(2)), k_n = 2 #{1<=j<q : j (c^n - 1) = 0 mod q};
 (5) max/min cycle mean of A_P (Karp) equals the table's lam+ / lam-."""
import sys, json
from fractions import Fraction as Fr
from weighted import build, mat_exact
from renorm import setup
from qd import QD
from math import isqrt

def pmul(a, b):
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            out[e1 + e2] = out.get(e1 + e2, 0) + c1 * c2
    return out
def padd(a, b):
    out = dict(a)
    for e, c in b.items(): out[e] = out.get(e, 0) + c
    return {e: c for e, c in out.items() if c}
def mmul(A, B):
    n = len(A); C = [[{} for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for k in range(n):
            if not A[i][k]: continue
            for j in range(n):
                if B[k][j]: C[i][j] = padd(C[i][j], pmul(A[i][k], B[k][j]))
    return C
def karp(nc, W, sign):
    # max cycle mean of edge weights W[(c,d)] = list of weights (sign=+1) or min (sign=-1), Karp on super-source
    NEG = None
    best = None
    INF = float('inf')
    Dk = [[None] * nc for _ in range(nc + 1)]
    for v in range(nc): Dk[0][v] = Fr(0)
    for k in range(1, nc + 1):
        for v in range(nc):
            m = None
            for u in range(nc):
                if Dk[k-1][u] is None or (u, v) not in W: continue
                val = Dk[k-1][u] + sign * max(sign * w for w in W[(u, v)])
                if m is None or sign * val > sign * m: m = val
            Dk[k][v] = m
    for v in range(nc):
        if Dk[nc][v] is None: continue
        worst = None
        for k in range(nc):
            if Dk[k][v] is None: continue
            val = Fr(Dk[nc][v] - Dk[k][v], nc - k)
            if worst is None or sign * val < sign * worst: worst = val
        if best is None or sign * worst > sign * best: best = worst
    return best

table = {json.loads(l)['r']: json.loads(l) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'results', 'table_q12_r10_all.jsonl'))}
for pq in sys.argv[1:]:
    p, q = map(int, pq.split('/'))
    res = build(p, q, mode='exact'); nc = res['nc']
    AP = mat_exact(res)
    # direct construction
    delta, disc, F = setup(p, q)
    A = QD(1) - delta
    pts = sorted({x.key(): x for x in [QD(0), A] + disc}.values(), key=float); pts.append(QD(1))
    def cell(x):
        for i in range(len(pts) - 1):
            if pts[i] <= x < pts[i + 1]: return i
    sF = [F((pts[i] + pts[i + 1]) / 2) for i in range(nc)]
    assert sF == res['s'], 'level-0 sums differ'
    eps = res['eps']                       # product of Rauzy scale factors over the period
    t = table[pq]; rho = QD(Fr(t['rho_exact'][0]), Fr(t['rho_exact'][1]))
    assert eps * rho == QD(1), 'eps != 1/rho'
    AR = [[{} for _ in range(nc)] for _ in range(nc)]
    a3ok = True
    for c in range(nc):
        y = (pts[c] + pts[c + 1]) / 2
        x = eps * y; pref = Fr(0); k = 0
        while True:
            d = cell(x)
            AR[c][d][pref] = AR[c][d].get(pref, 0) + 1
            pref += F(x); k += 1
            x = (x + delta).frac()
            if x < eps: break
        Ry = (y + delta).frac()
        a3ok = a3ok and (x == eps * Ry) and (pref == F(y))
    same = all(AR[c][d] == {e: v for e, v in AP[c][d].items()} for c in range(nc) for d in range(nc))
    # traces palindromic
    pal = True; P = AP; trs = []
    for n in range(1, nc + 1):
        tr = {}
        for i in range(nc): tr = padd(tr, P[i][i])
        pal = pal and all(tr.get(-e, 0) == v for e, v in tr.items())
        trs.append(sum(tr.values()))
        if n < nc: P = mmul(P, AP)
    # trace formula
    D = p * p - 4 * q * q
    # c from eps = c - Y q a  (A3_v2 Lemma 2.1): eps = (X - Y sqrt D)/2 ; c = (X + Y p)/2
    X, Y = 2 * eps.a, -2 * eps.b
    cc = (X + Y * p) / 2; assert cc.denominator == 1; cc = int(cc)
    tf = True; epsn = QD(1)
    for n in range(1, min(nc, 6) + 1):
        epsn = epsn * eps
        kn = 2 * sum(1 for j in range(1, q) if (j * (pow(cc, n, q) - 1)) % q == 0)
        pred = epsn + QD(1) / epsn + kn
        tf = tf and (pred == QD(trs[n - 1]))
    W = {(c, d): list(AP[c][d].keys()) for c in range(nc) for d in range(nc) if AP[c][d]}
    lp, lm = karp(nc, W, +1), karp(nc, W, -1)
    print(json.dumps(dict(r=pq, cells=nc, L=res['L'], AP_equals_direct_AR4=same, A3_midpoints=a3ok,
                          traces_palindromic_n_le_d=pal, trace_formula_n_le_6=tf,
                          lam=[str(lp), str(lm)], table_lam=[t['lam_plus'], t['lam_minus']],
                          lam_match=(str(lp) == t['lam_plus'] and str(lm) == t['lam_minus']))), flush=True)
