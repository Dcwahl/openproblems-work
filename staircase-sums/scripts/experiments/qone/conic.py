"""Proposition CB (conic bundles), brute-force check (vectorised).
Pic(Y) = Z S + Z F + sum Z E_i,  S^2 = -a, S.F = 1, F^2 = 0, E_i^2 = -1, others 0;  K = -2S - (a+2)F + sum E_i.
w = 2S + kF - sum beta_i E_i with beta_i in {0,1,2}.  Claim: if w^2 = 4p and -K.w = 2p+2 then
#{beta_i = 1} = 4, k = p+1+a+#{beta_i=2}, and  max{chi(A) : A in Pic(Y), A.w = L} = H_p(L) for all L >= 0.
A = xS + yF - sum e_i E_i:  A.w = (k-2a)x + 2y - sum beta_i e_i,
chi(A) = 1 + (A^2 - K.A)/2 with A^2 = -a x^2 + 2xy - sum e_i^2,  -K.A = (2-a)x + 2y - sum e_i.
Brute force over a box; flags a maximiser on the box boundary."""
import os, sys, time
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'residual'))
from certify import watchdog
watchdog(2000)
import numpy as np
from capformula import H

t0 = time.time()
bad = n = 0
for a in range(0, 4):
    for n2 in range(0, 3):
        for n0 in range(0, 2):
            betas = np.array([1] * 4 + [2] * n2 + [0] * n0)
            m = len(betas)
            for p in range(2, 6):
                k = p + 1 + a + n2
                # invariants
                w2 = -4 * a + 4 * k - int((betas ** 2).sum())
                Kw = (-2) * (-2 * a + k) + (-(a + 2)) * 2 + int(betas.sum())   # K.w with K=-2S-(a+2)F+sum E
                assert w2 == 4 * p and -Kw == 2 * p + 2, (a, n2, n0, p)
                for L in range(0, 4 * p + 2):
                    best, arg = None, None
                    xs = range(-3, L // p + 4)
                    for x in xs:
                        from itertools import product
                        r1 = np.arange(-3, x + 5)
                        G = np.meshgrid(*([r1] * 4), indexing='ij')
                        E1 = np.stack([g.ravel() for g in G], axis=1)        # the four beta=1 coordinates
                        s1, q1 = E1.sum(axis=1), (E1 ** 2).sum(axis=1)
                        for e2 in product(range(x - 3, x + 5), repeat=n2):
                            for e0 in product(range(-1, 1), repeat=n0):
                                r = L - (k - 2 * a) * x + s1 + 2 * sum(e2)
                                y = r // 2
                                A2 = -a * x * x + 2 * x * y - q1 - sum(v * v for v in e2) - sum(v * v for v in e0)
                                mKA = (2 - a) * x + 2 * y - s1 - sum(e2) - sum(e0)
                                chi = np.where(r % 2 == 0, 1 + (A2 + mKA) // 2, -10 ** 9)
                                i = int(np.argmax(chi))
                                if best is None or chi[i] > best:
                                    best, arg = int(chi[i]), (x, list(E1[i]), list(e2))
                    n += 1
                    x, e1, e2 = arg
                    interior = (xs.start < x < xs.stop - 1) and all(-3 < ei < x + 4 for ei in e1) and all(x - 3 < ei < x + 4 for ei in e2)
                    if best != H(p, L) or not interior:
                        bad += 1
                        print('  mismatch a=%d n2=%d n0=%d p=%d L=%d: %s vs H=%d, arg %s' % (a, n2, n0, p, L, best, H(p, L), arg))
print('conic-bundle classes: max chi on level L == H_p(L): %d cases (a=0..3, n2=0..2, n0=0..1, p=2..5, 0<=L<=4p+1): %s [%.1fs]'
      % (n, 'OK' if bad == 0 else 'FAIL %d' % bad, time.time() - t0))
