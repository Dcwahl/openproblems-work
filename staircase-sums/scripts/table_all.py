"""Certify every r = p/q in lowest terms, 2 <= q <= QMAX, 2 < r <= RMAX, r^2 - 4 not a rational square.
usage: table_all.py QMAX RMAX CAP OUT.jsonl   (results/table_q12_r10_all.jsonl: table_all.py 12 10 120)"""
import sys, json, signal
from math import gcd, isqrt
from certify import certify, watchdog
watchdog(3000)
class TO(Exception): pass
def al(*a): raise TO()
signal.signal(signal.SIGALRM, al)
qmax, rmax, cap, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
todo = [(p, q) for q in range(2, qmax + 1) for p in range(2 * q + 1, rmax * q + 1)
        if gcd(p, q) == 1 and isqrt(p * p - 4 * q * q) ** 2 != p * p - 4 * q * q]
print(len(todo), 'values', flush=True)
for p, q in todo:
    signal.alarm(cap)
    try: o = certify(p, q); signal.alarm(0)
    except TO: o = {'r': '%d/%d' % (p, q), 'status': 'timeout %ds' % cap}
    except Exception as e: signal.alarm(0); o = {'r': '%d/%d' % (p, q), 'status': 'error %r' % (e,)}
    with open(out, 'a') as f: f.write(json.dumps(o) + '\n')
    print(o['r'], o['status'], o.get('lam_plus'), o.get('lam_minus'), flush=True)
