"""Census of residual classes with q >= 2, per <= 26 (classes26.json).

Per class:
  (6.3)  c_k(E(2q,2p)) <= c_k(X) for k < K, with c_k(X) from ech_convex (rigorous UPPER bounds), so a
         failure is a rigorous certificate; 'holds' is numerical for k < K.
  (a)    Proposition 5(a): some m with c_j(X) <= 2qm, j = last index of value m in N(a0).
  (b)    Proposition 5(b), general n: c_j(X) <= 2pn, j = last index of value n a0.
  line   if (b) fails: among tight indices k < K (c_k(X) <= 2q N_k(a0)), the one whose value just right
         of a0, N_k(z) = m' + n' z, has the largest slope n'/c_k. (This is the right derivative of the
         ECH lower bound max_k N_k(z)/c_k(X) at a0+.)
  Thm Q  certq.certify with that (m', n', k): exact (L) on [0, x0 + 2vol - 1] via lp.dp, onset, (R), (B).
  Cremona corroboration of c_X(z) = (m' + n' z)/c at 8 random z in (a0, a0 + min(eps1, 1/100)).
usage: census.py OUT.jsonl [minper maxper]"""
import os as _os; _ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', '..', '..'))  # staircase-sums/
import os, sys, json, random, time
sys.path.insert(0, _os.path.join(_ROOT, 'scripts/experiments/residual'))
from fractions import Fraction as Fr
from multiprocessing import Pool
import numpy as np
from certq import certify, R, last_index_val
sys.path.insert(0, R)
from ech import ech_convex
from cremona import lamK, packs, wexp

K = 2000


def ell_caps(q, p, K):
    M = 2 * int((2 * K * p * q) ** 0.5) + 2 * (p + q) + 10
    v = sorted(2 * (q * m + p * n) for m in range(M // (2 * q) + 2) for n in range(M // (2 * p) + 2)
               if 2 * (q * m + p * n) <= M)
    assert len(v) >= K
    return np.array(v[:K], dtype=np.int64)


def reps(p, q, V):
    """(m, n) >= 0 with q m + p n = V, sorted by n ascending"""
    return [((V - p * n) // q, n) for n in range(V // p + 1) if (V - p * n) % q == 0]


def eps1(p, q, mp, np_):
    """sup s such that the index of m' + n' z is unchanged on (a0, a0 + s): first crossing with
    another value m + n z coming from the other side."""
    a0 = Fr(p, q); v = mp + np_ * a0; best = None
    for n in range(0, int(2 * v) + 3):
        for m in range(0, int(2 * v) + 3):
            if n == np_:
                continue
            w = m + n * a0
            if (w < v and n > np_) or (w > v and n < np_):
                z = Fr(mp - m, n - np_)
                if z > a0 and (best is None or z < best):
                    best = z
    return best - a0 if best is not None else None


def work(item):
    key, d = item
    from certify import watchdog
    watchdog(2000)
    t0 = time.time()
    b, bs, p, q = d['b'], d['bs'], d['p'], d['q']
    V = [tuple(v) for v in d['Vs'][0]]
    a0 = Fr(p, q)
    c = ech_convex(b, list(bs), K, slack=12)
    cE = ell_caps(q, p, K)
    res = dict(key=key, per=d['per'], vol=d['vol'], p=p, q=q, nV=len(d['Vs']))
    bad = np.nonzero(cE > c)[0]
    if len(bad):
        res.update(status='fails63', k63=int(bad[0]), secs=round(time.time() - t0, 1))
        return res
    left = right = None
    for m in range(1, 80):
        j = last_index_val(p, q, m, 1)
        if j < K and c[j] <= 2 * q * m:
            left = (m, j); break
    for n in range(1, 80):
        j = last_index_val(p, q, p * n, q)
        if j < K and c[j] <= 2 * p * n:
            right = (n, j); break
    res.update(left=left, right=right)
    if left and right:
        res.update(status='prop5', secs=round(time.time() - t0, 1))
        return res
    # right-side line from tight indices
    best = None
    for k in range(1, K):
        if c[k] <= cE[k]:
            Vs = int(cE[k]) // 2
            j0 = int(np.searchsorted(cE, cE[k], side='left'))
            mp, np_ = reps(p, q, Vs)[k - j0]
            slope = Fr(np_, int(c[k]))
            if best is None or slope > best[0]:
                best = (slope, k, mp, np_, int(c[k]))
    slope, k, mp, np_, ck = best
    res.update(line=dict(k=k, mp=mp, np=np_, ck=ck, c=2 * (q * mp + p * np_)))
    if mp == 0 or ck != 2 * (q * mp + p * np_):
        res.update(status='open', why='line not of Thm Q type', secs=round(time.time() - t0, 1))
        return res
    r = None
    for mult in (4, 8, 14):
        try:
            r = certify(V, b, bs, p, q, mp, np_, k, TD=2 * d['vol'] - d['per'] + 1 + mult * d['vol'] + 40)
            break
        except AssertionError as ex:
            res['onset_retry'] = str(ex)
    if r is None:
        res.update(status='open', why='onset window not found', secs=round(time.time() - t0, 1))
        return res
    delta = np_ * p - mp * q
    s0 = Fr(delta, 2 * q * q * (q - 1) * mp)
    e1 = eps1(p, q, mp, np_)
    res.update(thmQ={kk: r[kk] for kk in ('delta', 'x0', 'TD', 'L', 'viol', 'minslack', 'agree', 'R', 'Lt', 'B')},
               s0=str(s0), eps1=str(e1))
    # Cremona corroboration
    random.seed(hash(key) % 1000)
    smax = min(e1, Fr(1, 100)) if e1 else Fr(1, 100)
    cr = []
    for _ in range(8):
        z = a0 + smax * Fr(random.randint(1, 10 ** 5), 10 ** 5 + random.randint(1, 99))
        lam, kk = lamK(z, c[:1200])
        ok, mv = packs(lam * b, [lam * x for x in bs] + wexp(z))
        cr.append((ok, lam == Fr(mp + np_ * z) / (2 * (q * mp + p * np_))))
    res['cremona'] = dict(packs=sum(o for o, _ in cr), on_line=sum(l for _, l in cr), n=len(cr))
    if r['L'] and r['R'] and r['agree'] and r['B'] and left and delta >= 1:
        res['status'] = 'thmQ'
    else:
        res['status'] = 'open'
        res['why'] = 'no left tight index' if not left else '(L) fails' if not r['L'] else 'other'
    res['secs'] = round(time.time() - t0, 1)
    return res


if __name__ == '__main__':
    out = sys.argv[1]
    lo, hi = int(sys.argv[2]), int(sys.argv[3])
    C = json.load(open(sys.argv[4]))
    items = sorted(((k, d) for k, d in C.items() if d['q'] >= 2 and lo <= d['per'] <= hi),
                   key=lambda t: (t[1]['per'], t[1]['p'], t[0]))
    print(len(items), 'classes', flush=True)
    with Pool(4) as P, open(out, 'w') as f:
        for res in P.imap(work, items):
            f.write(json.dumps(res) + '\n'); f.flush()
            print(res['key'], res['per'], '%d/%d' % (res['p'], res['q']), res['status'],
                  res.get('line', ''), res.get('thmQ', {}).get('L', ''), res.get('cremona', ''), res.get('why', ''),
                  flush=True)
