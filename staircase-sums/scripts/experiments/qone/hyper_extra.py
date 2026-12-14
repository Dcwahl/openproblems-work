"""Width-2 (hyperelliptic) polygons with I = p, B = 2p+2: (i) weight vectors from every smooth-vertex placement
(genweights.general_weights) and whether each is Cremona-equivalent to W(p,0) (reduce: move on the 3 largest weights
while b < b1+b2+b3; drop zeros); (ii) weight-free lattice-path capacities vs H_p (equality?) for t <= T."""
import os, sys, time, json
H_ = os.path.dirname(os.path.abspath(__file__))
SS = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, SS); sys.path.insert(0, os.path.join(SS, 'experiments', 'conj123'))
sys.path.insert(0, os.path.join(H_, '..', 'residual')); sys.path.insert(0, os.path.join(H_, '..', 'residual'))
from certify import watchdog
watchdog(2000)
from polylib import *
from genweights import general_weights
from capformula import H as Hp, cap_identity
import lp_general
import numpy as np

T = int(sys.argv[1]) if len(sys.argv) > 1 else 20
PMAX_LP = int(sys.argv[2]) if len(sys.argv) > 2 else 4
data = json.load(open(os.path.join(H_, 'polys_B2i2.json')))


def reduce(b, bs):
    bs = sorted([x for x in bs if x != 0], reverse=True)
    steps = 0
    while len(bs) >= 3 and b < bs[0] + bs[1] + bs[2]:
        d = b - bs[0] - bs[1] - bs[2]
        b, bs = b + d, sorted([x for x in [bs[0] + d, bs[1] + d, bs[2] + d] + bs[3:] if x != 0], reverse=True)
        steps += 1
        if min(bs + [b]) < 0 or steps > 1000:
            return None
    return b, tuple(bs)


t0 = time.time()
for p_, L in sorted(data['hyper'].items(), key=lambda kv: int(kv[0])):
    p = int(p_)
    W0 = (p + 2, (p, 1, 1, 1, 1))
    gw = set(); allred = True; eq_all = True; nlp = 0; eq_cnt = 0; first_diff = []
    for V in L:
        V = hull([tuple(v) for v in V])
        pl = placements(V)
        for W, m, up in pl:
            b, bs = general_weights([tuple(z) for z in W])
            gw.add((b, tuple(bs)))
            allred &= (reduce(b, bs) == W0)
        if pl and p <= PMAX_LP:
            cap, _ = lp_general.lp_cap([tuple(z) for z in pl[0][0]], T)
            nlp += 1
            hs = np.array([Hp(p, t) for t in range(T + 1)])
            assert (cap <= hs).all()
            if (cap == hs).all():
                eq_cnt += 1
            else:
                first_diff.append((V, [t for t in range(T + 1) if cap[t] < hs[t]][:5]))
    print('p=%2d: general-position weight vectors %d distinct, all Cremona-reduce to W(p,0)=(%d;%s): %s'
          % (p, len(gw), p + 2, ','.join(map(str, W0[1])), allred), flush=True)
    if p <= 5:
        print('      vectors:', sorted(gw))
    if p <= PMAX_LP:
        print('      lattice-path cap == H_p on [0,%d] for %d/%d domains; strict cap < H_p at small t for: %s'
              % (T, eq_cnt, nlp, first_diff))
print('[%.1fs]' % (time.time() - t0))

# (iii) every general-position vector of a width-2 domain is literally some W(p,j); record the j-range
print('\n(iii) general-position weight vectors are W(p,j):')
for p_, L in sorted(data['hyper'].items(), key=lambda kv: int(kv[0])):
    p = int(p_)
    js = set(); allw = True
    for V in L:
        for W, m, up in placements(hull([tuple(v) for v in V])):
            b, bs = general_weights([tuple(z) for z in W])
            j = b - p - 2
            ok = j >= 0 and sorted(bs, reverse=True) == [p + j] + [2] * j + [1] * 4
            allw &= ok
            if ok:
                js.add(j)
    print('  p=%2d: all W(p,j): %s, j in %s' % (p, allw, sorted(js)))
