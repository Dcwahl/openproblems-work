"""Certify single values of r, appending JSON lines.  usage: one.py OUT.jsonl p/q [p/q ...]"""
import sys, json
from certify import certify
out = sys.argv[1]
for pq in sys.argv[2:]:
    p, q = map(int, pq.split('/')); o = certify(p, q, maxlev=20000)
    with open(out, 'a') as f: f.write(json.dumps(o) + '\n')
    print(o['r'], o['status'], o.get('L'), o.get('lam_plus'), o.get('lam_minus'), flush=True)
