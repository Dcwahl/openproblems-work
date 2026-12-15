"""Exact check of the flip argument (REPORT.md, Theorem F2) on every census class with (6.3).
For side in {right, left}, kappa = F-frame slope, z = a0 +- s, lam = 1/2q + kappa*(+-)s... :
  U = Phi(head of V(z, lam))  exactly;  tail = true weights WE(R, qs) -> replaced by (qs)^n, n = n_t+1 or n_t+2 (parity);
  flips: pair bigs (> phi/2) among head, then with tail entries, then tail pairs; check final vector is reduced,
  entries >= 0, square >= 0  (=> in closure of the cone).
Also: the true vector V(z, lam) passes the standard Cremona test (cremona.packs) and lam*(1 - 1/10^6) fails it.
Also: kappa_R > 1/(4p) and kappa_L > -1/(4p)."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frame import *
from cremona import packs
RR = _ROOT
def tail_of(p, q, z):
    l = len(wexp(Fr(p, q))); w = wexp(z); return w[:l], w[l:]
def flip_cert(U, i1, tailval, ntail):
    d = U[0]; beta = U[i1]; phi = d - beta
    small = [U[i] for i in range(1, len(U)) if i != i1]
    assert all(0 <= x <= phi for x in small) and 0 <= tailval <= phi
    bigs = sorted([x for x in small if 2 * x > phi], reverse=True)
    rest = [x for x in small if 2 * x <= phi]
    tb = 2 * tailval > phi
    # parity: total bigs even
    if tb and (len(bigs) + ntail) % 2: ntail += 1
    tl = [tailval] * ntail
    final = list(rest)
    if not tb:
        final += tl; tl = []
        if len(bigs) % 2:   # pair last big with one tail entry (tailval = phi/2 here) or add a ball of size phi/2? use tail
            assert ntail > 0
            final.remove(tailval); tl = [tailval]
    allb = bigs + tl
    assert len(allb) % 2 == 0
    for a, b in zip(allb[0::2], allb[1::2]):
        beta += phi - a - b; final += [phi - b, phi - a]
    final.sort(reverse=True)
    red = beta >= (final[0] if final else 0) and (len(final) < 2 or final[0] + final[1] <= phi) and beta >= 0 and all(x >= 0 for x in final)
    vol = (beta + phi) ** 2 - beta ** 2 - sum(x * x for x in final)
    return red and vol >= 0, beta, vol
C = {}
C.update(json.load(open(os.path.join(RR, 'scripts/experiments/residual/classes26.json'))))
C.update(json.load(open(_os.path.join(_ROOT, 'scripts/experiments/residual/classes32.json'))))
files = [os.path.join(RR, 'results/residual', f) for f in ('census20.jsonl', 'census26.jsonl')] + [_os.path.join(_ROOT, 'results/residual/census32.jsonl')]
seen = set(); tot = 0; okall = 0; worstR = None; worstL = None
for f in files:
    for l in open(f):
        r = json.loads(l)
        if r['key'] in seen or r['status'] == 'fails63': continue
        seen.add(r['key']); d = C[r['key']]; p, q, b, bs = d['p'], d['q'], d['b'], d['bs']
        a0 = Fr(p, q); res = []
        for side in (1, -1):
            cons, worst, info = constraints(b, bs, p, q, side)
            kap = worst[0]; PA, PB, UF, tau, i1, ops = info
            strict = kap > Fr(1, 4 * p) if side == 1 else kap > Fr(-1, 4 * p)
            gap = kap - Fr(side, 4 * p)
            if side == 1: worstR = min(worstR, gap) if worstR is not None else gap
            else: worstL = min(worstL, gap) if worstL is not None else gap
            for e in (3, 4, 5):
                s = Fr(1, 7 * 10 ** e + 3)
                z = a0 + side * s; lam = Fr(1, 2 * q) + kap * s
                head, tl = tail_of(p, q, z)
                V = [lam * b] + [lam * x for x in bs] + head
                U = apply_ops(ops, V)
                assert U == [Fr(x, 2 * q) + kap * s * pa + s * pb for x, pa, pb in zip(apply_ops(ops, [b] + list(bs) + [int(2*q*w) for w in wexp(a0)]), PA, PB)]
                qs = q * s; assert tl[0] == qs
                nt = sum(1 for x in tl if x == qs)
                ok1, beta_f, vol = flip_cert(U, i1, qs, nt + 1)
                ok2, _ = packs(lam * b, [lam * x for x in bs] + wexp(z))
                ok3, _ = packs(lam * (1 - Fr(1, 10 ** 6)) * b, [lam * (1 - Fr(1, 10 ** 6)) * x for x in bs] + wexp(z)) if e == 3 else (False, 0)
                res.append(ok1 and ok2 and not ok3 and strict)
        tot += 1; okall += all(res)
        if not all(res): print('FAIL', r['key'], res, flush=True)
print('classes', tot, 'all checks pass', okall)
print('min (kappa_R - 1/4p) =', worstR, '  min (kappa_L + 1/4p) =', worstL)
