"""All rooted trees on n vertices (Beyer-Hedetniemi level sequences, each exactly once) as preorder parent arrays."""
import sys
sys.path.insert(0, '.')
from gentrees import rooted_level_seqs, counts
n = int(sys.argv[1]); k = 0
with open(sys.argv[2], 'w') as f:
    for L in rooted_level_seqs(n):
        par = []; stack = []
        for v, l in enumerate(L):
            while stack and L[stack[-1]] >= l: stack.pop()
            par.append(stack[-1] if stack else -1); stack.append(v)
        f.write(' '.join(map(str, par)) + '\n'); k += 1
_, _, t, r = counts(max(n, 2)); assert k == t[n], (k, t[n]); print(f'n={n}: {k} rooted trees; strict/weak-labelled rooted trees (GF) {r[n]}')
