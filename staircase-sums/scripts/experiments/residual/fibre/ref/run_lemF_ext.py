"""Referee: Lemma F vs exact capacities outside the census (per 34 and 38): reduction 'neg' <=> some c_k(X) < c_k(E(2q,2p))."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json, random
sys.path.insert(0, _os.path.join(_ROOT, 'scripts'))
from certify import watchdog
watchdog(2500)
sys.path.insert(0, _os.path.join(_ROOT, 'scripts/experiments/residual'))
import lp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kappa import frame_classes
EXT = _os.environ.get('FIBRE_EXT', 'ext')  # classes34..42.json from ../classes_ext.py (not in the repo: 18 MB)
random.seed(5)
def ehr0(p, q, t):
    return sum((t - 2*p*n)//(2*q) + 1 for n in range(t//(2*p) + 1))
for per in (34, 38):
    d = json.load(open(_os.path.join(EXT, 'classes%d.json' % per)))
    st = {k: frame_classes(v['b'], v['bs'], v['p'], v['q'], check_exc=False)['status'] for k, v in d.items() if v['q'] >= 2}
    for status in ('neg', 'F'):
        ks = random.sample(sorted(k for k in st if st[k] == status), 6)
        for k in ks:
            v = d[k]; p, q = v['p'], v['q']
            T = 300
            best = lp.dp(v['Vs'][0], T)
            viol = next((t for t in range(T + 1) if int(best[t]) > ehr0(p, q, t)), None)
            print(per, status, k, 'a0=%d/%d' % (p, q), 'first t with cap_X(t) > cap_E(2q,2p)(t):', viol, flush=True)
