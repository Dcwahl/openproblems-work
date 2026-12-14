"""(11;7,2,2,2,2): brute-force checks of Lemma 1 (limit), Lemma 2 (both ranges), exact lemma threshold,"""
"""both representatives, K=3000 corroboration, slack profile, exact z-range for t < 182."""
print('== part 1: limit identity, Lemma 2 (iii) s<=1/24, Lemma 2 (ii) t>=182, failures of the bare lemma for t<182 ==')
import random, sys
from fractions import Fraction as Fr
from pivq import *
p,q,mp,np_=7,2,3,1
c=2*(q*mp+p*np_); print('c',c)
a0=Fr(p,q)
# 1. H = limit: ehr at z=a0+1e-9 equals H
bad=[t for t in range(0,800) if ehr_z(p,q,mp,np_,t,a0+Fr(1,10**9))!=H(p,q,mp,np_,t)]
print('limit mismatches t<800:',bad[:10])
# 2. lemma for small s: s in (0,1/24]
random.seed(1); fails=[]
for t in range(0,600):
    for _ in range(6):
        s=Fr(random.randint(1,10**6),24*10**6)
        if ehr_z(p,q,mp,np_,t,a0+s)<H(p,q,mp,np_,t): fails.append((t,s))
print('small-s fails',fails[:5],len(fails))
# 3. large t >= 182, any s
fails=[]
for t in range(182,700,3):
    for s in [Fr(1,7),Fr(1,3),Fr(1,2),Fr(1),Fr(3,2),Fr(5),Fr(17,3),Fr(40)]+[Fr(random.randint(1,10**5),10**4) for _ in range(5)]:
        if ehr_z(p,q,mp,np_,t,a0+s)<H(p,q,mp,np_,t): fails.append((t,s))
print('t>=182 fails',fails[:5],len(fails))
# 4. t<182: exact min over z in (a0, a0+K]
for K in [Fr(1,2),Fr(1),Fr(4)]:
    worst=[]
    for t in range(0,182):
        mn,zb=min_over_z(p,q,mp,np_,t,a0,a0+K)
        h=H(p,q,mp,np_,t)
        if mn<h: worst.append((t,mn-h,zb))
    print('K',K,'t<182 failures',len(worst),worst[:8])
print('== part 2: exact threshold of the bare lemma ==')
import range_scan as _rs
_w = min((z, t) for t in range(182) for z in [_rs.first_bad(7, 2, 3, 1, t, Fr(4), H(7, 2, 3, 1, t))] if z is not None)
print('smallest z in (7/2,4] with ehr_z(t) < H(t) for some t < 182:', _w[0], float(_w[0]), 't =', _w[1])
print('== part 3 ==')
import json, os, sys
from fractions import Fraction as Fr
import numpy as np
from certq import certify, R
from lp import dp
from ech import ech_convex, cap_from_seq
from pivq import *
sys.path.insert(0,R)
from certify import watchdog; watchdog(2000)
C=json.load(open(os.path.join(R,'experiments','residual','classes26.json')))
d=C['(11;7,2,2,2,2)']; print(d['Vs'])
for V in d['Vs']:
    r=certify([tuple(v) for v in V],11,[7,2,2,2,2],7,2,3,1,10); print(V, {k:r[k] for k in ('x0','L','minslack','agree','R','Lt','B')})
p,q,mp,np_=7,2,3,1; a0=Fr(7,2)
# corroboration with K=3000 (2.7) beyond TD
c3=ech_convex(11,[7,2,2,2,2],3000,slack=12); Tm=int(c3[-1])-1; cap3=cap_from_seq(c3,Tm)
print('K=3000: t<=%d, (L) viol:'%Tm, [t for t in range(Tm+1) if cap3[t]>H(p,q,mp,np_,t)][:5])
print('c_k for k<=12:', list(c3[:13]))
per=[(cap3[t]-S(p,q,t))-(cap3[t+56]-S(p,q,t+56)) for t in range(118,Tm+1-56)]
print('cap-S 56-periodic on [118,%d]:'%Tm, all(x==0 for x in per))
# slack profile: H - cap by parity, t <= 359
cap=np.asarray(dp([tuple(v) for v in d['Vs'][0]],400))
sl=[H(p,q,mp,np_,t)-int(cap[t]) for t in range(401)]
print('zero slack, even t:', [t for t in range(0,401,2) if sl[t]==0])
print('zero slack, odd t:', [t for t in range(1,401,2) if sl[t]==0][:40], '...')
print('min slack even t in [200,400]:', min(sl[t] for t in range(200,401,2)))
# maximal z-range: for t<182 need cap(t) <= ehr_z(t)
def first_fail(t, zhi, target):
    bps=breakpoints(p,q,mp,np_,t,a0,zhi); pts=[a0]+bps+[zhi]
    for a,b in zip(pts,pts[1:]):
        if b<=a: continue
        if ehr_z(p,q,mp,np_,t,(a+b)/2)<target: return a
        if ehr_z(p,q,mp,np_,t,b)<target: return b
    return None
res=sorted((z,t) for t in range(182) for z in [first_fail(t,Fr(4),int(cap[t]))] if z is not None)
print('first z where cap_X(t) > ehr_z(t) for some t<182 (z<=4):', [(str(z),float(z),t) for z,t in res[:4]])
