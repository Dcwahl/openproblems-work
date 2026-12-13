import os, sys, signal; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # scripts/
from fractions import Fraction as Fr
import renorm
from mean_drift import drift
from certify import certify, watchdog
watchdog(3000)
class TO(Exception): pass
def al(*a): raise TO()
signal.signal(signal.SIGALRM, al)
alphas = {'golden': (5, Fr(-1, 2), Fr(1, 2)), 'sqrt2-1': (2, -1, 1), 'sqrt3-1': (3, -1, 1), '(sqrt13-3)/2': (13, Fr(-3, 2), Fr(1, 2)), 'sqrt7-2': (7, -2, 1)}
print('--- generic (alpha, t), t not the trace')
for name, g in alphas.items():
    for p, q in [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (2, 5)]:
        renorm.GEN = g; signal.alarm(60)
        try:
            c = certify(p, q); mu = drift(p, q); signal.alarm(0)
            print('%-13s t=%d/%d lam+ %-5s lam- %-5s mu %+.4f' % (name, p, q, c['lam_plus'], c['lam_minus'], mu), flush=True)
        except TO: print(name, p, q, 'timeout')
print('--- Galois pairs C_alpha + C_conj(alpha), alpha = u + v sqrt D, t = 2u')
for D in (2, 3, 5, 7, 13):
    for u in (Fr(1, 4), Fr(1, 6), Fr(1, 3), Fr(3, 8)):
        for v in (Fr(1), Fr(1, 2), Fr(2, 3)):
            t = (2 * u) % 1; renorm.GEN = (D, u, v); signal.alarm(60)
            try:
                c = certify(t.numerator, t.denominator); mu = drift(t.numerator, t.denominator); signal.alarm(0)
                print('D=%d alpha=%s+%s*sqrtD norm=%s lam+ %s lam- %s mu %+.2e' % (D, u, v, u * u - v * v * D, c['lam_plus'], c['lam_minus'], mu), flush=True)
            except TO: print(D, u, v, 'timeout')
            except Exception as e: signal.alarm(0); print(D, u, v, 'error', repr(e)[:80])
