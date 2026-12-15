"""Independent check: det(xI - A(y)) = det(xI - A(1/y)) (traces mod 2^61-1 at random y) for Galois pairs of any norm,
recording n0 and H0 = floor(q alpha) - q conj(alpha). Uses the repo engine with renorm.GEN."""
import os, sys, random, json, time, signal
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))  # staircase-sums/scripts
sys.path.insert(0, R); sys.path.insert(0, os.path.join(R, 'experiments', 'symmetry'))
from certify import watchdog; watchdog(2500)
from fractions import Fraction as Fr
from math import floor, sqrt
import renorm
from weighted import build, PR
def matmul(A, B):
    n = len(A); return [[sum(A[i][k] * B[k][j] for k in range(n)) % PR for j in range(n)] for i in range(n)]
def traces(A, N):
    out = []; P = A
    for n in range(1, N + 1):
        out.append(sum(P[i][i] for i in range(len(A))) % PR)
        if n < N: P = matmul(P, A)
    return out
class TO(Exception): pass
def al(*a): raise TO()
signal.signal(signal.SIGALRM, al)
random.seed(7)
cases = []
for D in (2, 3, 5, 6, 7, 10, 13):
    for u in (Fr(1, 4), Fr(1, 6), Fr(1, 3), Fr(3, 10), Fr(3, 8), Fr(-1, 6), Fr(5, 12)):
        for v in (Fr(1), Fr(1, 2), Fr(1, 3), Fr(1, 5), Fr(1, 9), Fr(2, 3), Fr(-1, 2)):
            cases.append((D, u, v))
stats = {'ok': 0, 'fail': 0, 'to': 0, 'err': 0}
for D, u, v in cases:
    t = (2 * u) % 1; p, q = t.numerator, t.denominator
    al_f = float(u) + float(v) * sqrt(D); alb = float(u) - float(v) * sqrt(D)
    if al_f < alb: al_f, alb = alb, al_f
    H0 = floor(q * al_f) - q * alb
    renorm.GEN = (D, u, v); signal.alarm(60)
    try:
        TS = [random.randrange(2, PR - 1) for _ in range(2)]
        res = build(p, q, mode='mod', TS=TS); signal.alarm(0)
        nc = res['nc']; ok = True; nontriv = False
        for k in range(len(TS)):
            Ay = [[w.vals[d][k][0] for d in range(nc)] for w in res['words']]
            Ai = [[w.vals[d][k][1] for d in range(nc)] for w in res['words']]
            ok = ok and traces(Ay, nc) == traces(Ai, nc); nontriv = nontriv or Ay != Ai
        stats['ok' if ok else 'fail'] += 1
        print(json.dumps(dict(D=D, u=str(u), v=str(v), q=q, norm=str(u*u - v*v*D), H0=round(H0, 3), n0=res['n0'], L=res['L'], cells=nc, sym=ok, nontriv=nontriv)), flush=True)
    except TO: stats['to'] += 1
    except Exception as e: signal.alarm(0); stats['err'] += 1; print('err', D, u, v, repr(e)[:100], flush=True)
print('SUMMARY', stats)
