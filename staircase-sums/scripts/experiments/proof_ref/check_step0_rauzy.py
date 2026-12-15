"""Referee-response checks for Steps 0, 1 and 6 (issues 1, 5, 6). Exact arithmetic in Q(sqrt D) via scripts/qd.py."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from fractions import Fraction as Fr
from math import gcd
from qd import QD
from renorm import Renorm
from certify import find_period, certify

def setup(p, q):
    D = p * p - 4 * q * q; QD.D = D
    a = QD(Fr(p, 2 * q), Fr(1, 2 * q)); ia = QD(Fr(p, q)) - a
    assert (a * ia - 1).sign() == 0
    return D, a, ia

# ---- issue 5: explicit F of Step 0 against brute-force S(n)
def step0(p, q, mmax=250):
    D, a, ia = setup(p, q)
    delta = (q * a).frac()
    F = lambda x: Fr((q + 1) * p, 2) + sum((x - j * ia).floor() - (x + j * a).floor() for j in range(1, q + 1))
    # brute force S(n) exactly
    S = [Fr(0)]
    for k in range(1, q * mmax + 1):
        S.append(S[-1] + ((k * a).frac() + (k * ia).frac() - 1).a)   # (k a).frac + (k/a).frac - 1 is rational
    # check value is rational exactly
    T = Fr(0); worst = 0
    for m in range(mmax + 1):
        assert S[q * m] == T, (p, q, m)
        if m < mmax: T += F((m * delta))
    for n in range(1, q * mmax + 1):
        worst = max(worst, abs(S[n] - S[q * (n // q)]))
    # jumps: -1 at {-ja}, +1 at {j/a}, j < q; j = q summand constant -p; distinct; mean 0
    pts = [(-(j * a)).frac() for j in range(1, q)] + [(j * ia).frac() for j in range(1, q)]
    distinct = len({x.key() for x in pts}) == 2 * (q - 1)
    jq_const = all(((x - q * ia).floor() - (x + q * a).floor()) == -p for x in [QD(Fr(i, 7)) for i in range(7)] + pts)
    mean = Fr((q + 1) * p, 2) - sum((j * ia + j * a).a for j in range(1, q + 1))  # int_0^1 floor(x+c) = c
    # jump sizes: F(x) - F(x-) at each point, x- approximated by x - eps with eps tiny rational
    eps = QD(Fr(1, 10 ** 30))
    jumps = [F(x) - F(x - eps) for x in pts]
    ok_j = jumps == [-1] * (q - 1) + [1] * (q - 1)
    halfZ = all((2 * F((t * delta).frac())).denominator == 1 for t in range(50))
    return dict(r='%d/%d' % (p, q), S_qm_match=True, max_tail=str(worst), tail_lt_q=worst < q, mean=str(mean),
                jumps_ok=ok_j, distinct=distinct, j_eq_q_const=jq_const, halfZ=halfZ)

# ---- issue 1: 2x2 Rauzy matrices on (e_n, l_n - e_n) over one period; rho unit of norm 1
def rho_unit(p, q):
    D, a, ia = setup(p, q)
    R = Renorm(p, q); n0, n1 = find_period(R, 4000); L = n1 - n0
    R = Renorm(p, q)
    for _ in range(n0): R.step()
    e0 = R.A; f0 = QD(1) - R.A       # normalised lengths at n0 (absolute scale 1 here)
    M = [[1, 0], [0, 1]]; scale = QD(1)
    for _ in range(L):
        A = R.A; B = QD(1) - A
        step = [[1, -1], [0, 1]] if A > B else [[1, 0], [-1, 1]]   # (A,B) -> (A-B,B) or (A,B-A)
        M = [[sum(step[i][k] * M[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        R.step(); scale = scale * R.lam
    e1 = R.A * scale; f1 = (QD(1) - R.A) * scale   # absolute lengths at n0 + L, relative to l_{n0} = 1
    detM = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    lin = (M[0][0] * e0 + M[0][1] * f0 - e1).sign() == 0 and (M[1][0] * e0 + M[1][1] * f0 - f1).sign() == 0
    rinv = scale                                  # l_{n0+L} / l_{n0}
    eig = (e1 - rinv * e0).sign() == 0 and (f1 - rinv * f0).sign() == 0
    tr = M[0][0] + M[1][1]
    charpoly_zero = (rinv * rinv - tr * rinv + 1).sign() == 0
    rho = QD(1) / rinv
    N = rho.a ** 2 - rho.b ** 2 * D
    cert = certify(p, q)
    same = [str(rho.a), str(rho.b)] == cert['rho_exact'] if cert['L'] == L else 'L lengthened (P=%d)' % (cert['L'] // L)
    return dict(r='%d/%d' % (p, q), n0=n0, L=L, M=M, detM=detM, lengths_linear=lin, eigvec=eig, charpoly=charpoly_zero,
                rho=repr(rho), N_rho=str(N), rho_eq_certify=same, cells=len(R.data))

# ---- issue 6: static cell boundaries (first backward hit in I_n of each x in X, plus exchange point) = renorm partition
def static_vs_recursive(p, q, levels=40, minlen=1e-5):
    D, a, ia = setup(p, q)
    delta = (q * a).frac(); df = float(delta)
    X = [QD(0)] + [(-(j * a)).frac() for j in range(1, q)] + [(j * ia).frac() for j in range(1, q)]
    R = Renorm(p, q); ell = QD(1); bad = 0; checked = 0
    while checked < levels and float(ell) > minlen:
        e = R.A * ell; ef = float(ell)
        U = {e.key(): e}
        for x in X:                      # first k >= 0 with {x - k delta} < ell: float search, exact confirmation
            yf = float(x); k = 0
            while yf >= ef - 1e-9:
                if abs(yf - ef) < 1e-9:
                    if (x - k * delta).frac() < ell: break
                yf -= df; k += 1
                if yf < 0: yf += 1
            y = (x - k * delta).frac()
            assert y < ell and all(not ((x - i * delta).frac() < ell) for i in range(max(0, k - 3), k))
            U[y.key()] = y
        stat = sorted(U.values(), key=float); stat.sort()
        rec = [u * ell for u in R.u[:-1]]
        checked += 1
        if len(stat) != len(rec) or any((s - t).sign() != 0 for s, t in zip(stat, rec)): bad += 1
        R.step(); ell = ell * R.lam
    return dict(r='%d/%d' % (p, q), levels=checked, mismatches=bad, cells=len(R.u) - 1, two_q=2 * q)

if __name__ == '__main__':
    rs = [(7, 2), (9, 2), (7, 3), (8, 3), (9, 4), (11, 5), (21, 10), (43, 7), (48, 5), (51, 25), (61, 9)]
    if 'static' not in sys.argv:
        print('== Step 0 (issue 5): explicit F vs brute-force S(n), exact')
        for p, q in rs: print(step0(p, q, 250 if q < 20 else 60))
        print('== Step 6 (issue 1): 2x2 Rauzy matrices, rho unit of norm 1')
        for p, q in rs: print(rho_unit(p, q))
    print('== Step 1 (issue 6): static cell boundaries == recursive (renorm.py) partition')
    for p, q in [(7, 2), (9, 2), (7, 3), (9, 4), (11, 5), (8, 3), (21, 10), (43, 7), (61, 9)]: print(static_vs_recursive(p, q, 200))
