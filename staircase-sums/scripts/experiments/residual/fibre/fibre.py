"""Test: (6.3) for a residual class  <=>  W = (b; b_i, 2q*w(p/q)) Cremona-reduces to (1;1,0,...)."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json, bisect
from fractions import Fraction as Fr
R=_os.path.join(_ROOT, 'scripts/experiments/residual'); sys.path.insert(0,R)
from cremona import wexp
def reduce_int(d, ns):
    """Cremona reduce integer vector; return (status, d, sorted desc entries)."""
    v = sorted(x for x in ns if x != 0)
    if any(x < 0 for x in v): return 'neg', d, v[::-1]
    while len(v) >= 3:
        n1, n2, n3 = v[-1], v[-2], v[-3]
        de = d - n1 - n2 - n3
        if de >= 0: break
        d += de; del v[-3:]
        for x in (n1 + de, n2 + de, n3 + de):
            if x < 0: return 'neg', d, v[::-1]
            if x: bisect.insort(v, x)
    return 'red', d, v[::-1]
from collections import Counter
cnt=Counter(); bad=[]
files=[os.path.join(R,'..','..','..','results','residual',f) for f in ('census20.jsonl','census26.jsonl')]+[_os.path.join(_ROOT, 'results/residual/census32.jsonl')]
C={}
for f in ('classes26.json',): C.update(json.load(open(os.path.join(R,f))))
C.update(json.load(open(_os.path.join(_ROOT, 'scripts/experiments/residual/classes32.json'))))
for f in files:
    for l in open(f):
        r=json.loads(l); d=C[r['key']]; p,q=d['p'],d['q']
        W=[x for x in d['bs']]+[int(2*q*w) for w in wexp(Fr(p,q))]
        assert all(2*q*w==int(2*q*w) for w in wexp(Fr(p,q)))
        assert d['b']**2-sum(x*x for x in W)==0 and 3*d['b']-sum(W)==2, r['key']
        st, dd, v = reduce_int(d['b'], W)
        fib = (st=='red' and dd==1 and v==[1])
        passes = r['status']!='fails63'
        cnt[(passes, fib, st if not fib else 'fibre')]+=1
        if passes!=fib: bad.append((r['key'],r['status'],st,dd,v[:6]))
print(cnt); print(bad[:20])
