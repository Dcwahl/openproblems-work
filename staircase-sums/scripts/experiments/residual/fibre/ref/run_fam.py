"""Referee driver 3: Proposition FAM for (p,q) outside the agent's ranges (q in 13..61, M up to ~200).
Checks (exact):
 (1) polygon (0,0),(0,2q),(p-3q,2q),(p+q,q),(p+q,0) has weights (p+2q; p, q^4) [repo ech.convex_weights] and per/vol;
 (2) the Euclidean recursion as an explicit chain of reflections (own code), both parities of M, down to F;
     also the standard reduction of W ends at F;
 (3) E_R = (M+2; M, 1^4 | 2^M, 1) is exceptional (own reduction to an E_j), E_R.W = 0,
     E_R.V(z,lam) = 2(qM+p)lam - (M+z) at sample z in [M, M+1];
 (4) kappa_+ (own F-frame rows) >= 1/(2(qM+p)) > 1/4p, record whether equal; kappa_- = 0.
"""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json, time, random
sys.path.insert(0, _os.path.join(_ROOT, 'scripts'))
from certify import watchdog
watchdog(2500)
from fractions import Fraction as Fr
from math import gcd
sys.path.insert(0, _os.path.join(_ROOT, 'scripts/experiments/conj123'))
from ech import convex_weights, per_vol
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from refcore import *
from kappa import frame_classes, rows, kappa


def Wvec(p, q):
    return [p + 2 * q, p, q, q, q, q] + [int(2 * q * x) for x in wexp(Fr(p, q))]


def recursion_chain(p, q):
    """explicit reflections W(p,q) -> ... -> F, following Prop FAM step 1. Returns True if it lands on F."""
    while True:
        x = Wvec(p, q)
        M, r = divmod(p, q)
        # positions: 1 = p-entry, 2..5 = q's, 6..5+M = (2q)'s, then 2*WE(q,r)
        assert x[6:6 + M] == [2 * q] * M
        twoq = list(range(6, 6 + M))
        # flip pairs of 2q's with the p-entry: reflection in L - E_1 - E_a - E_b
        while len(twoq) >= 2:
            a, b_ = twoq.pop(), twoq.pop()
            x = refl(x, (1, a, b_))
            assert x[a] == 0 and x[b_] == 0
        if twoq:  # M odd: flip (2q, q)
            a = twoq.pop()
            x = refl(x, (1, a, 5))
            assert x[a] == q and x[5] == 0, (x[a], x[5])
            # now the q's are at positions 2,3,4 and a
            qpos = [2, 3, 4, a]
        else:
            qpos = [2, 3, 4, 5]
        assert x[0] == r + 2 * q and x[1] == r, (p, q, x[:2])
        assert sorted(v for v in x[1:] if v) == sorted([v for v in [r, q, q, q, q] if v] + [2 * v for v in WE(q, r)])
        if r == 0:
            # base: (2; 0, 1^4) (q = 1 here)
            assert q == 1
            y = refl(x, tuple(qpos[:3]))
            nz = [v for v in y[1:] if v]
            return y[0] == 1 and nz == [1]
        # reflection on three q entries
        y = refl(x, tuple(qpos[:3]))
        target = Wvec(q, r)
        if not (y[0] == target[0] and sorted(v for v in y[1:] if v) == sorted(v for v in target[1:] if v)):
            return False
        p, q = q, r


def E_R(p, q):
    M, r = divmod(p, q)
    W = Wvec(p, q)
    E = [0] * len(W)
    E[0] = M + 2; E[1] = M
    for i in range(2, 6):
        E[i] = 1
    for i in range(6, 6 + M):
        E[i] = 2
    E[6 + M] = 1
    return E, W


random.seed(7)
pairs = []
for q in [13, 14, 17, 19, 22, 23, 25, 29, 31, 37, 41, 50, 53, 61]:
    cands = [p for p in range(3 * q + 1, 3 * q + 60) if gcd(p, q) == 1][:3]
    cands += [M * q + r for M in (5, 8, 13, 21) for r in [random.randrange(1, q)] if gcd(M * q + r, q) == 1]
    cands += [M * q + r for M in (60, 120, 200) for r in [random.randrange(1, q)] if gcd(M * q + r, q) == 1]
    pairs += [(p, q) for p in cands]
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fam.log'), 'w')
bad = []
neq = []
t0 = time.time()
for (p, q) in pairs:
    M, r = divmod(p, q)
    # (1) polygon
    Vp = [(0, 2 * q), (p - 3 * q, 2 * q), (p + q, q), (p + q, 0)]
    bw = convex_weights(Vp)
    ok1 = bw == (p + 2 * q, [p, q, q, q, q]) and per_vol(Vp) == (2 * (p + q), 4 * p * q)
    # (2) recursion chain and standard reduction
    ok2 = recursion_chain(p, q)
    st, ops, Wr = reduce_nonneg(Wvec(p, q))
    nz = [v for v in Wr[1:] if v]
    ok2b = st == 'reduced' and Wr[0] == 1 and nz == [1]
    # (3) E_R
    E, W = E_R(p, q)
    ok3 = is_exceptional(E) and pair(E, W) == 0
    for z in (Fr(M), Fr(2 * M + 1, 2), Fr(M) + Fr(1, 7), Fr(M + 1)):
        lam = Fr(1, 3 * q)
        w = wexp_trunc(z, len(W) - 5)
        V = [lam * (p + 2 * q), lam * p] + [lam * q] * 4 + w
        V = V + [0] * (len(W) - len(V))
        ok3 = ok3 and pair(E, V[:len(E)]) == 2 * (q * M + p) * lam - (M + z)
    # (4) kappa
    if len(W) <= 400:
        fr = frame_classes(p + 2 * q, [p, q, q, q, q], p, q, check_exc=(len(W) <= 120))
        kR = kappa(rows(p + 2 * q, [p, q, q, q, q], p, q, +1, fr))
        kL = kappa(rows(p + 2 * q, [p, q, q, q, q], p, q, -1, fr))
        sl = Fr(1, 2 * (q * M + p))
        ok4 = kR[0] >= sl > Fr(1, 4 * p) and kL[0] == 0
        eq = kR[0] == sl
        if not eq:
            neq.append((p, q, str(kR[0]), str(sl)))
    else:
        ok4, eq, kR, kL = None, None, (None, None), (None, None)
    line = '(p,q)=(%d,%d) M=%d r=%d N=%d polygon=%s recursion=%s stdreduce=%s E_R=%s kappa_ok=%s kR=%s (=slope E_R: %s) kL=%s' % (
        p, q, M, r, len(W) - 1, ok1, ok2, ok2b, ok3, ok4, kR[0], eq, kL[0])
    print(line, flush=True); out.write(line + '\n'); out.flush()
    if not (ok1 and ok2 and ok2b and ok3 and ok4 is not False):
        bad.append((p, q))
msg = 'pairs %d bad %s neq %s time %.1f' % (len(pairs), bad, neq, time.time() - t0)
print(msg); out.write(msg + '\n')
