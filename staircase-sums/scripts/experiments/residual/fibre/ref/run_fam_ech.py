"""Referee driver 6: FAM members outside the agent's range: ECH lower bound and Cremona packing vs Theorem F prediction."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..', '..'))  # staircase-sums/
import os, sys
sys.path.insert(0, _os.path.join(_ROOT, 'scripts'))
from certify import watchdog
watchdog(2500)
from fractions import Fraction as Fr
sys.path.insert(0, _os.path.join(_ROOT, 'scripts/experiments/residual'))
import lp
from cremona import packs as repo_packs
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from refcore import wexp
import bisect
from math import lcm, floor
def Nvals(z, vmax):
    """sorted list of all values m + n z <= vmax (with multiplicity), m,n >= 0"""
    out = []
    n = 0
    while n * z <= vmax:
        m = 0
        base = n * z
        top = int(floor(vmax - base))
        out.extend(base + m for m in range(top + 1))
        n += 1
    out.sort()
    return out


def ech_lower(z, caps):
    """max_k N_k(z)/c_k over k with c_k known (k >= 1)."""
    Kmax = len(caps)
    vmax = Fr(1)
    while True:
        vals = Nvals(z, vmax)
        if len(vals) >= Kmax:
            break
        vmax *= 2
    best, kb = Fr(0), None
    for k in range(1, Kmax):
        r = vals[k] / int(caps[k])
        if r > best:
            best, kb = r, k
    return best, kb


def own_packs(d, ns):
    """own Cremona test: balls ns into ball d (Fractions). True iff reduces to reduced, non-negative, vol >= 0."""
    D = lcm(d.denominator, *[x.denominator for x in ns])
    d = int(d * D)
    v = sorted(int(x * D) for x in ns if x)
    while len(v) >= 3:
        a, b, c = v[-1], v[-2], v[-3]
        e = d - a - b - c
        if e >= 0:
            break
        d += e
        del v[-3:]
        for x in (a + e, b + e, c + e):
            if x < 0:
                return False
            if x:
                bisect.insort(v, x)
    if d < 0:
        return False
    if len(v) >= 1 and v[-1] > d:
        return False
    return d * d >= sum(x * x for x in v)



for (p, q) in [(40, 13), (109, 13), (95, 22), (163, 29), (127, 41)]:
    M = p // q
    V = [(0, 2 * q), (p - 3 * q, 2 * q), (p + q, q), (p + q, 0)]
    c = 2 * (q * M + p)
    T = c + 40
    best = lp.dp(V, T)
    Kc = int(best[-1]); caps = lp.caps_from_best(best, Kc)
    a0 = Fr(p, q); b, bs = p + 2 * q, [p, q, q, q, q]
    for side, kap in ((1, Fr(1, c)), (-1, Fr(0))):
        for s in (Fr(1, 10007), Fr(1, 100003)):
            z = a0 + side * s; pred = Fr(1, 2 * q) + kap * s
            L, kb = ech_lower(z, caps)
            w = wexp(z)
            pk = [(repo_packs(l * b, [l * x for x in bs] + w)[0], own_packs(l * b, [l * x for x in bs] + w)) for l in (pred, pred - s * s / 1000)]
            print((p, q), 'side', side, 's', s, 'ECH==pred', L == pred, 'ECH>pred', L > pred, 'k', kb, 'c_k', caps[kb], 'packs(pred)', pk[0], 'packs(below)', pk[1], flush=True)
