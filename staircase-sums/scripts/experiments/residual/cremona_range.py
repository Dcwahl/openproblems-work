import random, sys
from fractions import Fraction as Fr
import range_scan as rs
from pivq import H
from cremona import lamK, packs, wexp
from ech import ech_convex
# sweep must reproduce the lemma threshold 423/119 (t=141) when capt := H
w=min((z,t) for t in range(182) for z in [rs.first_bad(7,2,3,1,t,Fr(4),H(7,2,3,1,t))] if z is not None)
print('sweep with capt=H: first bad', w)
random.seed(11)
for name,b,bs,p,q,mp,np_,e1 in [('(11;7,2,2,2,2)',11,[7,2,2,2,2],7,2,3,1,Fr(1,2)),('(13;9,2,2,2,2)',13,[9,2,2,2,2],9,2,4,1,Fr(1,2)),
    ('(15;11,2,2,2,2)',15,[11,2,2,2,2],11,2,5,1,Fr(1,2)),('(17;13,4,2,2,2,2)',17,[13,4,2,2,2,2],11,2,5,1,Fr(1,2)),('(16;10,3,3,3,3)',16,[10,3,3,3,3],10,3,3,1,Fr(2,3))]:
    c=ech_convex(b,bs,1200,slack=12); a0=Fr(p,q); cc=2*(q*mp+p*np_); ok=on=0; N=30
    for i in range(N):
        z=a0+e1*Fr(random.randint(1,10**5),10**5)
        lam,k=lamK(z,c); g,_=packs(lam*b,[lam*x for x in bs]+wexp(z)); ok+=g; on+= (lam==(mp+np_*z)/cc)
    print(name,'Cremona over whole (a0,a0+eps1]: packs %d/%d, lam_K on line %d/%d'%(ok,N,on,N))
