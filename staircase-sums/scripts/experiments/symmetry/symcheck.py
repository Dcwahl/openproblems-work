"""For each r: build A_P(y) mod a 61-bit prime at y = t^2 and y = t^-2 for random t, and compare tr(A^n) for n = 1..2q
(equivalent to equality of characteristic polynomials by Newton's identities).  Also check rho(A_P(1)) bookkeeping."""
import sys, random, time, json
from weighted import build, PR
def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) % PR for j in range(n)] for i in range(n)]
def traces(A, N):
    out = []; P = A
    for n in range(1, N + 1):
        out.append(sum(P[i][i] for i in range(len(A))) % PR)
        if n < N: P = matmul(P, A)
    return out
random.seed(12345)
for pq in (sys.argv[1:] if __name__ == "__main__" else []):
    p, q = map(int, pq.split('/'))
    TS = [random.randrange(2, PR - 1) for _ in range(3)]
    t0 = time.time()
    res = build(p, q, mode='mod', TS=TS)
    nc = res['nc']; ok = True
    for k in range(len(TS)):
        Ay = [[w.vals[d][k][0] for d in range(nc)] for w in res['words']]
        Ai = [[w.vals[d][k][1] for d in range(nc)] for w in res['words']]
        ty, ti = traces(Ay, nc), traces(Ai, nc)
        ok = ok and (ty == ti)
        # sanity: A(y) != A(1/y) entrywise in general (non-trivial test)
        nontriv = Ay != Ai
    print(json.dumps(dict(r=pq, n0=res['n0'], L=res['L'], P=res['P'], cells=nc, charpoly_sym=ok, nontrivial=nontriv, secs=round(time.time() - t0, 1))), flush=True)
