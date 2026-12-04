"""Shared lambda-algebra helper for the fast scripts."""
import lambda_transfer as LT

def phi_stream(f, maxcache=30000):
    """phi_k(f) = sum of LT.phi over the terms of f. Terms are taken sorted by their tails, which share work, and the
    caches of lambda_transfer are cleared when they grow (memory)."""
    out = set()
    for i, T in enumerate(sorted(f, key=lambda T: (T[1:], T[0]))):
        out ^= LT.phi(T)
        if i % 1000 == 0 and LT.phi.cache_info().currsize > maxcache:
            LT.phi.cache_clear(); LT.rmul.cache_clear(); LT.lmul.cache_clear()
    return out
