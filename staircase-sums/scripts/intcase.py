"""The integer case of CGHMP Conjecture 6.14: r = per^2/vol - 2 an integer >= 3, beta = per/vol not an integer.

d(T) = #{(m, n) >= 0 : m u + n v <= T} - (T^2 + per T)/(2 vol),  u + v = per,  u v = vol,  a = v/u,  a + 1/a = r.
For T = n per + j (PROOF_integer.md, Theorem 3, Lemma I.2):
    d((n+1) per + j) - d(n per + j) = F_j({n a}),
    F_j(y) = w + floor(eta - y) + floor(x + gamma) + eps (1 + floor(a {eta - x})) - beta j,
    x = {y + delta}, delta = {a} = 1 - 1/a, w = [y + delta >= 1], gamma = j (1 + a)/per, eta = gamma/a,
    eps = 1 - w + floor(eta - x) - floor(eta - y).
So each residue class of T mod per is a Birkhoff sum of the rotation by delta, and certify.py applies (renorm.GEN2).
usage: python intcase.py 6/4 10/20   (per/vol; prints exact lam+-, mu per residue class)"""
import sys
from fractions import Fraction as Fr
from qd import QD
def setupF(per, vol):
    r = Fr(per * per, vol) - 2; assert r.denominator == 1 and r >= 3, 'need per^2/vol - 2 an integer >= 3'; r = int(r)
    QD.D = r * r - 4; a = QD(Fr(r, 2), Fr(1, 2)); delta = a.frac(); beta = Fr(per, vol)
    assert a.floor() == r - 1 and delta == QD(1) - QD(1) / a
    def Fj(j):
        gamma = QD(j) * (a + 1) / per; eta = gamma / a
        def F(y):
            w = 1 if y + delta >= QD(1) else 0; x = (y + delta).frac()
            eps = 1 - w + (eta - x).floor() - (eta - y).floor()
            assert eps in (0, 1)
            return w + (eta - y).floor() + (x + gamma).floor() + eps * (1 + (a * (eta - x).frac()).floor()) - beta * j
        cands = {QD(0).key(): QD(0), (QD(1) - delta).key(): QD(1) - delta}
        for c in [eta, -gamma - delta, eta - delta] + [eta - QD(i) / a - delta for i in range(1, r)]:
            c = c.frac(); cands[c.key()] = c
        pts = sorted(cands.values(), key=float); pts.sort(); pts1 = pts + [QD(1)]
        vals = [F((pts1[i] + pts1[i + 1]) / 2) for i in range(len(pts))]
        mean = sum((vals[i] * (pts1[i + 1] - pts1[i]) for i in range(len(pts))), QD(0))
        jumps = [(pts[i], vals[i] - vals[i - 1]) for i in range(1, len(pts)) if vals[i] != vals[i - 1]]
        return F, pts, vals, mean, jumps
    return r, a, delta, beta, Fj
def uv(per, a):
    u = QD(per) / (a + 1); return u, a * u
def brute_d(per, vol, T, u, v):
    """Exact d(T) by counting lattice points column by column (QD floors)."""
    c = 0; n = 0
    while n * v <= T:
        c += 1 + ((T - n * v) / u).floor(); n += 1
    return c - Fr(T * T + per * T, 2 * vol)
def certify_class(per, vol, j):
    """Exact certificate (certify.py) and drift mu (mean_drift.py) for residue class j."""
    import renorm, certify, mean_drift
    r, a, delta, beta, Fj = setupF(per, vol)
    F, pts, vals, mean, jumps = Fj(j)
    if not jumps: return dict(j=j, flat=True)
    renorm.GEN2 = (QD.D, delta, jumps)
    try:
        c = certify.certify(0, 1); mu = mean_drift.drift(0, 1)
    finally:
        renorm.GEN2 = None
    return dict(j=j, lam_plus=c['lam_plus'], lam_minus=c['lam_minus'], mu=mu, status=c['status'], rho=c['rho'], cells=c['cells'])
if __name__ == '__main__':
    from certify import watchdog
    watchdog(3000)
    for pv in sys.argv[1:]:
        per, vol = map(int, pv.split('/'))
        for j in range(1, per):
            print(pv, certify_class(per, vol, j), flush=True)
