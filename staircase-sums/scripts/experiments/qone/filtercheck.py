"""Cross-check of the pruned B-filter in enum2.children: for i <= 9, filtering the unpruned list by B = 2i+2 gives the
same polygons as the pruned search; also lists B(P) - 2i for all non-hyperelliptic P (max should be <= 9 = Haase-Schicho)."""
import sys, os, time
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
from certify import watchdog
watchdog(2000)
src = open('enum2.py').read()
src = src.replace("NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 17", "NMAX = 9").replace("FULL = int(sys.argv[2]) if len(sys.argv) > 2 else 9", "FULL = 0")
src = src.split('res = {}')[0]
exec(compile(src, 'enum2', 'exec'))
from collections import Counter
ok = True
for N in range(3, 10):
    allc, bc = {}, {}
    for key in levels[N]:
        Q = nf_polygon(key)
        allc.update(children(Q))
        bc.update(children(Q, 2 * N + 2))
    filt = {k for k, V in allc.items() if pick(V)[0] == 2 * N + 2}
    ok &= (filt == set(bc))
    excess = Counter(pick(V)[0] - pick(V)[2] for V in allc.values())
    print('i=%d: pruned == filtered: %s;  distribution of B - i over all %d non-hyperelliptic P: %s'
          % (N, filt == set(bc), len(allc), dict(sorted(excess.items()))), flush=True)
print('all agree:', ok)
