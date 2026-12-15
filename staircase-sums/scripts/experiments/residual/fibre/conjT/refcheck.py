"""Referee's independent checker for T.md (Theorem T, Lemmas 1-5, Remark 1).
Does NOT import verify_T.py. Own Cremona reduction (different tie-breaking from frame.py),
own weight expansions, own rows. frame.constraints is used only for the final comparison of kappa_+-.
Exact integers / Fractions only.
Usage: python3 refcheck.py OUT.jsonl classesXX.json ... ;  or  python3 refcheck.py OUT.jsonl --extra
"""
import sys, os, json, resource, time
from fractions import Fraction as Fr
from collections import Counter

resource.setrlimit(resource.RLIMIT_AS, (2 * 1024**3, 2 * 1024**3)) if sys.platform != 'darwin' else None
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))  # fibre/ (frame.py)
import frame  # only frame.constraints, for comparison
T0 = time.time()

# ---------- continued fractions, weight expansions ----------
def cf(p, q):
    ks = []
    while q:
        ks.append(p // q); p, q = q, p % q
    return ks

def wexp(z):
    """weight expansion of a positive rational z (list of Fractions)"""
    a, b, out = Fr(z), Fr(1), []
    while b > 0:
        k = a // b; out += [b] * int(k); a, b = b, a - k * b
    return out

def wexp_trunc(z, L):
    a, b, out = Fr(z), Fr(1), []
    while b > 0 and len(out) < L:
        k = a // b; out += [b] * int(min(k, L - len(out))); a, b = b, a - k * b
    return out

def blocks(p, q):
    """CF data: ks, P, Q, t (t_r for r=-1..m+1), block index of each head position"""
    ks = cf(p, q); m = len(ks) - 1
    P = {-1: 1, 0: ks[0]}; Q = {-1: 0, 0: 1}
    for r in range(1, m + 1):
        P[r] = ks[r] * P[r - 1] + P[r - 2]; Q[r] = ks[r] * Q[r - 1] + Q[r - 2]
    assert P[m] == p and Q[m] == q
    t = {r: (-1) ** ((r - 1) % 2) * (p * Q[r - 1] - q * P[r - 1]) for r in range(0, m + 1)}
    t[-1] = p; t[m + 1] = 0
    blk = []
    for r in range(m + 1):
        blk += [r] * ks[r]
    return ks, m, P, Q, t, blk

def B_formula(p, q):
    ks, m, P, Q, t, blk = blocks(p, q)
    mw = len(blk)
    Bp = [(-1) ** ((r - 1) % 2) * Q[r - 1] for r in blk]
    Bm = [-x for x in Bp]
    if m % 2 == 1: Bp[-1] -= q
    else: Bm[-1] -= q
    return Bp, Bm

def B_direct(p, q):
    """head derivatives from exact weight expansions at a0 +- s for two tiny s (checks affinity)."""
    a0 = Fr(p, q); w0 = wexp(a0); mw = len(w0); out = []
    for side in (1, -1):
        Bs = []
        for s in (Fr(1, 10**6 * q * p + 7), Fr(1, 10**7 * q * p + 3)):
            w = wexp_trunc(a0 + side * s, mw + 1)
            head, tail0 = w[:mw], w[mw]
            Bs.append(([(x - y) / s for x, y in zip(head, w0)], tail0 / s))
        assert Bs[0] == Bs[1], 'head not affine'
        assert Bs[0][1] == q, 'tail does not start with qs'
        out.append([int(x) for x in Bs[0][0]])
    return out

# ---------- lattice ----------
def dot(x, y): return x[0] * y[0] - sum(a * b for a, b in zip(x[1:], y[1:]))
def c1(x): return 3 * x[0] - sum(x[1:])
def refl(x, i, j, k):
    de = x[0] - x[i] - x[j] - x[k]
    y = list(x); y[0] += de; y[i] += de; y[j] += de; y[k] += de
    return y

def reduce_mine(W):
    """own reduction: three largest entries, ties broken by LARGEST position (frame.py uses smallest)."""
    x = list(W); ops = []
    while True:
        if any(v < 0 for v in x[1:]): return ops, x, False
        idx = sorted(range(1, len(x)), key=lambda t: (-x[t], -t))[:3]
        i, j, k = idx
        if x[0] - x[i] - x[j] - x[k] >= 0: break
        ops.append((i, j, k)); x = refl(x, i, j, k)
    nz = [t for t in range(1, len(x)) if x[t]]
    fib = x[0] == 1 and len(nz) == 1 and x[nz[0]] == 1
    return ops, x, (nz[0] if fib else False)

def Phi(ops, x):
    for o in ops: x = refl(x, *o)
    return x

def check_class(key, p, q, b, bs, stats):
    rec = {'key': key, 'p': p, 'q': q}
    n = len(bs); ks, m, P, Q, t, blk = blocks(p, q); mw = len(blk); N = n + mw
    w2q = [2 * t[r] for r in blk]
    W = [b] + list(bs) + w2q
    A = [b] + list(bs) + [0] * mw
    assert dot(W, W) == 0 and c1(W) == 2 and dot(A, A) == 4 * p * q and c1(A) == 2 * (p + q)
    ops, Wr, i1 = reduce_mine(W)
    if not i1:
        rec['fibre'] = False; return rec
    rec['fibre'] = True; pq4 = 4 * p * q
    F = [0] * (N + 1); F[0] = 1; F[i1] = 1
    assert Phi(ops, W) == F
    I = [i for i in range(1, N + 1) if i != i1]
    # Lemma 1
    Bp, Bm = B_formula(p, q)
    assert [Bp, Bm] == B_direct(p, q), 'Lemma 1(2)'
    assert sum(x * x for x in w2q) == pq4
    Bpc = [0] * (n + 1) + Bp; Bmc = [0] * (n + 1) + Bm
    assert dot(Bpc, W) == 0 and dot(Bmc, W) == 2 * q
    assert c1(Bpc) == q - 1 + Bp[-1]
    assert all((4 * p * Bp[j] - 4 * t[blk[j]]) % (4 * q) == 0 for j in range(mw))
    # G^(j), PA, PB
    def e(i):
        v = [0] * (N + 1); v[i] = -1; return v
    Gs = [Phi(ops, e(n + 1 + j)) for j in range(mw)]
    for j in range(mw):
        assert dot(Gs[j], Gs[j]) == -1 and c1(Gs[j]) == 1 and dot(Gs[j], F) == w2q[j]
        for k in range(j):
            assert dot(Gs[j], Gs[k]) == 0
        for i in I:
            assert 0 <= Gs[j][i] <= w2q[j], 'Lemma 2(1)'
    G = Gs[-1]
    assert all(G[i] in (0, 1, 2) for i in I) and sum(1 for i in I if G[i] == 1) == 5, 'Lemma 2(2)'
    PA = Phi(ops, A); PBp = Phi(ops, Bpc); PBm = Phi(ops, Bmc)
    lin = lambda coefs: [sum(c * g[i] for c, g in zip(coefs, Gs)) for i in range(N + 1)]
    assert PA == [f + x for f, x in zip(F, lin(w2q))]
    assert PBp == lin([-x for x in Bp]) and PBm == lin([-x for x in Bm])
    for i in I:
        assert 0 <= PA[i] <= pq4
        assert (PA[i] == 0) == all(g[i] == 0 for g in Gs)
        assert (PA[i] == pq4) == all(g[i] == w for g, w in zip(Gs, w2q))
    Y = [a + 4 * p * x for a, x in zip(PA, PBp)]
    Zt = [4 * p * x - a for a, x in zip(PA, PBm)]      # Z~ = -Z
    for i in I:
        assert PA[i] % 2 == 0 and Y[i] % 2 == 0 and Zt[i] % 2 == 0
        assert (Y[i] - PA[i]) % (4 * p) == 0 and (Y[i] + PA[i]) % (4 * q) == 0, 'Lemma 2(4)'
        assert (Zt[i] + Y[i]) % pq4 == 0
        if Y[i] % pq4 == 0 or Zt[i] % pq4 == 0:
            assert PA[i] in (0, pq4), 'Lemma 2(4) consequence'
    assert dot(Y, F) == pq4 and dot(Zt, F) == pq4
    assert [a + b for a, b in zip(PBp, PBm)] == [q * g for g in G]
    assert dot(PBp, G) == Bp[-1] and c1(PBp) == q - 1 + Bp[-1]
    # rows and kappas (own)
    def kappa(PB, phi):
        best = Fr(-1, 4 * p) if phi else Fr(1, 4 * p)   # tail row
        arg = ('tail',)
        rows = []
        for i in I:
            rows.append(('E', i, PA[i], PB[i])); rows.append(('F-E', i, pq4 - PA[i], phi - PB[i]))
        for (nm, i, cm, cs) in rows:
            assert cm >= 0
            if cm == 0:
                assert cs >= 0, 'infeasible row'; continue
            v = Fr(-cs, cm)
            if v > best: best, arg = v, (nm, i, cm)
        return best, arg
    kR, argR = kappa(PBp, 0); kL, argL = kappa(PBm, 2 * q)
    gap = Fr(1, 4 * p * (2 * p * q - 1))
    # test classes D (Lemma 3) and D_L (Remark 1); block-index helpers
    def pos(r, c):  # 1-based c within block r -> index into Gs
        return sum(ks[:r]) + c - 1
    def comb(coefs):  # dict Gs-index -> coefficient
        v = [0] * (N + 1)
        for j, c in coefs.items():
            v = [a + c * g for a, g in zip(v, Gs[j])]
        return v
    def Dodd():
        return comb({pos(m, ks[m] - 1): 1, pos(m, ks[m]): -1})
    def Deven():
        d = {pos(m - 1, ks[m - 1]): 1}
        for s in range(1, ks[m] + 1): d[pos(m, s)] = -1
        return comb(d)
    D = Dodd() if m % 2 == 1 else Deven()
    DL = Deven() if m % 2 == 1 else Dodd()
    out = {}
    for name, DD, V, PB, phi in (('D', D, Y, PBp, 0), ('DL', DL, Zt, PBm, 2 * q)):
        assert dot(DD, F) == 0 and dot(PA, DD) == 0 and dot(PB, DD) == q and dot(G, DD) == 1, name
        assert dot(V, DD) == pq4
        if (name == 'D') == (m % 2 == 1):
            assert dot(DD, DD) == -2 and c1(DD) == 0
        else:
            assert dot(DD, DD) == -(ks[m] + 1) and c1(DD) == 1 - ks[m]
        assert DD[0] == DD[i1]
        quad = sum(DD[i] * DD[i] - DD[i] * (1 - G[i]) for i in I)
        assert quad == 1, (name, 'quadratic identity')
        assert all(DD[i] in (-1, 0, 1) for i in I)
        assert all(DD[i] in (0, 1) for i in I if G[i] == 0) and all(DD[i] in (0, -1) for i in I if G[i] == 2)
        star = [i for i in I if G[i] == 1 and DD[i] != 0]
        assert len(star) == 1
        Dm = sum(1 for i in I if DD[i] == -1)
        assert DD[0] + Dm == 1
        summ = [V[i] for i in I if DD[i] == 1] + [pq4 - V[i] for i in I if DD[i] == -1]
        assert sum(summ) == 0 and all(x != 0 and x % 2 == 0 for x in summ)
        for i in I:
            if DD[i]: assert 0 < PA[i] < pq4
        # witness row
        best = None
        for i in I:
            if DD[i] == 1 and V[i] <= -2:
                v = Fr(-PB[i], PA[i]); best = max(best, v) if best is not None else v
            if DD[i] == -1 and pq4 - V[i] <= -2:
                v = Fr(PB[i] - phi, pq4 - PA[i]); best = max(best, v) if best is not None else v
        base = Fr(1, 4 * p) if phi == 0 else Fr(-1, 4 * p)
        assert best is not None and best >= base + gap, (name, 'witness')
        out[name] = (best, DD, star[0])
    assert kR >= Fr(1, 4 * p) + gap and kR >= out['D'][0]
    assert kL >= Fr(-1, 4 * p) + gap and kL >= out['DL'][0]
    # T(2) and Lemmas 2(6), 3(5), 4, 5
    assert all(0 <= PBm[i] <= 2 * q for i in I), 'Lemma 2(6) bounds'
    assert sum(-PBp[i] for i in I if G[i] == 0) + sum(PBp[i] for i in I if G[i] == 2) == q - 1
    istar = out['D'][2]
    assert -D[istar] * PBp[istar] >= 1, 'Lemma 3(5)'
    supp = [i for i in I if PBp[i] != 0]
    sk = sum(ks[1:])
    assert len(supp) <= sk, 'Lemma 4'
    strict = [i for i in I if 0 < PA[i] < pq4]
    assert len(strict) >= 5 + sk, 'Lemma 5'
    assert set(supp) <= set(strict)
    assert kL == 0, 'T(2)'
    # T(2)'s witness: i in strict, G in {0,2}, PB+ = 0
    wit = [i for i in strict if G[i] in (0, 2) and PBp[i] == 0]
    assert wit
    for i in wit:
        assert PA[i] % (2 * q) == 0
    # compare with frame.py (different reduction => different Phi; kappa must agree)
    _, wR, _ = frame.constraints(b, bs, p, q, 1); _, wL, _ = frame.constraints(b, bs, p, q, -1)
    assert wR[0] == kR and wL[0] == kL, ('frame mismatch', wR, kR, wL, kL)
    stats['n_strict_minus_bound'][len(strict) - 5 - sk] += 1
    stats['supp_minus_bound'][len(supp) - sk] += 1
    stats['m'][m] += 1
    stats['n'][n] += 1
    stats['D_witness_is_argmax'][out['D'][0] == kR] += 1
    stats['DL_witness_is_argmax'][out['DL'][0] == kL] += 1
    rec.update(kR=str(kR), kL=str(kL), gapR=str(kR - Fr(1, 4 * p)), Dwit=str(out['D'][0]),
               DLwit=str(out['DL'][0]), m=m, N=N, moves=len(ops), same_Phi_as_frame=None)
    stats['min_gapR'] = min(stats.get('min_gapR', Fr(1)), kR - Fr(1, 4 * p))
    stats['min_DLgap'] = min(stats.get('min_DLgap', Fr(1)), out['DL'][0] + Fr(1, 4 * p))
    return rec

def extra_classes():
    """abstract residual classes with n <= 2 (not necessarily realised): A^2 = 4pq, c1 = 2(p+q)"""
    from math import gcd, isqrt
    out = []
    for b in range(2, 1200):
        for b1 in range(0, b):
            per = 3 * b - b1; vol = b * b - b1 * b1
            if per % 2 or vol % 4: continue
            s, pr = per // 2, vol // 4      # p+q, pq
            disc = s * s - 4 * pr
            if disc <= 0: continue
            r = isqrt(disc)
            if r * r != disc: continue
            p, q = (s + r) // 2, (s - r) // 2
            if q >= 2 and gcd(p, q) == 1: out.append(('(%d;%d)' % (b, b1), p, q, b, [b1]))
    for b in range(2, 160):
        for b1 in range(1, b):
            for b2 in range(1, b1 + 1):
                per = 3 * b - b1 - b2; vol = b * b - b1 * b1 - b2 * b2
                if per % 2 or vol % 4 or vol <= 0: continue
                s, pr = per // 2, vol // 4; disc = s * s - 4 * pr
                if disc <= 0: continue
                r = isqrt(disc)
                if r * r != disc: continue
                p, q = (s + r) // 2, (s - r) // 2
                if q >= 2 and gcd(p, q) == 1: out.append(('(%d;%d,%d)' % (b, b1, b2), p, q, b, [b1, b2]))
    return out

if __name__ == '__main__':
    outf = open(sys.argv[1], 'w')
    stats = {'n_strict_minus_bound': Counter(), 'supp_minus_bound': Counter(), 'm': Counter(), 'n': Counter(),
             'D_witness_is_argmax': Counter(), 'DL_witness_is_argmax': Counter()}
    cnt = Counter()
    if sys.argv[2] == '--extra':
        items = [(k, p, q, b, bs, 'extra') for (k, p, q, b, bs) in extra_classes()]
    else:
        items = []
        for fn in sys.argv[2:]:
            C = json.load(open(fn))
            for k, d in C.items():
                if d['q'] >= 2: items.append((k, d['p'], d['q'], d['b'], d['bs'], d['per']))
    for (k, p, q, b, bs, tag) in items:
        if time.time() - T0 > 840: print('TIMEOUT'); break
        rec = check_class(k, p, q, b, bs, stats)
        rec['per'] = tag
        cnt[(tag, rec['fibre'])] += 1
        if rec['fibre']: outf.write(json.dumps(rec) + '\n')
    for k in sorted(cnt, key=str): print(k, cnt[k])
    for k, v in stats.items(): print(k, dict(v) if isinstance(v, Counter) else v)
    print('time %.1fs' % (time.time() - T0))
