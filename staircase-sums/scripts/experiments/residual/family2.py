"""Family (p+4; p, 2^4), p odd: Theorem Q certificate with adaptive DP range (onset grows with p)."""
import sys, json, time
from multiprocessing import Pool
from certq import certify, R
from ech import per_vol, convex_weights
def one(p):
    sys.path.insert(0, R)
    from certify import watchdog; watchdog(2500)
    V = [(0, 4), (p - 6, 4), (p + 2, 2), (p + 2, 0)] if p > 7 else [(0, 4), (1, 4), (9, 2), (9, 0)]
    b, bs = convex_weights(V); vol = 8 * p; per = 2 * p + 4
    mp, np_, k = (p - 1) // 2, 1, (3 * p - 1) // 2
    TD = 2 * vol - per + 1 + 4 * vol + 40
    while True:
        try:
            r = certify(V, b, list(bs), p, 2, mp, np_, k, TD=TD); break
        except AssertionError:
            TD = int(TD * 1.4)
            if TD > 2600: return dict(p=p, status='onset not found by TD=2600')
    r.update(p=p, V=V); return r
if __name__ == '__main__':
    with Pool(3) as P:
        for r in P.imap(one, [15, 17, 19, 21, 23]):
            print(json.dumps(r), flush=True)
