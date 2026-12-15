"""F-frame library: Cremona-reduce W = (b; b_i, 2q w(a0)) to F = (1;1,0,..) with tracked moves, and
first-order constraints near (a0, 1/(2q)). Exact arithmetic (Fractions / ints)."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json
from fractions import Fraction as Fr
R = _os.path.join(_ROOT, 'scripts')
for d in ('experiments/residual', 'experiments/conj123', ''):
    sys.path.insert(0, os.path.join(R, d))

def wexp(z):
    a, b, out = Fr(z), Fr(1), []
    while b > 0:
        k = a // b; out += [b] * int(k); a, b = b, a - k * b
    return out

def dot(x, y):
    return x[0] * y[0] - sum(a * b for a, b in zip(x[1:], y[1:]))

def cremona(x, i, j, k):
    """reflection in L - E_i - E_j - E_k (positions 1..N in x)"""
    de = x[0] - x[i] - x[j] - x[k]
    y = list(x); y[0] += de; y[i] += de; y[j] += de; y[k] += de
    return y

def reduce_track(W, maxit=100000):
    """Cremona-reduce W (list, W[0]=d). Returns (ops, Wred). ops: list of (i,j,k) positions.
    At each step take the three largest entries (ties: smallest position). Stops when d >= m1+m2+m3
    or a negative entry appears (then Wred has a negative entry)."""
    x = list(W); ops = []
    for _ in range(maxit):
        if any(v < 0 for v in x[1:]):
            return ops, x
        idx = sorted(range(1, len(x)), key=lambda t: (-x[t], t))
        top = (idx + [None, None, None])[:3]
        if None in top:
            raise ValueError('need >= 3 coordinates')
        i, j, k = top
        if x[0] - x[i] - x[j] - x[k] >= 0:
            return ops, x
        ops.append((i, j, k)); x = cremona(x, i, j, k)
    raise RuntimeError('no termination')

def apply_ops(ops, x):
    for (i, j, k) in ops:
        x = cremona(x, i, j, k)
    return x

def is_fibre(x):
    nz = [t for t in range(1, len(x)) if x[t] != 0]
    return x[0] == 1 and len(nz) == 1 and x[nz[0]] == 1, (nz[0] if nz else None)

def wexp_trunc(z, L):
    """first L entries of w(z)"""
    a, b, out = Fr(z), Fr(1), []
    while b > 0 and len(out) < L:
        k = a // b; out += [b] * int(min(k, L - len(out))); a, b = b, a - k * b
    return out[:L]

def head_tail(p, q, z):
    """head = first len w(a0) entries of w(z); tail = [next entry]"""
    l = len(wexp(Fr(p, q)))
    w = wexp_trunc(z, l + 1)
    return w[:l], w[l:]

def side_data(p, q, side, s=Fr(1, 10**7)):
    """head(z) = w(a0) + side*s*B for z = a0 + side*s (affine near a0 on each side), tail first entry = tau*s.
    Returns (B, tau, check)."""
    a0 = Fr(p, q); w0 = wexp(a0)
    h1, t1 = head_tail(p, q, a0 + side * s)
    h2, t2 = head_tail(p, q, a0 + side * 2 * s)
    B = [(x - y) / s for x, y in zip(h1, w0)]
    B2 = [(x - y) / (2 * s) for x, y in zip(h2, w0)]
    tau = t1[0] / s; tau2 = t2[0] / (2 * s)
    ok = (B == B2) and tau == tau2 and len(h1) == len(w0)
    return B, tau, ok, (sum(t1), sum(t1 * 0) if False else None)

def frame(b, bs, p, q):
    a0 = Fr(p, q); w0 = wexp(a0)
    W = [b] + list(bs) + [int(2 * q * x) for x in w0]
    assert all(2 * q * x == int(2 * q * x) for x in w0)
    assert dot(W, W) == 0 and 3 * W[0] - sum(W[1:]) == 2
    ops, Wr = reduce_track(W)
    fib, i1 = is_fibre(Wr)
    return W, ops, Wr, fib, i1

def constraints(b, bs, p, q, side):
    """first-order constraints c_mu*mu + c_s*s >= 0 near (a0, 1/2q) on the given side (s = |z - a0|).
    Returns list of (name, c_mu, c_s) and the predicted slope max(-c_s/c_mu)."""
    W, ops, Wr, fib, i1 = frame(b, bs, p, q)
    assert fib
    n = len(bs); N = len(W) - 1
    B, tau, ok, _ = side_data(p, q, side)
    assert ok, 'head not affine at this s'
    A = [b] + list(bs) + [0] * (N - n)
    Bv = [0] + [0] * n + list(B)   # derivative wrt s (s = |z - a0|) of the head, as a class
    PA = apply_ops(ops, A); PB = apply_ops(ops, Bv)
    F = [0] * (N + 1); F[0] = 1; F[i1] = 1
    assert apply_ops(ops, W) == F
    UF = (dot(PA, F), dot(PB, F))          # = (A.W, B.W)
    assert UF[0] == dot(A, W) == 4 * p * q
    cons = []
    for i in range(1, N + 1):
        if i == i1: continue
        cons.append(('E%d' % i, PA[i], PB[i]))
        cons.append(('F-E%d' % i, UF[0] - PA[i], UF[1] - PB[i]))
    cons.append(('F-Etail', UF[0], UF[1] - tau))
    worst = None
    for (nm, cm, cs) in cons:
        assert cm >= 0, (nm, cm)
        if cm == 0:
            if cs < 0: return cons, None, ('infeasible', nm)
            continue
        v = Fr(-cs, cm) if not isinstance(cs, Fr) else -cs / cm
        if worst is None or v > worst[0]: worst = (v, nm)
    return cons, worst, (PA, PB, UF, tau, i1, ops)
