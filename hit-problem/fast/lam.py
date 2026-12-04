"""Shared lambda-algebra helper for the fast scripts."""
from collections import defaultdict
import lambda_transfer as LT

def sq_all(rest):
    """all (R, j) such that a^{(R)} is a term of (a^{(rest)}) Sq_*^j (each with coefficient 1)"""
    out = [((), 0)]
    for t in rest:
        opts = [(t - j, j) for j in range(t // 2 + 1) if LT.odd(t - j, j)]
        out = [(R + (a,), s + j) for R, s in out for a, j in opts]
    return out

def phi_stream(f, maxcache=400_000):
    """phi_k(f) = sum of LT.phi over the terms of f (distinct k-tuples of one degree), one level at a time.
    LT.phi's recursion is linear in the tail: phi_k(X) = sum_m phi_{k-1}(Y_m) . lambda_m, where Y_m is the sum (mod 2)
    of the terms a^{(R)} of (a^{(T[1:])}) Sq_*^j over T in X with T[0] + j = m. So the tails of all the terms are
    collected into at most n + 1 sums before any lambda word is straightened, instead of straightening every term
    on its own: 50 to 130 times faster than summing LT.phi term by term on the domains of 5/93 and 6/40, which
    validate_phi.py compares. The caches of lambda_transfer are cleared when they grow (memory)."""
    X = list(f)
    if not X: return set()
    if len(X[0]) == 1: return set(X)
    tails = defaultdict(list)
    for T in X: tails[T[1:]].append(T[0])
    Y = defaultdict(set)
    for rest, heads in tails.items():
        for R, j in sq_all(rest):
            for t1 in heads:
                s = Y[t1 + j]
                if R in s: s.remove(R)
                else: s.add(R)
    del tails
    out = set()
    for m in sorted(Y):
        A = phi_stream(Y[m], maxcache)
        Y[m] = None
        for K in A: out ^= LT.rmul(K, m)
        if LT.rmul.cache_info().currsize > maxcache: LT.rmul.cache_clear(); LT.lmul.cache_clear()
    return out
