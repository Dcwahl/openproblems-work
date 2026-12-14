"""Width-2 sample (own code): all classes with I = p, B = 2p+2, collinear interior, p = 2..5 (strip_enum, 2A <= 20);
toric F_unc (exc.F_unc_table) == H_p on [0, 4p+4)  (Prop CB predicts equality)."""
import sys, time, json
from collections import defaultdict
sys.argv = ['x', '20', '5']
src = open('strip_enum.py').read()
src = src.split("byI = defaultdict(int)")[0]
g = {}
exec(compile(src, 'strip_enum', 'exec'), g)
esrc = open('exc.py').read().split("data = json.load")[0]
e = {'__file__': __import__('os').path.abspath('exc.py')}
exec(compile(esrc, 'exc', 'exec'), e)
t0 = time.time()
cnt = defaultdict(int); ok = True
for V, B, A2, I in g['classes'].values():
    if I >= 2 and B == 2 * I + 2:
        ip = g['interior_pts'](V)
        col = all((ip[1][0] - ip[0][0]) * (z[1] - ip[0][1]) - (ip[1][1] - ip[0][1]) * (z[0] - ip[0][0]) == 0 for z in ip[2:])
        if not col:
            continue
        p = I
        F, D2, rays = e['F_unc_table'](e['hull'](V), list(range(4 * p + 4)))
        good = all(F[L] == g['Hp'](p, L) if 'Hp' in g else F[L] == e['Hp'](p, L) for L in range(4 * p + 4))
        ok &= good; cnt[p] += 1
        if not good: print('MISMATCH', p, V, [F[L] - e['Hp'](p, L) for L in range(4 * p + 4)])
print('width-2 classes checked per p:', dict(cnt), ' toric F_unc == H_p on [0,4p+4):', ok, '[%.1fs]' % (time.time() - t0))
