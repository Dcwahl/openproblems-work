"""Independent exact check of the Theorem F(iii) flip certificate (PROOF_rational.md 3g), right side
(and left side as a cross-check).  Own code: does not import frame.py / flipcheck.py.
Exact Fractions throughout.

For each residual class A=(b;b_i) with W=(b;b_i,2q w(a0)) ~ F:
  rows, kappa;  then for several rational s:
  z=a0+side*s, lam=1/2q+kappa*s, U=Phi(head V), tail -> n copies of qs, flips done by ACTUAL reflections
  in L-E_i1-E_a-E_b (formula (a,b)->(phi-b,phi-a), beta->beta+phi-a-b checked), final vector reduced,
  non-negative, square>=0;  beta_f and square compared with the explicit O(s) bounds written in REFEREE.md;
  plus an independent standard Cremona packing test of the TRUE vector V(z,lam) (pass) and of
  V(z, lam - s^2/1000) (fail)."""
import sys, itertools
from fractions import Fraction as Fr
from math import gcd

def wexp(z):
    a, b, out = Fr(z), Fr(1), []
    while b > 0:
        k = a // b; out += [b] * int(k); a, b = b, a - k * b
    return out

def wexp2(x, y):          # weight expansion of the pair (x, y) (ellipsoid E(x,y)), x,y >= 0
    a, b = (max(x, y), min(x, y)); out = []
    while b > 0:
        k = a // b; out += [b] * int(k); a, b = b, a - k * b
    return out

def dot(x, y): return x[0] * y[0] - sum(a * b for a, b in zip(x[1:], y[1:]))
def c1(x): return 3 * x[0] - sum(x[1:])

def refl(x, i, j, k):
    assert len({i, j, k}) == 3 and 0 not in (i, j, k)
    de = x[0] - x[i] - x[j] - x[k]
    y = list(x); y[0] += de; y[i] += de; y[j] += de; y[k] += de
    return y

def reduce_track(W):
    x = list(W); ops = []
    while True:
        if any(v < 0 for v in x[1:]): return ops, x, False
        idx = sorted(range(1, len(x)), key=lambda t: (-x[t], t))[:3]
        i, j, k = idx
        if x[0] - x[i] - x[j] - x[k] >= 0: return ops, x, True
        ops.append((i, j, k)); x = refl(x, i, j, k)

def apply_ops(ops, x):
    for o in ops: x = refl(x, *o)
    return x

def packs(v):
    """standard Cremona test: reduce; succeed iff reduced with entries >=0 and square >=0."""
    x = [v[0]] + sorted([t for t in v[1:] if t != 0], reverse=True)
    while True:
        if any(t < 0 for t in x[1:]) or x[0] < 0: return False
        if len(x) < 4: x = x + [Fr(0)] * (4 - len(x))
        x = [x[0]] + sorted(x[1:], reverse=True)
        if x[0] - x[1] - x[2] - x[3] >= 0:
            return dot(x, x) >= 0
        de = x[0] - x[1] - x[2] - x[3]
        x[0] += de; x[1] += de; x[2] += de; x[3] += de
        x = [x[0]] + [t for t in x[1:] if t != 0]

def is_reduced_nonneg(v):
    m = sorted(v[1:], reverse=True) + [0, 0, 0]
    return v[0] >= 0 and all(t >= 0 for t in v[1:]) and v[0] >= m[0] + m[1] + m[2]

def analyse(b, bs, p, q, sides=(1, -1), svals=None, verbose=False):
    a0 = Fr(p, q); w0 = wexp(a0); n = len(bs)
    W = [b] + list(bs) + [2 * q * x for x in w0]
    assert all(x.denominator == 1 for x in W[n + 1:])
    W = [Fr(x) for x in W]
    assert dot(W, W) == 0 and c1(W) == 2
    ops, Wr, ok = reduce_track(W)
    nz = [t for t in range(1, len(Wr)) if Wr[t] != 0]
    if not (ok and Wr[0] == 1 and len(nz) == 1 and Wr[nz[0]] == 1):
        return None                                   # (6.3) fails
    i1 = nz[0]; N = len(W) - 1
    A = [Fr(b)] + [Fr(x) for x in bs] + [Fr(0)] * (N - n)
    # A in C-bar check (A reduces to reduced non-negative)
    _, Ar, okA = reduce_track(A); assert okA and is_reduced_nonneg(Ar)
    out = {}
    for side in sides:
        # head derivative B from two small s
        s1, s2 = Fr(1, 10 ** 6 + 3), Fr(1, 10 ** 7 + 19)
        def head(s): return wexp(a0 + side * s)[:len(w0)]
        B1 = [(h - w) / s1 for h, w in zip(head(s1), w0)]
        B2 = [(h - w) / s2 for h, w in zip(head(s2), w0)]
        assert B1 == B2
        Bv = [Fr(0)] * (1 + n) + B1
        PA = apply_ops(ops, A); PB = apply_ops(ops, Bv)
        Fv = [Fr(0)] * (N + 1); Fv[0] = Fr(1); Fv[i1] = Fr(1)
        UFm, UFs = dot(PA, Fv), dot(PB, Fv)
        assert UFm == 4 * p * q and UFs == (0 if side == 1 else 2 * q)
        rows = []
        for i in range(1, N + 1):
            if i == i1: continue
            rows.append(('E%d' % i, PA[i], PB[i]))
            rows.append(('F-E%d' % i, UFm - PA[i], UFs - PB[i]))
        rows.append(('F-Et', UFm, UFs - q))
        assert all(cm >= 0 for _, cm, _ in rows)
        assert all(cs >= 0 for _, cm, cs in rows if cm == 0)
        kap = max(-cs / cm for _, cm, cs in rows if cm > 0)
        if side == 1: assert Fr(1, 4 * p) <= kap <= Fr(1, 2 * p)
        else: assert Fr(-1, 4 * p) <= kap <= 0
        strict = kap > Fr(side, 4 * p)
        res = dict(kappa=kap, strict=strict, certs=[])
        if not strict:
            out[side] = res; continue
        cbeta = kap * PA[i1] + PB[i1]
        # explicit threshold s0 from the bounds in REFEREE.md: beta_f > phi/2 and square >= 0 for 0 < s < s0
        cR = abs(B1[-1])   # R = 1/q + B1[-1]*s exactly
        if side == 1:
            K0 = -cbeta + 2 * (N - 1) * p * q * kap + (cR + 2 * q) * (1 - 2 * p * kap)
            gap = (4 * p * kap - 1) / (2 * q); halfphi = 2 * p * q * kap
        else:
            K0 = -cbeta + (N - 1) * q * (1 + 2 * p * kap) + (cR + 2 * q) * (-2 * p * kap)
            gap = (1 + 4 * p * kap) / (2 * q); halfphi = q * (1 + 2 * p * kap)
        s0 = gap / (max(K0, 0) + halfphi)
        s0 = min(s0, 2 * gap * q / (2 * q * q + 1))      # square bound: s*(2q gap) - 2q^2 s^2 >= 0
        res['s0'] = s0
        sl = [Fr(1, 1009), Fr(3, 10007), Fr(1, 4003)]
        k = 1
        while Fr(1, k) >= s0: k = 2 * k + 1
        sl.append(Fr(1, k)); sl.append(Fr(2, 2 * k + 1))
        for s in (svals or sl):
            z = a0 + side * s; lam = Fr(1, 2 * q) + kap * s; mu = kap * s
            wz = wexp(z); hd, tl = wz[:len(w0)], wz[len(w0):]
            assert hd == [w + s * bb for w, bb in zip(w0, B1)]   # head exactly affine
            qs = q * s; assert tl[0] == qs
            nt = sum(1 for t in tl if t == qs)
            R = hd[-1]                                           # tail = WE(R, qs), R = last head entry
            assert tl == wexp2(R, qs) and sum(t * t for t in tl) == R * qs
            rp = R - nt * qs; assert tl[nt:] == wexp2(qs, rp)
            V = [lam * b] + [lam * x for x in bs] + hd
            U = apply_ops(ops, V)
            assert U == [Fv[t] / (2 * q) + mu * PA[t] + s * PB[t] for t in range(N + 1)]
            phi = U[0] - U[i1]
            assert phi == (4 * p * q * kap * s if side == 1 else 2 * q * s * (1 + 2 * p * kap))
            heads = [t for t in range(1, N + 1) if t != i1]
            assert all(0 <= U[t] <= phi for t in heads)
            assert phi / 2 <= qs <= phi
            tailbig = 2 * qs > phi
            hb = [t for t in heads if 2 * U[t] > phi]
            nn = nt + 1
            if tailbig and (len(hb) + nn) % 2: nn += 1
            v = U + [qs] * nn                                    # enlarged vector
            tidx = list(range(N + 1, N + 1 + nn))
            bigs = hb + (tidx if tailbig else [])
            odd = False
            if len(bigs) % 2:
                assert not tailbig and qs == phi / 2
                bigs = bigs + [tidx[0]]; odd = True
            beta0 = v[i1]
            for a_, b_ in zip(bigs[0::2], bigs[1::2]):
                A_, B_, be = v[a_], v[b_], v[i1]
                v2 = refl(v, i1, a_, b_)
                assert v2[a_] == phi - B_ and v2[b_] == phi - A_ and v2[i1] == be + phi - A_ - B_
                assert v2[0] - v2[i1] == phi
                v = v2
            betaf = v[i1]
            assert all(0 <= v[t] <= phi / 2 for t in range(1, len(v)) if t != i1)
            sq = dot(v, v)
            # explicit O(s) bounds (REFEREE.md, item 1)
            if side == 1:
                Kc = -cbeta + 2 * (N - 1) * p * q * kap + (abs((R - Fr(1, q)) / s) + 2 * q) * (1 - 2 * p * kap)
                lowb = (4 * p * kap - 1) / (2 * q) - Kc * s
                lows = s * (4 * p * kap - 1) + s * s * (4 * p * q * kap ** 2 - 2 * q * q)
            else:
                Kc = -cbeta + (N - 1) * q * (1 + 2 * p * kap) + (abs((R - Fr(1, q)) / s) + 2 * q) * (-2 * p * kap)
                lowb = (1 + 4 * p * kap) / (2 * q) - Kc * s
                lows = s * (1 + 4 * p * kap) + s * s * (4 * p * q * kap ** 2 - 2 * q * q)
            assert betaf >= lowb and sq >= lows
            ok = is_reduced_nonneg(v) and sq >= 0 and betaf > phi / 2
            if s < s0: assert ok, ('certificate fails below explicit s0', s, s0)
            # independent cross-check on the TRUE vector
            Vt = [lam * b] + [lam * x for x in bs] + wz
            lam2 = lam - s * s / 1000
            Vt2 = [lam2 * b] + [lam2 * x for x in bs] + wz
            pk1, pk2 = packs(Vt), packs(Vt2)
            res['certs'].append(dict(s=s, ok=ok, odd=odd, nbig_head=len(hb), betaf_minus_lowb=float(betaf - lowb),
                                     sq=float(sq), pack=pk1, pack_below=pk2))
        out[side] = res
    return out

def enum_classes(permax):
    """abstract residual classes (b; b_1>=...>=b_n>=1), q>=2, per=2(p+q)<=permax, vol=4pq."""
    res = []
    for per in range(6, permax + 1, 2):
        h = per // 2
        for q in range(2, h):
            p = h - q
            if p <= q or gcd(p, q) != 1: continue
            vol = 4 * p * q
            for b in range(1, per + 1):
                S1, S2 = 3 * b - per, b * b - vol
                if S1 < 0 or S2 < 0: continue
                def parts(rem1, rem2, mx):
                    if rem1 == 0:
                        if rem2 == 0: yield []
                        return
                    for x in range(min(mx, rem1), 0, -1):
                        if x * x > rem2: continue
                        if x * rem1 < rem2: break      # sum of squares <= x*rem1
                        for r in parts(rem1 - x, rem2 - x * x, x): yield [x] + r
                for bs in parts(S1, S2, b - 1):
                    res.append((b, bs, p, q))
    return res

if __name__ == '__main__':
    permax = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    classes = enum_classes(permax)
    extra = [(p + 2 * q, [p] + [q] * 4, p, q) for (p, q) in [(7, 2), (9, 2), (11, 3), (13, 3), (17, 4), (16, 5)]]
    seen = set(); tot = good = nstrictR = nstrictL = 0; nodd = 0; nkhalf = 0; fails = []
    minbeta = None
    for (b, bs, p, q) in classes + extra:
        key = (b, tuple(bs), p, q)
        if key in seen: continue
        seen.add(key)
        r = analyse(b, bs, p, q)
        if r is None: continue
        tot += 1
        for side in (1, -1):
            rr = r[side]
            if side == 1 and rr['kappa'] == Fr(1, 2 * p): nkhalf += 1
            if rr['strict']:
                if side == 1: nstrictR += 1
                else: nstrictL += 1
            for c in rr['certs']:
                nodd += c['odd']
                if not (c['pack'] and not c['pack_below']) or (c['s'] < rr['s0'] and not c['ok']): fails.append((key, side, c))
                if not c['ok']: print('  (certificate not yet valid at s=%s > s0=%s, as expected)' % (c['s'], rr['s0']))
        print(key, 'kR=%s kL=%s' % (r[1]['kappa'], r[-1]['kappa']),
              'odd-case used:', any(c['odd'] for c in r[1]['certs']), flush=True)
    print('classes with W~F:', tot, ' strict right:', nstrictR, ' strict left:', nstrictL,
          ' kappa+=1/2p:', nkhalf, ' odd-pairing uses:', nodd)
    print('failures:', len(fails))
    for f in fails[:10]: print(f)
