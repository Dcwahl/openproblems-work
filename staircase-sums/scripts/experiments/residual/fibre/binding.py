"""Print the binding F-frame classes pulled back to the original frame, E = Phi^{-1}(E_i) or Phi^{-1}(F-E_i)."""
import os, sys, json
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frame import *
def inv(ops, x):
    for (i, j, k) in reversed(ops): x = cremona(x, i, j, k)
    return x
def pull(b, bs, p, q, side):
    cons, worst, info = constraints(b, bs, p, q, side)
    PA, PB, UF, tau, i1, ops = info
    N = len(PA) - 1
    out = []
    best = worst[0]
    for (nm, cm, cs) in cons:
        if cm > 0 and -Fr(cs) / cm == best:
            if nm == 'F-Etail': out.append((nm, None)); continue
            i = int(nm.split('E')[-1])
            e = [0] * (N + 1); e[i] = -1          # E_i = (0; ..., -1 at i, ...)  [pairing x.E_i = x_i]
            if nm.startswith('F-'):
                e = [1] + [0] * N; e[i1] = 1; e[i] = 1   # F - E_i = (1; 1 at i1, 1 at i)
            out.append((nm, inv(ops, e)))
    return best, out
if __name__ == '__main__':
    for key in sys.argv[1:]:
        k = key.strip('()').split(';'); b = int(k[0]); bs = [int(x) for x in k[1].split(',')]
        per = 3 * b - sum(bs); vol = b * b - sum(x * x for x in bs)
        # p, q from per = 2(p+q), vol = 4pq
        s, pr = per // 2, vol // 4
        import math
        disc = math.isqrt(s * s - 4 * pr); p, q = (s + disc) // 2, (s - disc) // 2
        print(key, 'a0 = %d/%d' % (p, q), 'w(a0)*2q =', [int(2*q*x) for x in wexp(Fr(p, q))])
        for side in (-1, 1):
            best, out = pull(b, bs, p, q, side)
            print('  side', side, 'slope', best)
            for nm, e in out: print('     ', nm, e if e is None else '(%d; %s | %s)' % (-e[0] if False else e[0], ','.join(str(x) for x in e[1:1+len(bs)]), ','.join(str(x) for x in e[1+len(bs):])))
