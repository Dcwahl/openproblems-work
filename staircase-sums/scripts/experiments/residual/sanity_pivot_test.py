from fractions import Fraction as Fr
import time
from pivot_test import ehr_int
from pivq import H, ehr_z
t0=time.time()
p,q,mp,np_=7,2,3,1
z=Fr(5353,1457)
print('t=57 z=5353/1457: ehr_int',ehr_int(p,q,mp,np_,57,z.numerator,z.denominator),'ehr_z',ehr_z(p,q,mp,np_,57,z),'H',H(p,q,mp,np_,57))
# H+1 should fail at many t for tiny s
z=Fr(7,2)+Fr(1,10**9)
print('ehr==H+1 fails count:', sum(ehr_int(p,q,mp,np_,t,z.numerator,z.denominator)<H(p,q,mp,np_,t)+1 for t in range(260)))
# delta<0 line should violate A: (m',n')=(4,1) for 7/2 -> delta=-1
bad=0
for t in range(100,400):
    for s in [Fr(1,10),Fr(1,3),Fr(1)]:
        zz=Fr(7,2)+s
        bad+= ehr_int(7,2,4,1,t,zz.numerator,zz.denominator)<H(7,2,4,1,t)
print('delta=-1 line violations:',bad, ' time %.2fs'%(time.time()-t0))
