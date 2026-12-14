"""Control: reproduce BHM Claim 97's table for X = 5 H_{1/5} = (5;1): dtilde - d by t mod 24, for 42 <= t <= 184,
using the exact lattice-path DP capacities (BHM: 0 on {0,1,4,5,6,9,11,14,15,19,20,23}, +1 on {2,8,13,16,18,21},
+2 on {3,7,12,22}, +3 on {17}, -1 on {10})."""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _H)
import sys
sys.path.insert(0, os.path.join(_H, '..', '..'))
sys.path.insert(0, _H)
from certify import watchdog
watchdog(2000)
from lp import dp
from certify_q1_helpers import ehr_p
p = 6
cap = dp([(0, 4), (1, 4), (5, 0)], 184)
tab = {}
for t in range(42, 185):
    dt = ehr_p(p, t) - int(cap[t])
    d = -(-t // 24) if t % 2 == 0 else 0
    tab.setdefault(t % 24, set()).add(dt - d)
bhm = {0: 0, 1: 0, 4: 0, 5: 0, 6: 0, 9: 0, 11: 0, 14: 0, 15: 0, 19: 0, 20: 0, 23: 0, 2: 1, 8: 1, 13: 1, 16: 1, 18: 1, 21: 1,
       3: 2, 7: 2, 12: 2, 22: 2, 17: 3, 10: -1}
print('ours:', {r: sorted(v) for r, v in sorted(tab.items())})
print('matches BHM Claim 97 table:', all(tab[r] == {bhm[r]} for r in range(24)))
