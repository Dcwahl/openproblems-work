from fractions import Fraction as Fr
from pivot_test import ehr_int
from pivq import H
for (p,q,mp,np_) in [(3,2,3,2),(5,2,5,2),(5,3,5,3),(7,2,7,2),(4,3,4,3)]:
    d=np_*p-mp*q; assert d==0
    worst={}
    for e in [10,100,1000,10**4]:
        s=Fr(1,e); z=Fr(p,q)+s; bad=[t for t in range(0,3000) if ehr_int(p,q,mp,np_,t,z.numerator,z.denominator)<H(p,q,mp,np_,t)]
        worst[e]=(len(bad),bad[:3])
    print((p,q,mp,np_),'delta=0: #t<3000 with ehr_z<H at s=1/e:',worst)
