"""General (alpha, t): S(n) = sum_{k<=n} ({k alpha} - {k alpha - k t}) with t NOT the trace of alpha. Often one-sided."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # scripts/
import json, signal
from fractions import Fraction as Fr
import renorm
from certify import certify, watchdog
watchdog(3000)
class TO(Exception): pass
def al(*a): raise TO()
signal.signal(signal.SIGALRM, al)
cases = []
# (D, u, v): alpha = u + v sqrt D
alphas = {'golden': (5, Fr(-1, 2), Fr(1, 2)), 'sqrt2-1': (2, -1, 1), 'sqrt3-1': (3, -1, 1), '(sqrt13-3)/2': (13, Fr(-3, 2), Fr(1, 2)),
          'sqrt7-2': (7, -2, 1), '(sqrt5-1)/4': (5, Fr(-1, 4), Fr(1, 4))}
ts = [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (1, 6), (5, 6), (3, 7)]
for name, g in alphas.items():
    for p, q in ts:
        renorm.GEN = g; signal.alarm(120)
        try:
            c = certify(p, q); signal.alarm(0)
            print(name, '%d/%d' % (p, q), c['status'], 'lam+', c['lam_plus'], 'lam-', c['lam_minus'], 'L', c['L'], flush=True)
        except TO: print(name, '%d/%d' % (p, q), 'timeout', flush=True)
        except Exception as e: signal.alarm(0); print(name, '%d/%d' % (p, q), 'error', repr(e)[:100], flush=True)
