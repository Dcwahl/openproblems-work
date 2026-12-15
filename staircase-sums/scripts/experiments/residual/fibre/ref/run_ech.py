"""Referee driver 2: independent cross-checks of kappa_+- against
 (a) the ECH lower bound  L(z) = max_{k: c_k <= T} N_k(z)/c_k(X)  (exact capacities from repo lp.dp, own N_k),
 (b) Cremona packing tests (repo cremona.packs AND an own implementation) at lam_pred and just below.
Classes: all 10 Theorem Q classes + 20 random (seed 2026) Prop 5 classes from the census."""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json, time, random, bisect
sys.path.insert(0, _os.path.join(_ROOT, 'scripts'))
from certify import watchdog
watchdog(2500)
from fractions import Fraction as Fr
from math import lcm, floor
sys.path.insert(0, _os.path.join(_ROOT, 'scripts/experiments/residual'))
import lp
from cremona import packs as repo_packs
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from refcore import wexp

RR = _ROOT
C = {}
C.update(json.load(open(os.path.join(RR, 'scripts/experiments/residual/classes26.json'))))
C.update(json.load(open(_os.path.join(_ROOT, 'scripts/experiments/residual/classes32.json'))))
K = {json.loads(l)['key']: json.loads(l) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kappa_census.jsonl'))}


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


keys = [k for k, r in K.items() if r['lemF'] == 'F']
thq = [k for k in keys if K[k]['status'] == 'thmQ']
p5 = sorted(k for k in keys if K[k]['status'] == 'prop5')
random.seed(2026)
sample = thq + random.sample(p5, 20)
T = 600
svals_ech = [Fr(1, 1009), Fr(1, 10007), Fr(1, 100003)]
svals_pack = [Fr(1, 1009), Fr(1, 10007)]
fails = []
log = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ech_cross.log'), 'w')
for key in sample:
    t0 = time.time()
    d = C[key]; r = K[key]
    p, q, b, bs = d['p'], d['q'], d['b'], d['bs']
    a0 = Fr(p, q)
    best = lp.dp(d['Vs'][0], T)
    Kc = int(best[-1])
    caps = lp.caps_from_best(best, Kc)
    # sanity with second polygon of the same class, if any (capacities depend only on weights)
    if len(d['Vs']) > 1:
        best2 = lp.dp(d['Vs'][1], T)
        assert list(best2) == list(best), key
    kR, kL = Fr(r['kR']), Fr(r['kL'])
    lines = []
    for side, kap in ((1, kR), (-1, kL)):
        for s in svals_ech:
            z = a0 + side * s
            pred = Fr(1, 2 * q) + kap * s
            L, kb = ech_lower(z, caps)
            ok = (L == pred)
            over = L > pred
            lines.append('  side %+d s=%s ECH=%s pred=%s equal=%s EXCEEDS=%s k=%s c_k=%s' % (side, s, L, pred, ok, over, kb, caps[kb]))
            if over or not ok:
                fails.append((key, side, str(s), 'ech', str(L), str(pred)))
        for s in svals_pack:
            z = a0 + side * s
            pred = Fr(1, 2 * q) + kap * s
            w = wexp(z)
            res = []
            for lam in (pred, pred - s * s / 1000):
                a1 = repo_packs(lam * b, [lam * x for x in bs] + w)[0]
                a2 = own_packs(lam * b, [lam * x for x in bs] + w)
                res.append((a1, a2))
            ok = res[0] == (True, True) and res[1] == (False, False)
            lines.append('  side %+d s=%s packs(pred)=%s packs(pred - s^2/1000)=%s ok=%s' % (side, s, res[0], res[1], ok))
            if not ok:
                fails.append((key, side, str(s), 'pack', res))
    msg = '%s a0=%s status=%s kR=%s kL=%s K=%d time=%.1f\n' % (key, a0, r['status'], kR, kL, Kc, time.time() - t0) + '\n'.join(lines)
    print(msg, flush=True); log.write(msg + '\n'); log.flush()
print('FAILS', fails)
log.write('FAILS %s\n' % fails)
