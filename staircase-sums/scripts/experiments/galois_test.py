"""S = C_alpha + C_conj(alpha) for quadratic alpha = u + v sqrt D with trace t = 2u a non-integer rational, any norm.
Here S(n) = sum({k alpha} - {k alpha - k t}), so the engine's (alpha, t) = (alpha, 2u mod 1)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # scripts/
import signal
from fractions import Fraction as Fr
import renorm
from certify import certify, watchdog
watchdog(3000)
class TO(Exception): pass
def al(*a): raise TO()
signal.signal(signal.SIGALRM, al)
cases = []
for D in (2, 3, 5, 6, 7, 13):
    for u in (Fr(1, 4), Fr(1, 6), Fr(1, 3), Fr(1, 10), Fr(3, 8)):
        for v in (Fr(1), Fr(1, 2), Fr(1, 3), Fr(2, 3)):
            cases.append((D, u, v))
for D, u, v in cases:
    t = (2 * u) % 1; p, q = t.numerator, t.denominator
    norm = u * u - v * v * D
    renorm.GEN = (D, u, v); signal.alarm(90)
    try:
        c = certify(p, q); signal.alarm(0)
        sym = 'SYM' if Fr(c['lam_plus']) == -Fr(c['lam_minus']) else 'ASYM'
        print('D=%d alpha=%s+%s*sqrtD t=%s norm=%s: lam+ %s lam- %s %s L=%d' % (D, u, v, t, norm, c['lam_plus'], c['lam_minus'], sym, c['L']), flush=True)
    except TO: print('D=%d alpha=%s+%s*sqrtD t=%s timeout' % (D, u, v, t), flush=True)
    except Exception as e: signal.alarm(0); print('D=%d alpha=%s+%s*sqrtD error %r' % (D, u, v, e), flush=True)
