"""Route 1 checks: weight-free F_unc of each polygon with I = p, B = 2p+2 (polys_B2i2.json) vs H_p on [0, 4p+4).
Hyperelliptic: expect F_unc == H_p (Proposition CB).  Non-hyperelliptic: F_unc <= H_p on one period suffices for (L)."""
import os, sys, time, json
H_ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
sys.path.insert(0, os.path.join(H_, '..', 'residual'))
from certify import watchdog
watchdog(2000)
from polylib import hull, pick, lattice_width
from toric import toric_data, Func
from capformula import H, F_unc_grouped, apriori_gap

PH = int(sys.argv[1]) if len(sys.argv) > 1 else 13
data = json.load(open(os.path.join(H_, 'polys_B2i2.json')))
t0 = time.time()
# control: toric F_unc of the polygon of W(p,j)-type vs F_unc of weight vectors on a few named domains
ok_h = True; nh = 0
for p_, L in sorted(data['hyper'].items(), key=lambda kv: int(kv[0])):
    p = int(p_)
    if p > PH:
        continue
    for V in L:
        G, Kc, Dc, rays = toric_data(V)
        F = Func(G, Kc, Dc)
        vals = [F(t) for t in range(4 * p + 4)]
        nh += 1
        if vals != [H(p, t) for t in range(4 * p + 4)]:
            ok_h = False
            print('  hyper mismatch p=%d V=%s' % (p, V))
print('hyperelliptic polygons (all %d classes with p <= %d, smooth vertex or not): toric F_unc == H_p on [0,4p+4): %s [%.1fs]'
      % (nh, PH, ok_h, time.time() - t0), flush=True)
ok_n = True
for p_, L in sorted(data['nonhyper'].items(), key=lambda kv: int(kv[0])):
    p = int(p_)
    for V in L:
        G, Kc, Dc, rays = toric_data(V)
        F = Func(G, Kc, Dc)
        diff = [F(t) - H(p, t) for t in range(4 * p)]
        good = max(diff) <= 0
        ok_n &= good
        print('  p=%d V=%s rank Pic=%d  F_unc - H_p on [0,4p): %s  -> %s' % (p, hull([tuple(v) for v in V]), len(Dc), diff, 'F_unc <= H_p' if good else 'EXCEEDS'))
print('non-hyperelliptic: F_unc <= H_p on one period for all 18: %s [%.1fs]' % (ok_n, time.time() - t0))
