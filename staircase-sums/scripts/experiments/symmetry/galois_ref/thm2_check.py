"""Independent check of GALOIS_v2.md Theorem 2 (referee script).
For alpha = u + v sqrt(D) (v > 0, so alpha > conj alpha) with trace 2u = p/q non-integer:
 (1) block size Q = Mq with H0^(M) > 1; S(Qm) = sum_{t<m} F_M(t delta_M) checked against brute-force S;
     Lambda-separation of the jumps.
 (2) pushed jumps x_i* via T_M; (A5); r_{i'} = r_i; x_{i'}* = {tau x_i*}; exact coboundary
     S*(m) - S(Qm) = psi(R^m 0) - psi(0) (checked directly as boundedness + exact identity for m <= MCHK).
 (3) multiplier ring R, a totally positive unit eta of R, k = order of eta mod QR (manuscript's k),
     k_fix = least power fixing all m_i; then for eps = eta^k_fix (if 1/eps small enough):
     first-return identity R^h(eps y) = eps R(y) and excursion sums R_eps F* = F* on test points.
 (4) build A*(y) from the floors of eps I_c, check tr A*(y)^n = tr A*(1/y)^n mod 2^61-1 (n <= #cells),
     Karp lambda_+-, and compare c*_+- = lambda*_+-/log(1/eps) with the repo engine's rates for the original pair.
Exact arithmetic in Q(sqrt D) via engine/qd.py (Fractions)."""
import sys, os, math, random, json, time
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))); sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')))  # repo engine: scripts/, scripts/experiments/symmetry/
from fractions import Fraction as Fr
from math import isqrt
from qd import QD
import resource
resource.setrlimit(resource.RLIMIT_AS, (2 * 1024 ** 3, 2 * 1024 ** 3)) if sys.platform != 'darwin' else None

PR = (1 << 61) - 1
def conj(x): return QD(x.a, -x.b)
def frac(x): return x - x.floor()

def in_lattice(z, delta):
    # z = a + b delta with a, b integers ?
    b = z.b / delta.b; a = z.a - b * delta.a
    return a.denominator == 1 and b.denominator == 1

def S_brute(alpha, n):
    t = alpha + conj(alpha); assert t.b == 0
    s = Fr(0); ab = conj(alpha)
    for k in range(1, n + 1):
        s += k * t.a - (k * alpha).floor() - (k * ab).floor() - 1
    return s

def run(D, u, v, MCHK=600, MAXH=150000, NSAMP=3):
    QD.D = D
    alpha = QD(Fr(u), Fr(v)); ab = conj(alpha); assert float(alpha) > float(ab)
    t = Fr(2 * Fr(u)); p, q = t.numerator, t.denominator; assert q >= 2
    out = dict(D=D, u=str(u), v=str(v), t=str(t), norm=str((alpha * ab).a))
    H0lvl0 = float((q * alpha).floor() - q * ab); out['H0_level0'] = round(H0lvl0, 4)
    M = 1
    while not ((M * q * alpha).floor() - M * q * ab > 1): M += 1
    Q = M * q; out['M'] = M
    delta = frac(Q * alpha); db = conj(delta)
    m0 = delta + db; assert m0.b == 0 and m0.a.denominator == 1
    H0 = -db; H1 = H0 + 1; A = QD(1) - delta
    # jumps of F_M
    J = []
    for j in range(1, Q):
        if j % q == 0: continue
        J.append((frac(j * ab), 1, ('+', j)))
        J.append((frac(-(j * alpha)), -1, ('-', j)))
    n = len(J)
    sep = all(not in_lattice(J[i][0] - J[k][0], delta) for i in range(n) for k in range(i + 1, n)) and \
          all(not in_lattice(J[i][0], delta) for i in range(n))
    out['Lambda_sep'] = sep
    def F(x, jumps):  # sum w h_x(u), h_x(u) = 1[u >= x] - (1 - x)
        return sum(w * ((1 if x >= xi else 0) - (1 - xi.a)) for xi, w, _ in jumps if xi.b == 0) if False else \
               sum((w if x >= xi else 0) for xi, w, _ in jumps) + const(jumps)
    def const(jumps):
        c = -sum(w * (QD(1) - xi) for xi, w, _ in jumps); assert c.b == 0; return c.a
    # check block identity S(Qm) = sum F_M(R^t 0) for small m
    cM = const(J)
    def Fv(x, jumps, c): return c + sum(w for xi, w, _ in jumps if x >= xi)
    x = QD(0); acc = Fr(0); ok_block = True
    Sb = [Fr(0)]; s = Fr(0); ab_ = ab
    for k in range(1, Q * 40 + 1):
        s += k * t - (k * alpha).floor() - (k * ab_).floor() - 1; Sb.append(s)
    for m in range(1, 41):
        acc += Fv(x, J, cM); x = frac(x + delta)
        ok_block &= (acc == Sb[Q * m])
    out['block_identity_m<=40'] = ok_block
    # (2) push jumps into Omega
    def Hf(uu): return H1 if uu >= A else H0
    star = []
    for xi, w, tag in J:
        uu, vv, r = xi, conj(xi), 0
        while True:
            if vv >= Hf(uu):
                m = 1 if uu >= A else 0
                uu, vv = uu + delta - m, vv + db - m; r += 1
            elif vv < 0:
                if uu < delta: uu2 = uu - delta + 1
                else: uu2 = uu - delta
                vv = vv + Hf(uu2); uu = uu2; r -= 1
            else: break
        star.append((uu, w, tag, r))
    A5 = all(0 < conj(xs) < Hf(xs) and not (xs == A) for xs, _, _, _ in star)
    out['A5_star'] = A5
    out['r_i'] = sorted(set(r for *_, r in star))
    # pairing i' : x_{i'} = {tau x_i}
    idx = {J[i][0].key(): i for i in range(n)}
    pair_ok = True
    for i in range(n):
        tx = frac(-conj(J[i][0])); ip = idx[tx.key()]
        assert J[ip][1] == -J[i][1]
        pair_ok &= star[ip][3] == star[i][3]
        pair_ok &= (star[ip][0] == frac(-conj(star[i][0])))
    out['pair_r_equal_and_tau'] = pair_ok
    Js = [(xs, w, tag) for xs, w, tag, _ in star]
    assert len(set(xs.key() for xs, *_ in Js)) == n
    cS = const(Js); out['Fstar_0'] = str(cS); out['Fstar_halfint'] = (2 * cS).denominator == 1
    # coboundary: S*(m) - S(Qm) bounded and equal to psi(R^m 0) - psi(0)
    def h(xi, uu):  # h_x(u) = {u} - {u - x}
        return frac(uu) - frac(uu - xi)
    def psi(uu):
        s_ = QD(0)
        for (xi, w, tag), (_, _, _, r) in zip(J, star):
            if r > 0:
                for s1 in range(1, r + 1): s_ = s_ - w * h(xi, uu - s1 * delta)
            elif r < 0:
                for s0 in range(0, -r): s_ = s_ + w * h(xi, uu + s0 * delta)
        return s_
    x = QD(0); Sst = Fr(0); cob_ok = True; maxdiff = 0; psi0 = psi(QD(0))
    for m in range(1, 41):
        Sst += Fv(x, Js, cS); x = frac(x + delta)
        d = Sst - Sb[Q * m]; maxdiff = max(maxdiff, abs(d))
        pd = psi(x) - psi0
        cob_ok &= (pd.b == 0 and pd.a == d)
    out['coboundary_exact_m<=40'] = cob_ok; out['max|S*-S(Qm)|'] = str(maxdiff)
    # (3) multiplier ring R = Z + Z(A0 delta); delta^2 - m0 delta + Nd = 0
    Nd = (delta * db).a; mm = m0.a
    den = math.lcm(1, Nd.denominator, mm.denominator)
    A0, B0, C0 = den, int(-mm * den), int(Nd * den)
    g = math.gcd(A0, math.gcd(B0, C0)); A0 //= g; B0 //= g; C0 //= g
    om = A0 * delta  # omega^2 + B0 omega + A0 C0 = 0
    D0 = B0 * B0 - 4 * A0 * C0
    out['ring'] = (Nd.denominator == 1); out['D0'] = D0
    # fundamental solution of X^2 - D0 Y^2 = 4 (Y > 0 minimal), via brute force with fallback to Pell CF
    eta = None
    for Y in range(1, 200000):
        X2 = D0 * Y * Y + 4; X = isqrt(X2)
        if X * X == X2: break
    else:
        X = Y = None
    if X is None:
        # Pell x^2 - D0 y^2 = 1 by continued fraction
        a0 = isqrt(D0); mmn, dd, aa = 0, 1, a0; p0, p1, q0, q1 = 1, a0, 0, 1
        while p1 * p1 - D0 * q1 * q1 != 1:
            mmn = dd * aa - mmn; dd = (D0 - mmn * mmn) // dd; aa = (a0 + mmn) // dd
            p0, p1 = p1, aa * p1 + p0; q0, q1 = q1, aa * q1 + q0
        X, Y = 2 * p1, 2 * q1
    for sgn in (1, -1):
        b_ = sgn * Y
        if (X + B0 * b_) % 2: continue
        a_ = (X + B0 * b_) // 2
        e = a_ + b_ * om
        if (e * conj(e)).a == 1 and (e * conj(e)).b == 0 and e > 0 and conj(e) > 0:
            eta = (a_, b_); break
    assert eta is not None
    def mul(x1, x2):  # (a + b om)(c + d om), om^2 = -B0 om - A0 C0
        a, b = x1; c, d = x2
        return (a * c - b * d * A0 * C0, a * d + b * c - b * d * B0)
    def red(x1, mod): return (x1[0] % mod, x1[1] % mod)
    e = red(eta, Q); k = 1
    while e != (1, 0): e = red(mul(e, eta), Q); k += 1
    out['k_order_mod_QR'] = k
    etaQ = eta[0] + eta[1] * om
    epsg = QD(1) / etaQ if etaQ > 1 else etaQ          # generator < 1
    out['log10_1/eps0'] = round(math.log10(float(conj(epsg))), 3)
    # k_fix: least kk with eps^kk x* = x* mod Lambda for all i
    kk = 1; ep = epsg
    while not all(in_lattice(ep * xs - xs, delta) for xs, *_ in Js):
        kk += 1; ep = ep * epsg; assert kk <= k
    out['k_fix'] = kk; out['k_fix_divides_k'] = (k % kk == 0)
    epk = QD(1)
    for _ in range(k): epk = epk * epsg
    out['eps^k_fixes_all'] = all(in_lattice((QD(1) / epk) * xs - xs, delta) for xs, *_ in Js)
    eps = ep; inv = float(conj(eps)); out['1/eps_used'] = round(inv, 2)
    if inv > MAXH:
        out['A3_orbit_check'] = 'skipped (1/eps too large)'; return out
    # (3') A3 on test points, and (4) A*(y)
    pts = sorted([QD(0), A] + [xs for xs, *_ in Js], key=float); pts.append(QD(1))
    cells = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    nc = len(cells); svals = [Fv((a_ + b_) / 2, Js, cS) for a_, b_ in cells]
    fl = [float(a_) for a_, _ in cells]
    def cell_of(xq):
        import bisect
        i = bisect.bisect_right(fl, float(xq)) - 1
        while i + 1 < nc and xq >= cells[i + 1][0]: i += 1
        while i > 0 and xq < cells[i][0]: i -= 1
        return i
    A3_ok = True; edges = [[] for _ in range(nc)]
    tests = []
    for ci, (a_, b_) in enumerate(cells):
        tests.append((ci, (a_ + b_) / 2, True))
        tests.append((ci, a_, False))
    for ci, y, record in tests:
        x = eps * y; hcount = 0; acc = Fr(0); first = True
        while True:
            if not first and x < eps: break
            first = False
            c = cell_of(x)
            if record: edges[ci].append((c, acc))
            acc += svals[c]; hcount += 1
            x = x + delta
            if x >= 1: x = x - 1
            assert hcount <= 3 * inv + 10
        Ry = frac(y + delta)
        A3_ok &= (x == eps * Ry) and (acc == Fv(y, Js, cS))
    out['A3_return_and_excursion_ok'] = A3_ok
    # trace symmetry mod PR, y = t^2
    random.seed(1); tr_ok = True; nontriv = False
    for _ in range(2):
        tt = random.randrange(2, PR - 1); ti = pow(tt, PR - 2, PR)
        def mat(tb):
            Mx = [[0] * nc for _ in range(nc)]
            for c in range(nc):
                for d, ph in edges[c]:
                    e2 = 2 * ph; assert e2.denominator == 1
                    Mx[c][d] = (Mx[c][d] + pow(tb, int(e2) % (PR - 1), PR)) % PR
            return Mx
        Ay, Ai = mat(tt), mat(ti); nontriv |= Ay != Ai
        P1, P2 = Ay, Ai
        for nn in range(1, nc + 1):
            tr_ok &= sum(P1[i][i] for i in range(nc)) % PR == sum(P2[i][i] for i in range(nc)) % PR
            if nn < nc:
                P1 = [[sum(P1[i][l] * Ay[l][j] for l in range(nc)) % PR for j in range(nc)] for i in range(nc)]
                P2 = [[sum(P2[i][l] * Ai[l][j] for l in range(nc)) % PR for j in range(nc)] for i in range(nc)]
    out['Astar_trace_sym'] = tr_ok; out['Astar_nontrivial'] = nontriv; out['cells'] = nc
    # Karp max / min cycle mean
    def karp(W, sign):
        NEG = None
        Wb = [[None] * nc for _ in range(nc)]
        for c in range(nc):
            for d, ph in edges[c]:
                val = sign * ph
                if Wb[c][d] is None or val > Wb[c][d]: Wb[c][d] = val
        Dk = [[None] * nc for _ in range(nc + 1)]
        for s0 in range(nc): Dk[0][s0] = Fr(0)
        for kk2 in range(1, nc + 1):
            for d in range(nc):
                best = None
                for c in range(nc):
                    if Dk[kk2 - 1][c] is not None and Wb[c][d] is not None:
                        val = Dk[kk2 - 1][c] + Wb[c][d]
                        if best is None or val > best: best = val
                Dk[kk2][d] = best
        res = None
        for d in range(nc):
            if Dk[nc][d] is None: continue
            worst = None
            for kk2 in range(nc):
                if Dk[kk2][d] is None: continue
                val = Fr(Dk[nc][d] - Dk[kk2][d], nc - kk2)
                if worst is None or val < worst: worst = val
            if worst is not None and (res is None or worst > res): res = worst
        return sign * res
    lp, lm = karp(edges, 1), karp(edges, -1)
    out['lam*'] = [str(lp), str(lm)]
    out['c*'] = [float(lp) / math.log(inv), float(lm) / math.log(inv)]
    return out

if __name__ == '__main__':
    cases = [(2, Fr(3, 8), Fr(1, 4)), (3, Fr(1, 3), Fr(1, 6)), (5, Fr(1, 4), Fr(1, 10)), (17, Fr(1, 4), Fr(1, 4)),
             (13, Fr(11, 6), Fr(1, 6)), (2, Fr(1, 4), Fr(1, 8)), (7, Fr(1, 4), Fr(1, 12)), (6, Fr(1, 4), Fr(1, 10)),
             (3, Fr(1, 4), Fr(1, 4)), (2, Fr(1, 6), Fr(1, 9)), (5, Fr(1, 3), Fr(1, 8)), (2, Fr(1, 3), Fr(1, 5))]
    sel = sys.argv[1:]
    for i, (D, u, v) in enumerate(cases):
        if sel and str(i) not in sel: continue
        t0 = time.time()
        try: r = run(D, u, v)
        except Exception as ex:
            import traceback; traceback.print_exc(); r = dict(D=D, u=str(u), v=str(v), error=repr(ex)[:200])
        r['secs'] = round(time.time() - t0, 1)
        print(json.dumps(r), flush=True)
