"""(6,8) = weights (4;2,1,1,1,1), p = 2 (non-monotone; Omega = conv{(0,0),(2,0),(4,2),(0,1)}).
Capacities from (2.7) with a CERTIFIED window: term(l) >= sqrt(2l)(b - sqrt(w)) - 3b/2 (w = sum b_i^2), which is
increasing in l; if it exceeds max_k c_k at l = M, the truncated minimum over l < M is exact for all k < K.
Then: (L) cap_X(t) <= H_2(t), (R) c_7 <= 8, (Lt), and periodicity of cap - S mod 8, for t up to t_max."""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _H)
import sys, math
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.join(_H, '..', 'conj123'))
sys.path.insert(0, os.path.join(_H, '..', '..'))
from certify import watchdog
watchdog(2000)
from ech import ech_convex, cap_from_seq
from certify_q1_helpers import H, last_index_N

b, bs, p = 4, [2, 1, 1, 1, 1], 2
K, slack = 2500, 12
M = K * slack
c = ech_convex(b, bs, K, slack=slack)
w = sum(x * x for x in bs)
lbM = math.sqrt(2 * M) * (b - math.sqrt(w)) - 1.5 * b
print('window M = %d: lower bound for l >= M is %.1f > max c_k = %d: %s  (so the (2.7) values are exact)'
      % (M, lbM, c[-1], lbM > c[-1]))
Tm = int(c[-1]) - 1
cap = cap_from_seq(c, Tm)
viol = [t for t in range(Tm + 1) if cap[t] > H(p, t)]
S = [Fr(t * t + 6 * t, 16) for t in range(Tm + 1)]
first_per = next(x for x in range(Tm) if all(cap[t] - S[t] == cap[t + 8] - S[t + 8] for t in range(x, Tm + 1 - 8)))
Lt = [m for m in range(1, 6) if int(cap[2 * m]) >= last_index_N(p, m) + 1]
print('(L) for t <= %d: %s %s' % (Tm, not viol, viol[:10]))
print('(R) c_7 <= 8: %s (c_7 = %d)' % (c[7] <= 8, c[7]))
print('(Lt) m:', Lt)
print('cap - S periodic mod 8 from t = %d up to %d (numerical)' % (first_per, Tm))
print('min H - cap:', min(H(p, t) - int(cap[t]) for t in range(Tm + 1)))
