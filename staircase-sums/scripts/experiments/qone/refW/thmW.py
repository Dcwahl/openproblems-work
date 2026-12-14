"""Theorem W re-check outside the agent's range: cap_{W(p,j)}(t) via Prop. G1 (own exact knapsack) == H_p(t),
p = 13..16, j = 0..3, 0 <= t <= 3*4p+3.  Also: Lemma 1 (argmax k = floor(L/2p)) and Lemma 2 closed form vs a direct
unconstrained maximisation over (k, f, e) for small cases, and the hand proof's sublemma
'orthant points of negative level have Q <= 0' on a box (p=2..5, j=0..2)."""
import time, itertools
from fractions import Fraction as Fr
from common import *
watchdog(2000)
t0 = time.time()
bad = 0; n = 0
for p in range(13, 17):
    for j in range(0, 4):
        b, bs = p + j + 2, [p + j] + [2] * j + [1] * 4
        assert 3 * b - sum(bs) == 2 * p + 2 and b * b - sum(x * x for x in bs) == 4 * p
        T = 12 * p + 3
        cap = capG1(b, bs, T)
        for t in range(T + 1):
            n += 1
            if cap[t] != Hp(p, t):
                bad += 1
                if bad < 10: print('  MISMATCH p=%d j=%d t=%d cap=%d H=%d' % (p, j, t, cap[t], Hp(p, t)))
        print('p=%d j=%d: cap == H_p on [0,%d]: %s  [%.1fs]' % (p, j, T, all(cap[t] == Hp(p, t) for t in range(T + 1)), time.time() - t0), flush=True)
print('Theorem W (G1 knapsack) p=13..16, j=0..3: %d values, %d mismatches' % (n, bad))

# Lemma 1: 2(1 + max_k Phi_L(k)) == 2 H_p(L), argmax at M = floor(L/2p), k window incl. negative k (integers only)
bad = 0
for p in range(2, 41):
    for L in range(0, 30 * p):
        best = None; arg = None
        for k in range(-5, L // p + 6):
            v = (k + 1) * (L - p * k) + k - (0 if (k % 2 == 0 and L % 2 == 0) else 1)
            if best is None or v > best:
                best, arg = v, k
        M = L // (2 * p)
        vM = (M + 1) * (L - p * M) + M - (0 if (M % 2 == 0 and L % 2 == 0) else 1)
        if 2 + best != 2 * Hp(p, L) or vM != best:
            bad += 1
print('Lemma 1 (p=2..40, 0<=L<30p): mismatches', bad, flush=True)

# Lemma 2: unconstrained max of Q at level L on a box, p=2..3, j=0..1
bad = 0; cnt = 0
for p in range(2, 4):
    for j in range(0, 2):
        b, bs = p + j + 2, [p + j] + [2] * j + [1] * 4
        best = {}
        for e0 in range(-3, 9):
            for f in itertools.product(range(-3, 8), repeat=j):
                for e in itertools.product(range(-2, 6), repeat=4):
                    s = (p + j) * e0 + 2 * sum(f) + sum(e)
                    tq = sum(x * (x + 1) // 2 for x in (e0,) + f + e)
                    for D in range(-2, 12):
                        L = b * D - s
                        if 0 <= L < 4 * p + 4:
                            q = (D + 1) * (D + 2) // 2 - tq
                            if best.get(L, -10 ** 9) < q:
                                best[L] = q
        for L in range(0, 4 * p + 4):
            cnt += 1
            if best[L] != Hp(p, L):
                bad += 1; print('  Lemma2 box mismatch', p, j, L, best[L], Hp(p, L))
print('Lemma 2 box brute force (p=2..3, j=0..1, 0<=L<4p+4): %d cases, %d mismatches' % (cnt, bad), flush=True)

# negative-level orthant points: Q <= 0 (hand proof: k=D-e0<0 gives Tri(D)-tau(e0)<=0; k>=0 gives Q<1+k/2-pk(k+1)/2)
bad = 0; cnt = 0
for p in range(2, 5):
    for j in range(0, 2):
        b, bs = p + j + 2, [p + j] + [2] * j + [1] * 4
        for D in range(0, 9):
            for e0 in range(0, 10):
                for f in itertools.product(range(0, 8), repeat=j):
                    for e in itertools.product(range(0, 6), repeat=4):
                        L = b * D - (p + j) * e0 - 2 * sum(f) - sum(e)
                        if L < 0:
                            cnt += 1
                            q = (D + 1) * (D + 2) // 2 - sum(x * (x + 1) // 2 for x in (e0,) + f + e)
                            if q > 0: bad += 1
print('negative-level orthant points with Q > 0: %d of %d' % (bad, cnt))
print('[%.1fs]' % (time.time() - t0))
