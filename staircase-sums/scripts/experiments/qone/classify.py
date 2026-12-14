"""Classify the lattice polygons with I = p >= 2 interior points and B = 2p+2 (polys_B2i2.json from polyenum.py):
for each: lattice width, smooth vertices (convex toric domain needs one), monotone placements, weight vectors
(monotone placements: ech.convex_weights; every placement: genweights.general_weights), W(p,j)-pattern,
and for the non-hyperelliptic ones the certificate (L),(R),(Lt) via Theorem G (certify of certify_q1_G.py),
cross-checked against the weight-free lattice-path DP (refG/lp_general.lp_cap) for small t."""
import os, sys, time, json, io, contextlib
H_ = os.path.dirname(os.path.abspath(__file__))
SS = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, SS)
sys.path.insert(0, os.path.join(SS, 'experiments', 'conj123'))
sys.path.insert(0, os.path.join(H_, '..', 'residual'))
sys.path.insert(0, os.path.join(H_, '..', 'residual'))
from certify import watchdog
watchdog(2000)
from polylib import *
from ech import convex_weights
from genweights import general_weights
import numpy as np
src = open(os.path.join(H_, '..', 'residual', 'certify_q1_G.py')).read().split('out = []')[0]
g = {'__file__': os.path.join(H_, '..', 'residual', 'certify_q1_G.py'), '__name__': 'cq1'}
exec(compile(src, 'certify_q1_G', 'exec'), g)
certify = g['certify']
from capformula import H as Hp
import lp_general
lp_cap = lp_general.lp_cap

TLP = int(sys.argv[1]) if len(sys.argv) > 1 else 24
data = json.load(open(os.path.join(H_, 'polys_B2i2.json')))
t0 = time.time()


def isW(p, b, bs):
    j = b - p - 2
    return j >= 0 and sorted(bs, reverse=True) == [p + j] + [2] * j + [1] * 4


def describe(V, p):
    V = hull([tuple(v) for v in V])
    B, A2, I = pick(V)
    assert I == p and B == 2 * p + 2 and A2 == 4 * p
    lw = lattice_width(V)
    pl = placements(V)
    mono = [(tuple(W), tuple(up)) for W, m, up in pl if m]
    wm = sorted({(lambda bw: (bw[0], tuple(bw[1])))(convex_weights([tuple(u) for u in up])) for _, up in mono})
    wg = sorted({(lambda bw: (bw[0], tuple(bw[1])))(general_weights([tuple(z) for z in W])) for W, m, up in pl})
    for b, bs in wm + wg:
        per, vol = 3 * b - sum(bs), b * b - sum(x * x for x in bs)
        assert (per, vol) == (2 * p + 2, 4 * p), (V, b, bs)
    return V, lw, pl, wm, wg


out = {'hyper': [], 'nonhyper': []}
print('=== hyperelliptic (width 2), B = 2p+2 ===')
for p_, L in sorted(data['hyper'].items(), key=lambda kv: int(kv[0])):
    p = int(p_)
    nsm = nmono = 0
    allW = True
    wset = set()
    lpok = True
    for V in L:
        V, lw, pl, wm, wg = describe(V, p)
        assert lw[0] == 2
        nsm += bool(pl)
        nmono += bool([1 for _, m, _ in pl if m])
        for b, bs in wm:
            wset.add((b, bs))
            allW &= isW(p, b, bs)
        if pl and p <= 4:            # weight-free sanity: cap <= H_p for t <= TLP
            W0 = pl[0][0]
            cap, _ = lp_cap([tuple(z) for z in W0], TLP)
            lpok &= all(cap[t] <= Hp(p, t) for t in range(TLP + 1))
    nonW = sorted(w for w in wset if not isW(p, *w))
    print('p=%2d: %2d classes, %2d with a smooth vertex (= convex toric domains), %2d with a monotone placement; '
          'monotone weight vectors: %d distinct, all W(p,j): %s %s; lattice-path cap <= H_p (t<=%d, p<=4): %s'
          % (p, len(L), nsm, nmono, len(wset), allW, ('non-W: %s' % nonW) if nonW else '', TLP, lpok if p <= 4 else '-'), flush=True)
    out['hyper'].append({'p': p, 'n': len(L), 'smooth': nsm, 'mono': nmono, 'weights': sorted([b] + list(bs) for b, bs in wset)})

print('\n=== non-hyperelliptic (width >= 3), B = 2p+2 ===')
allok = True
for p_, L in sorted(data['nonhyper'].items(), key=lambda kv: int(kv[0])):
    p = int(p_)
    for V in L:
        V, lw, pl, wm, wg = describe(V, p)
        rec = {'p': p, 'V': V, 'width': lw[0], 'smooth': len(smooth_vertices(V)), 'mono_weights': wm, 'gen_weights': wg}
        line = 'p=%d V=%s width=%d smooth vertices=%d' % (p, V, lw[0], len(smooth_vertices(V)))
        if not pl:
            print(line + '  -> no smooth vertex: not a convex toric domain')
            out['nonhyper'].append(rec); continue
        line += ' monotone weights=%s general weights=%s' % (wm, wg)
        # certificate: Theorem G with each weight vector found
        certs = []
        for b, bs in (wm + wg):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                ok = certify('(%d;%s)' % (b, ','.join(map(str, bs))), b, list(bs), p)
            certs.append((b, bs, ok, buf.getvalue().strip()))
        # weight-free check: lattice-path DP on every placement agrees with the cap of the first weight vector
        W0 = pl[0][0]
        capLP, _ = lp_cap([tuple(z) for z in W0], TLP)
        from capformula import cap_identity
        b, bs = (wm + wg)[0]
        capW, _, _ = cap_identity(b, list(bs), TLP)
        agree = np.array_equal(capLP, capW)
        ok = all(c[2] for c in certs) and agree
        allok &= ok
        rec.update({'certified': ok, 'lp_agrees': agree})
        print(line + '\n   lattice-path DP == Prop 1 cap for t<=%d: %s' % (TLP, agree))
        for c in certs:
            print('   ' + c[3])
        out['nonhyper'].append(rec)
print('\nall non-hyperelliptic convex toric domains certified:', allok, '[%.1fs]' % (time.time() - t0))
json.dump(out, open(os.path.join(H_, 'classify.json'), 'w'), default=str)
