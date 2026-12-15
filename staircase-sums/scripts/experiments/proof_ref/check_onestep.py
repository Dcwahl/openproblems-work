"""Issue 6: the one-step rule written into Step 1,
   U_{n+1} = (U_n ∩ [0, l_{n+1})) ∪ ((U_n ∩ [l_{n+1}, l_n)) − f_n),  (e,f) -> (e−f, f) if e > f else (e, f−e),
   against renorm.py's recursive partition (absolute coordinates, exact)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from qd import QD
from renorm import Renorm
for p, q in [(7, 2), (9, 2), (7, 3), (8, 3), (9, 4), (11, 5), (21, 10), (43, 7), (48, 5), (51, 25), (61, 9)]:
    R = Renorm(p, q); ell = QD(1); U = [x for x in R.u[:-1]]; e = R.A; bad = 0; sizes = set()
    for lev in range(150):
        f = ell - e
        if e > f: nell, ne, nf = e, e - f, f
        else:     nell, ne, nf = f, e, f - e
        nU = {}
        for u in U:
            v = u if u < nell else u - f
            nU[v.key()] = v
        nU = sorted(nU.values(), key=float); nU.sort()
        R.step(); ell2 = ell * R.lam
        rec = [u * ell2 for u in R.u[:-1]]
        if (ell2 - nell).sign() or (R.A * ell2 - ne).sign() or len(rec) != len(nU) or any((a - b).sign() for a, b in zip(rec, nU)): bad += 1
        if not any((x - ne).sign() == 0 for x in nU): bad += 1
        ell, e, U = nell, ne, nU; sizes.add(len(U))
    print('%d/%d: 150 steps, mismatches %d, |U_n| = %s (2q = %d)' % (p, q, bad, sorted(sizes), 2 * q))
