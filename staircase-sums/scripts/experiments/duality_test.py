"""Galois-duality test: tau(x) = -conj(x).  For rotation delta with tau(delta) = delta mod 1 and a jump configuration
{(x_i, w_i)}, compare lambda+- of the walk from 0 for F and for F^tau (jumps w_i at tau(x_i))."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # scripts/
import random, signal
from fractions import Fraction as Fr
import renorm
from qd import QD
from certify import certify, watchdog
watchdog(3000)
class TO(Exception): pass
def al(*a): raise TO()
signal.signal(signal.SIGALRM, al)
random.seed(1)
tau = lambda x: QD(-x.a, x.b)
def lam(D, delta, jumps):
    renorm.GEN2 = (D, delta, jumps); c = certify(2, 1) if False else certify(0, 1)
    return c['lam_plus'], c['lam_minus'], c['L']
n = 0
for trial in range(400):
    D = random.choice([2, 3, 5, 6, 7, 13, 17])
    QD.D = D
    delta = QD(Fr(random.randint(0, 3), 2), Fr(random.choice([1, -1]), 2) * random.choice([1, 1, 2]))
    if delta.frac() == QD(0): continue
    k = random.choice([1, 1, 2])          # number of +1/-1 pairs
    jumps = []
    for _ in range(k):                     # a +1 jump and a -1 jump a rational distance apart (keeps F rational-valued)
        x = QD(Fr(random.randint(0, 11), random.choice([2, 3, 4, 5, 6])), Fr(random.choice([-3, -2, -1, 1, 2, 3]), random.choice([1, 2, 3, 4])))
        rho = Fr(random.randint(1, 11), 12)
        jumps.append((x, 1)); jumps.append((x + QD(rho), -1))
    xs = [x.frac() for x, _ in jumps] + [tau(x).frac() for x, _ in jumps]
    keys = [x.key() for x in xs]
    if len(set(keys)) < len(keys) or any(x == QD(0) for x in xs): continue
    # avoid jump points on the orbit of 0 (x - m delta rational-integer): require b-part not a multiple of delta's b-part
    if any((x.b / delta.frac().b).denominator == 1 for x in xs): continue
    jt = [(tau(x), w) for x, w in jumps]
    signal.alarm(60)
    try:
        a = lam(D, delta, jumps); b = lam(D, delta, jt); signal.alarm(0)
    except TO: print('timeout'); continue
    except Exception as e: signal.alarm(0); print('error', repr(e)[:80]); continue
    n += 1
    flag = 'SAME' if a[:2] == b[:2] else 'DIFF'
    print('D=%d delta=%s jumps=%s | F: %s %s | F^tau: %s %s | %s' % (D, delta, [(str(x), w) for x, w in jumps], a[0], a[1], b[0], b[1], flag), flush=True)
    if n >= 80: break
