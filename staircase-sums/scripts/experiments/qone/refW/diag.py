"""Lattice-path formulation test on a non-monotone width-2 residual domain whose width direction is DIAGONAL:
Omega = conv{(0,0),(1,0),(5,4),(4,4),(0,1)}: I=3, B=8, 2A=12 (p=3), x-y in [-1,1].
 (a) general DP (refG/lp_general: Lambda convex lattice polygon containing 0, inside the quadrant = CGHMP Def 2.11
     read with x(Lambda)=y(Lambda)=0 allowed);
 (b) a 'strict' quadrant DP where Lambda must contain the axis segments [0,1]x0 and 0x[0,1] ... (only to show the
     two readings differ): implemented as min over the class (a) restricted to polygons containing (1,0) and (0,1);
 (c) Prop G1 / (2.7) with a hand-computed weight expansion (9;5,4,4,3,1,1,1) (smallest triangle x+y<=9) and with
     W(3,0) = (5;3,1,1,1,1).  Compare with H_3."""
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'residual'))
from common import *
watchdog(2000)
import lp_general
Om = [(0, 0), (1, 0), (5, 4), (4, 4), (0, 1)]
T = 48
capA, info = lp_general.lp_cap(Om, T)
capW9 = capG1(9, [5, 4, 4, 3, 1, 1, 1], T)
capW5 = capG1(5, [3, 1, 1, 1, 1], T)
H = [Hp(3, t) for t in range(T + 1)]
print('box/dirs', info)
print('general LP == H_3 on [0,%d]:' % T, list(capA) == H)
print('G1 (9;5,4,4,3,1,1,1) == H_3:', capW9 == H, ' G1 (5;3,1^4) == H_3:', capW5 == H)
ck = lambda cap, k: next(t for t in range(len(cap)) if cap[t] >= k + 1)
print('c_1: general LP %d, G1(9;...) %d' % (ck(capA, 1), ck(capW9, 1)))
# strict reading: Lambda must contain both unit axis segments -> brute force c_1 over 2-point Lambda: impossible
# (any Lambda containing (0,0),(1,0),(0,1) has >=3 points); c_1 in the strict reading = min over Lambda with
# >= 2 points that contain a nonzero axis segment.  Two-point candidates: [0,1]x0 costs h(0,1)=ymax, 0x[0,1] costs xmax.
h = lambda n: max(n[0] * x + n[1] * y for x, y in Om)
print('strict-reading 2-point candidates: [(0,0),(1,0)] costs', h((0, 1)) + h((0, -1)), '; [(0,0),(0,1)] costs', h((1, 0)) + h((-1, 0)),
      '; diagonal [(0,0),(1,1)] (allowed by Def 2.11 with x=y=0) costs', h((1, -1)) + h((-1, 1)))
