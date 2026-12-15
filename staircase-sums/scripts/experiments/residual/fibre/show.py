import sys, os
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frame import *
def parse(key):
    k = key.strip('()').split(';'); b = int(k[0]); bs = [int(x) for x in k[1].split(',')]
    per = 3 * b - sum(bs); vol = b * b - sum(x * x for x in bs)
    import math
    s, pr = per // 2, vol // 4; disc = math.isqrt(s * s - 4 * pr)
    return b, bs, (s + disc) // 2, (s - disc) // 2
for key in sys.argv[1:]:
    b, bs, p, q = parse(key)
    W, ops, Wr, fib, i1 = frame(b, bs, p, q)
    print(key, '%d/%d' % (p, q), 'moves', len(ops), 'i1 =', i1, 'W =', W)
    for side in (-1, 1):
        cons, worst, info = constraints(b, bs, p, q, side)
        PA, PB, UF, tau, i1, _ = info
        print('  side %+d  U.F = %s mu + %s s ; tail1 = %s s ; best %s' % (side, UF[0], UF[1], tau, worst))
        print('     PA =', [str(x) for x in PA]); print('     PB =', [str(x) for x in PB])
