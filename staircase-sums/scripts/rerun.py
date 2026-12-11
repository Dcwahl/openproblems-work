"""Re-certify a list of r with a per-value time cap.  usage: rerun.py CAP OUT.jsonl p/q [p/q ...]"""
import sys, json, signal
from certify import certify
class Timeout(Exception): pass
def alarm(*a): raise Timeout()
signal.signal(signal.SIGALRM, alarm)
cap, out = int(sys.argv[1]), sys.argv[2]
for pq in sys.argv[3:]:
    p, q = map(int, pq.split('/')); signal.alarm(cap)
    try: o = certify(p, q); signal.alarm(0)
    except Timeout: o = {'r': pq, 'status': 'timeout %ds' % cap}
    with open(out, 'a') as f: f.write(json.dumps(o) + '\n')
    print(o['r'], o['status'], flush=True)
