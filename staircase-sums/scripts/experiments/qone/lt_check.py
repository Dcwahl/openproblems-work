"""Weight-free (R) and (Lt) for the 18 non-hyperelliptic polygons (and c_1 = 2 for a sample of width-2 ones):
exact cap_X(t), t <= 4p, from the general lattice-path DP (refG/lp_general.lp_cap) on a smooth-vertex placement."""
import os, sys, time, json
H_ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
sys.path.insert(0, os.path.join(H_, '..', 'residual'))
from certify import watchdog
watchdog(2000)
from polylib import hull, placements, lattice_width
import lp_general

data = json.load(open(os.path.join(H_, 'polys_B2i2.json')))


def last_index_N(p, m):
    return sum(m - p * n + 1 for n in range(m // p + 1)) - 1


t0 = time.time()
allok = True
for p_, L in sorted(data['nonhyper'].items(), key=lambda kv: int(kv[0])):
    p = int(p_)
    for V in L:
        V = hull([tuple(v) for v in V])
        W = placements(V)[0][0]
        cap, _ = lp_general.lp_cap([tuple(z) for z in W], 4 * p)
        ck = lambda k: next(t for t in range(len(cap)) if cap[t] >= k + 1)
        R = ck(3 * p + 1) <= 4 * p
        Lt = [m for m in range(1, 6) if 2 * m <= 4 * p and cap[2 * m] >= last_index_N(p, m) + 1]
        ok = R and bool(Lt)
        allok &= ok
        print('p=%d V=%s width=%d c_1=%d (R) c_%d=%d<=%d: %s  (Lt) holds for m in %s' % (
            p, V, lattice_width(V)[0], ck(1), 3 * p + 1, ck(3 * p + 1), 4 * p, R, Lt), flush=True)
print('all 18 non-hyperelliptic: (R) and (Lt) hold:', allok, '[%.1fs]' % (time.time() - t0))
