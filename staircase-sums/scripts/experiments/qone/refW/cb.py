"""Prop CB algebra check (own code): Pic Y = Z S + Z F + sum Z E_i, S^2=-a, S.F=1, F^2=0, E_i^2=-1;
K = -2S-(a+2)F+sum E_i;  w = 2S + kF - sum beta_i E_i, beta in {0,1,2}.
(i) w^2 = 4p and -K.w = 2p+2 force n1 = 4 and k = p+1+a+n2 (grid search).
(ii-a) fully joint brute force (numpy) of max{chi(A): A.w = L} from the raw formulas
       A.w = (k-2a)x + 2y - sum beta_i e_i, A^2 = -a x^2 + 2xy - sum e_i^2, -K.A = (2-a)x + 2y - sum e_i.
(ii-b) wider ranges: same raw formula, with 2y eliminated: 2chi = 2 - a x^2 + (2-a)x + (x+1)(L-(k-2a)x)
       + sum_{beta=1}(x e - e^2) + sum_{beta=2}(2xe + e - e^2) + sum_{beta=0}(-e^2 - e), parity: sum_{beta=1} e == L-(k-2a)x (2);
       the beta=1 block maximised jointly over a box per parity, the others one coordinate at a time."""
import itertools
import numpy as np
from common import Hp, watchdog
watchdog(2000)
sols = set()
for a in range(0, 8):
    for n1 in range(0, 12):
        for n2 in range(0, 6):
            for p in range(2, 12):
                for k in range(-5, 40):
                    if -4 * a + 4 * k - n1 - 4 * n2 == 4 * p and 2 * k - 2 * a + 4 - n1 - 2 * n2 == 2 * p + 2:
                        sols.add((n1, k - (p + 1 + a + n2)))
print('(i) solutions (n1, k-(p+1+a+n2)):', sols, flush=True)

bad = n = 0
for a in range(0, 3):
    for n2, n0 in ((0, 0), (1, 0), (0, 1), (2, 0)):
        betas = np.array([1] * 4 + [2] * n2 + [0] * n0)
        for p in range(2, 5):
            k = p + 1 + a + n2
            for L in range(0, 4 * p + 2):
                best = None
                for x in range(-2, L // p + 3):
                    R = np.arange(min(-2, x // 2 - 2), max(2, x + 3))
                    G = np.meshgrid(*([R] * len(betas)), indexing='ij')
                    E = np.stack([g.ravel() for g in G], axis=1)
                    r = L - (k - 2 * a) * x + E @ betas
                    ok = (r % 2 == 0)
                    y = r // 2
                    v = 2 + (-a * x * x + 2 * x * y - (E * E).sum(1)) + ((2 - a) * x + 2 * y - E.sum(1))
                    v = np.where(ok, v, -10 ** 9).max()
                    best = v if best is None else max(best, v)
                n += 1
                if best // 2 != Hp(p, L):
                    bad += 1; print('joint mismatch', a, n2, n0, p, L, best // 2, Hp(p, L))
print('(ii-a) joint brute force (a<=2, (n2,n0) in {00,10,01,20}, p<=4): %d cases, %d mismatches' % (n, bad), flush=True)

bad = n = 0
M1 = {}
for x in range(-4, 40):
    R = range(min(-2, x // 2 - 3), max(2, x // 2 + 4))
    for es in itertools.product(R, repeat=4):
        key = (x, sum(es) % 2)
        v = sum(x * e - e * e for e in es)
        if M1.get(key, -10 ** 9) < v: M1[key] = v
for a in range(0, 7):
    for n2 in range(0, 5):
        for n0 in range(0, 3):
            for p in range(2, 10):
                k = p + 1 + a + n2
                for L in range(0, 4 * p + 3):
                    best = None
                    for x in range(-3, L // p + 4):
                        m2 = max(2 * x * e + e - e * e for e in range(-abs(x) - 4, abs(x) + 6))
                        m0 = max(-e * e - e for e in range(-4, 5))
                        par = (L - (k - 2 * a) * x) % 2
                        v = 2 - a * x * x + (2 - a) * x + (x + 1) * (L - (k - 2 * a) * x) + M1[(x, par)] + n2 * m2 + n0 * m0
                        best = v if best is None else max(best, v)
                    n += 1
                    if best % 2 or best // 2 != Hp(p, L):
                        bad += 1
                        if bad < 5: print('mismatch', a, n2, n0, p, L, best / 2, Hp(p, L))
print('(ii-b) a<=6, n2<=4, n0<=2, p<=9, 0<=L<=4p+2: %d cases, %d mismatches' % (n, bad))
