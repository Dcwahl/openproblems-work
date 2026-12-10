"""Free trees on n vertices (Beyer-Hedetniemi rooted level sequences -> centre-rooted canonical form -> dedupe),
written as parent arrays in preorder (par[0] = -1, par[v] < v). Also exact counts: free trees (A000055) and
oriented trees (A000238) from generating functions, for cross-checks.
usage: gentrees.py n out.txt"""
import sys
from fractions import Fraction

def rooted_level_seqs(n):
    L = list(range(n))                       # path; root level 0
    while True:
        yield L[:]
        p = max((i for i in range(1, n) if L[i] > 1), default=None)
        if p is None: return
        q = max(i for i in range(p) if L[i] == L[p] - 1)
        for i in range(p, n): L[i] = L[i - (p - q)]

def adj_from_levels(L):
    n = len(L); adj = [[] for _ in range(n)]; stack = []
    for v, l in enumerate(L):
        while stack and L[stack[-1]] >= l: stack.pop()
        if stack: adj[stack[-1]].append(v); adj[v].append(stack[-1])
        stack.append(v)
    return adj

def centres(adj):
    n = len(adj); deg = [len(a) for a in adj]; leaves = [v for v in range(n) if deg[v] <= 1]; rem = n; removed = [False]*n
    while rem > 2:
        nl = []
        for v in leaves:
            removed[v] = True; rem -= 1
            for u in adj[v]:
                if not removed[u]:
                    deg[u] -= 1
                    if deg[u] == 1: nl.append(u)
        leaves = nl
    return [v for v in range(n) if not removed[v]]

def canon(adj, r, parent=-1):
    return '(' + ''.join(sorted(canon(adj, u, r) for u in adj[r] if u != parent)) + ')'

def tree_canon(adj):
    return min(canon(adj, c) for c in centres(adj))

def preorder_parents(adj, root):
    """preorder from root, children visited in canonical order; returns parent array in new labels"""
    order, par = [], []
    def visit(v, p, pnew):
        me = len(order); order.append(v); par.append(pnew)
        kids = sorted((u for u in adj[v] if u != p), key=lambda u: canon(adj, u, v))
        for u in kids: visit(u, v, me)
    sys.setrecursionlimit(10000); visit(root, -1, -1); return par

def counts(N):
    # rooted unlabeled trees t(x) = x exp(sum t(x^k)/k); rooted oriented trees r(x) = x exp(2 sum r(x^k)/k)
    def euler(mult):
        a = [0, 1]
        for n in range(1, N):
            # a_{n+1} = (1/n) sum_{k=1}^n (sum_{d|k} d*mult*a_d) a_{n-k+1}
            s = 0
            for k in range(1, n + 1):
                c = sum(d * a[d] for d in range(1, k + 1) if k % d == 0) * mult
                s += c * a[n - k + 1]
            a.append(s // n)
        return a
    t = euler(1); r = euler(2)
    free = [0] * (N + 1); ori = [0] * (N + 1)
    for n in range(1, N + 1):
        t2 = sum(t[i] * t[n - i] for i in range(1, n))
        tx2 = t[n // 2] if n % 2 == 0 else 0
        free[n] = t[n] - (t2 - tx2) // 2          # Otter: f = t - (t^2 - t(x^2))/2
        ori[n] = r[n] - sum(r[i] * r[n - i] for i in range(1, n))   # a = r - r^2
    return free, ori, t, r

if __name__ == '__main__':
    n = int(sys.argv[1]); out = sys.argv[2]
    free, ori, t, r = counts(max(n, 2))
    seen = {}
    for L in rooted_level_seqs(n):
        adj = adj_from_levels(L); c = tree_canon(adj)
        if c not in seen: seen[c] = adj
    assert len(seen) == free[n], (len(seen), free[n])
    with open(out, 'w') as f:
        for c, adj in sorted(seen.items()):
            par = preorder_parents(adj, centres(adj)[0])
            f.write(' '.join(map(str, par)) + '\n')
    print(f'n={n}: {len(seen)} free trees (GF {free[n]}), oriented trees (GF) {ori[n]}')
