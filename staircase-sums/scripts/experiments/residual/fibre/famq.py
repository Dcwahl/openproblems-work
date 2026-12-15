"""Family (p+2q; p, q^4), Omega = (0,2q),(p-3q,2q),(p+q,q),(p+q,0): compare cap_X with H for delta=1 lines."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..'))  # staircase-sums/
import os, sys
R=_os.path.join(_ROOT, 'scripts')
for d in ('experiments/residual','experiments/conj123',''): sys.path.insert(0, os.path.join(R,d))
from certify import watchdog; watchdog(2500)
from lp import dp
from ech import per_vol
from pivq import H, ehr0
from math import gcd
def lines(p,q,maxn=4):
    out=[]
    for n in range(1,maxn+1):
        for d in range(1,3):
            if (p*n-d)%q==0:
                m=(p*n-d)//q
                if m>=0: out.append((m,n,d))
    return out
for (p,q) in [(7,2),(9,2),(11,2),(13,2),(10,3),(11,3),(13,3),(14,3),(13,4),(15,4),(16,5),(17,5)]:
    if gcd(p,q)!=1 or p<3*q: continue
    V=[(0,2*q),(p-3*q,2*q),(p+q,q),(p+q,0)]
    if V[1]==V[0]: V=V[1:]
    per,vol=per_vol(V); assert (per,vol)==(2*(p+q),4*p*q),(p,q,per,vol)
    T=min(3*vol+200, 900)
    cap=dp(V,T)
    for (m,n,d) in lines(p,q):
        h=[H(p,q,m,n,t) for t in range(T+1)]
        diff=[h[t]-int(cap[t]) for t in range(T+1)]
        print((p,q),'line (%d+%dz)/%d delta=%d'%(m,n,2*(q*m+p*n),d),'min(H-cap)=%d'%min(diff),
              'viol',[t for t in range(T+1) if diff[t]<0][:6],'eq-frac %.3f'%(sum(1 for x in diff if x==0)/(T+1)), flush=True)
    e=[ehr0(p,q,t)-int(cap[t]) for t in range(T+1)]
    print('   (6.3) min(ehr0-cap)=%d'%min(e), flush=True)
