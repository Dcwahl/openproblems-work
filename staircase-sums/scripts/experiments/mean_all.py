import os, sys, json, signal; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # scripts/
HERE = os.path.dirname(os.path.abspath(__file__))
from mean_drift import drift
from certify import watchdog
watchdog(3000)
class TO(Exception): pass
def al(*a): raise TO()
signal.signal(signal.SIGALRM, al)
rows = [json.loads(l) for l in open(os.path.join(HERE, '..', '..', 'results', 'table_q12_r10_all.jsonl'))]
worst = 0; n = 0
for o in rows:
    p, q = map(int, o['r'].split('/')); signal.alarm(120)
    try: mu = drift(p, q); signal.alarm(0)
    except TO: print(o['r'], 'timeout', flush=True); continue
    from fractions import Fraction as Fq; rel = abs(mu) / float(Fq(o['lam_plus'])); worst = max(worst, rel); n += 1
    print(o['r'], 'mu %.2e' % mu, 'mu/lam+ %.1e' % rel, flush=True)
print('done', n, 'worst |mu|/lam+', worst)
