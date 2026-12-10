"""Bucketed (one pass, values only) distinct counts per column for kp2 records, for files bigger than RAM."""
import sys, glob, os, shutil, numpy as np
sys.path.insert(0, '.')
from gentrees import counts
mode, n, K = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); files = [f for f in sorted(glob.glob(sys.argv[4])) if os.path.getsize(f) > 0]   # a chunk may hold no trees; names = ['full'] + sys.argv[5:]
dt = np.dtype([('f', '<u8', (1 + K,)), ('tree', '<u4'), ('orient', '<u4')])
c = counts(max(n, 2)); N = c[1][n] if mode == 'free' else c[3][n]
tmp = f'bk_{mode}{n}'; os.makedirs(tmp, exist_ok=True); CH = 10_000_000; nrec = 0
outs = {(i, b): open(f'{tmp}/{i}_{b:02d}.u64', 'wb') for i in range(1 + K) for b in range(16)}
for f in files:
    m = np.memmap(f, dtype=dt, mode='r')
    for s in range(0, m.size, CH):
        F = np.array(m[s:s + CH]['f']); nrec += F.shape[0]
        for i in range(1 + K):
            col = np.ascontiguousarray(F[:, i]); bk = (col >> 57).astype(np.int64); o = np.argsort(bk, kind='stable'); col = col[o]
            cuts = np.searchsorted(bk[o], np.arange(17))
            for b in range(16): col[cuts[b]:cuts[b + 1]].tofile(outs[(i, b)])
for fh in outs.values(): fh.close()
print(f'{mode} n={n}: classes {N}; records {nrec}', flush=True)
for i, nm in enumerate(names):
    distinct = 0
    for b in range(16):
        a = np.fromfile(f'{tmp}/{i}_{b:02d}.u64', dtype=np.uint64); a.sort(); distinct += a.size - int(np.count_nonzero(a[1:] == a[:-1])); del a
    print(f'  {nm}: distinct {distinct}' + ('  (all)' if distinct == N else f'  ({N - distinct} short)'), flush=True)
shutil.rmtree(tmp)
