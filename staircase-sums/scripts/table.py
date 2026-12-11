"""Certify every r = p/q with 2 <= q <= QMAX, 2 < r <= RMAX, gcd(p,q) = 1, r^2 - 4 not a rational square.
usage: table.py QMAX RMAX TIMECAP OUT.jsonl"""
import sys, json, signal
from math import gcd, isqrt
from certify import certify
class Timeout(Exception): pass
def alarm(*a): raise Timeout()
signal.signal(signal.SIGALRM, alarm)
qmax, rmax, cap, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
todo = [(p, q) for q in range(2, qmax + 1) for p in range(2 * q + 1, rmax * q + 1)
        if gcd(p, q) == 1 and isqrt(p * p - 4 * q * q) ** 2 != p * p - 4 * q * q]
print(len(todo), 'values', flush=True)
with open(out, 'w') as f:
    for p, q in todo:
        signal.alarm(cap)
        try: o = certify(p, q); signal.alarm(0)
        except Timeout: o = {'r': '%d/%d' % (p, q), 'status': 'timeout %ds' % cap}
        f.write(json.dumps(o) + '\n'); f.flush()
        print(o['r'], o['status'], o.get('L'), o.get('lam_plus'), o.get('lam_minus'), o.get('primitive'), flush=True)
