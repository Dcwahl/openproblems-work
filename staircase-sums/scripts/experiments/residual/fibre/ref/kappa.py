"""Referee: F-frame slopes kappa_+- computed in ORIGINAL coordinates.
For a residual class A = (b; b_i), a0 = p/q:
  W = (b; b_i, 2q w(a0)); reduce W (own reduction) -> must end at F = L - E_{i1}.
  Row classes in original coordinates: C_j = Phi^{-1}(E_j), D_j = W - C_j (= Phi^{-1}(F - E_j)), j != i1 head,
  and T = W - E_{tail1}.
  For each class E, E.V(z, lam) is evaluated with the TRUE weight expansion of z (head + tail), at
  lam = 1/2q + mu.  c_mu = E.A (exact), c_s = E.V(z,1/2q)/s computed at two s values (must agree).
kappa = max(-c_s/c_mu) over rows with c_mu > 0.
"""
from fractions import Fraction as Fr
from refcore import *


def V_of(b, bs, z, lam, N):
    w = wexp_trunc(z, N - len(bs) + 2)
    v = [lam * b] + [lam * x for x in bs] + w
    return v


def frame_classes(b, bs, p, q, check_exc=True):
    a0 = Fr(p, q)
    w0 = wexp(a0)
    W = [b] + list(bs) + [int(2 * q * x) for x in w0]
    assert all(2 * q * x == int(2 * q * x) for x in w0)
    assert pair(W, W) == 0 and c1(W) == 2
    st, ops, Wr = reduce_nonneg(W)
    N = len(W) - 1
    if st != 'reduced':
        return dict(W=W, status=st, Wr=Wr)
    # endpoint must be F
    nz = [i for i in range(1, N + 1) if Wr[i] != 0]
    isF = Wr[0] == 1 and len(nz) == 1 and Wr[nz[0]] == 1
    if not isF:
        return dict(W=W, status='reduced_not_F', Wr=Wr)
    i1 = nz[0]
    F = [0] * (N + 1); F[0] = 1; F[i1] = 1
    assert apply_inv(ops, F) == W
    classes = {}
    for j in range(1, N + 1):
        if j == i1:
            continue
        e = [0] * (N + 1); e[j] = -1
        C = apply_inv(ops, e)
        D = [x - y for x, y in zip(W, C)]
        classes['E%d' % j] = C
        classes['F-E%d' % j] = D
    if check_exc:
        for k, C in classes.items():
            assert is_exceptional(C), (k, C)
    return dict(W=W, status='F', ops=ops, i1=i1, N=N, classes=classes)


def rows(b, bs, p, q, side, fr, svals=(Fr(1, 10 ** 6 + 3), Fr(1, 10 ** 7 + 19))):
    a0 = Fr(p, q)
    W = fr['W']; N = fr['N']
    A = [b] + list(bs) + [0] * (N - len(bs))
    out = []
    for name, E in fr['classes'].items():
        cmu = pair(E, A)
        cs = []
        for s in svals:
            z = a0 + side * s
            V = V_of(b, bs, z, Fr(1, 2 * q), N)
            Eext = E + [0] * (len(V) - len(E))
            cs.append(pair(Eext, V) / s)
        assert cs[0] == cs[1], (name, cs)
        out.append((name, cmu, cs[0]))
    # tail row: T = W - E_{N+1}
    cs = []
    for s in svals:
        z = a0 + side * s
        V = V_of(b, bs, z, Fr(1, 2 * q), N)
        T = W + [0] * (len(V) - len(W))
        T[N + 1] += 1  # minus E_{N+1}: E_{N+1} has m = -1, so W - E has m_{N+1} = +1
        assert pair(T, T) == -1 and c1(T) == 1
        # check first tail entry equals q s
        assert V[N + 1] == q * s, (V[N + 1], q * s)
        cs.append(pair(T, V) / s)
    assert cs[0] == cs[1]
    out.append(('W-Etail', pair(W, A), cs[0]))
    return out


def kappa(rws):
    best = None
    for name, cmu, cs in rws:
        assert cmu >= 0, (name, cmu)
        if cmu == 0:
            assert cs >= 0, (name, cs)
            continue
        v = -cs / cmu
        if best is None or v > best[0]:
            best = (v, name)
    return best
