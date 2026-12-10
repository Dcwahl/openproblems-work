"""CI check for quasisym-trees (about a minute). Needs ./kp2 compiled from kp2.c in this directory.
  1. kp2's dynamic programme agrees with brute-force sums over (P, w)-partitions, both modes, n <= 6.
  2. Tree posets (orientations of trees), n <= 13: K_P, K_P(1,q,...,q^(n-2)) and K_P(1,q,...,q^(n-1)) take as many
     distinct values as there are oriented trees (counted exactly by generating functions), so each separates them all.
  3. Strict/weak-labelled rooted trees, n <= 12: K_(P,w) takes as many distinct values as there are classes.
  4. Remark: with n-2 variables the principal specialisation cannot separate (posets of height n-1 all give 0), n = 4..9.
The same programme, run with more cores, gives the larger cases in results/ (see run_big.sh)."""
import itertools, os, subprocess, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
from gentrees import counts
P = (1 << 61) - 1; M64 = (1 << 64) - 1
free_ct, ori_ct, rooted_ct, lab_ct = counts(16)

def weights(n, ms):
    st = [20261209]
    def sm():
        st[0] = (st[0] + 0x9E3779B97F4A7C15) & M64; z = st[0]
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & M64; z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M64
        return z ^ (z >> 31)
    x = [sm() % P for _ in range(n)]; ws = []
    for m in ms:
        q = sm() % P; ws.append([pow(q, c, P) for c in range(m)])
    return x, ws

def run(mode, n, ms):
    tf = f'_{mode}{n}.txt'; out = f'_{mode}{n}.bin'
    script = 'gentrees.py' if mode == 'free' else 'rootedtrees.py'
    subprocess.run([sys.executable, '-I', script, str(n), tf], check=True, capture_output=True)
    subprocess.run(['./kp2', mode, tf, str(n), '0', '1', out] + [str(m) for m in ms], check=True, capture_output=True)
    dt = np.dtype([('f', '<u8', (1 + len(ms),)), ('tree', '<u4'), ('orient', '<u4')])
    R = np.fromfile(out, dtype=dt); trees = [list(map(int, l.split())) for l in open(tf)]
    os.remove(tf); os.remove(out); return R, trees

def brute(mode, n, par, o, m, w):
    s = 0
    for f in itertools.product(range(m), repeat=n):
        ok = True
        for v in range(1, n):
            b = (o >> (v - 1)) & 1; a, c = f[par[v]], f[v]
            if mode == 'free': ok = (a < c) if b else (a > c)
            else: ok = (a < c) if b else (a <= c)
            if not ok: break
        if ok:
            t = 1
            for v in range(n): t = t * w[f[v]] % P
            s = (s + t) % P
    return s

# 1. brute force
for mode in ('free', 'rooted'):
    for n in range(3, 7):
        ms = [n - 1, n]; R, trees = run(mode, n, ms); x, ws = weights(n, ms); bad = 0
        for r in R[:: max(1, R.size // 20)]:
            par = trees[r['tree']]; o = int(r['orient'])
            got = [brute(mode, n, par, o, n, x)] + [brute(mode, n, par, o, m, w) for m, w in zip(ms, ws)]
            bad += got != [int(v) for v in r['f']]
        assert bad == 0, (mode, n, bad)
print('1. dynamic programme = brute force (both modes, n = 3..6)')
# 2. tree posets
for n in range(3, 14):
    R, _ = run('free', n, [n - 1, n]); d = [np.unique(R['f'][:, i]).size for i in range(3)]
    assert d == [ori_ct[n]] * 3, (n, d, ori_ct[n])
    print(f'2. n = {n:2d}: {ori_ct[n]:>9} tree posets; K_P, K_P(1..q^(n-2)), K_P(1..q^(n-1)) each take {ori_ct[n]} distinct values')
# 3. labelled rooted trees
for n in range(3, 13):
    R, _ = run('rooted', n, []); d = np.unique(R['f'][:, 0]).size
    assert d == lab_ct[n], (n, d, lab_ct[n])
    print(f'3. n = {n:2d}: {lab_ct[n]:>9} strict/weak-labelled rooted trees; K_(P,w) takes {d} distinct values')
# 4. sharpness of n-1
for n in range(4, 10):
    R, _ = run('free', n, [n - 2]); d = np.unique(R['f'][:, 1]).size
    assert d < ori_ct[n]
    print(f'4. n = {n}: K_P(1..q^(n-3)) takes only {d} values on {ori_ct[n]} tree posets')
print('all checks passed')
