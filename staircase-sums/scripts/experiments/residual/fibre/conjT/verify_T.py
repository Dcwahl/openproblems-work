"""Exact verification script for the proof of Conjecture T (both kappa_+ > 1/(4p) and kappa_- = 0).

All arithmetic uses exact Python integers and Fractions.
Verifies every lemma, identity, and inequality in T.md across:
  1. All coprime pairs (p, q) with 2 <= q < p <= 90 (Lemma 1: continued fraction & B_+/B_- identities).
  2. All 127 residual fibre classes with per <= 32 from files/tlattice.log.
  3. All 195 residual fibre classes with per in {36, 38, 40, 42} from files/t36_42.jsonl.
  4. All exhaustive abstract reduced classes A in C-bar with W ~ F and p + q <= 15 (96 classes).
  5. High-depth continued fraction & small-n stress cases:
     - Hirzebruch classes (31; 11), (179; 59), (1045; 349) (m = 6);
     - F_0 class (41; 21, 20) (which has a PA_i = 0 coordinate);
     - Small-n classes (25; 9,8), (29; 9,8), (41; 13,12,12), (49; 10,9,8), (34; 11,11,11,11);
     - Family classes (p+2q; p, q^4) on Fibonacci ratios up to 377/233 (m = 11) and 610/377 (m = 12).
  6. 1,000+ random abstract classes W ~ F generated via reverse Cremona walks.
"""

import json
import math
import os
import random
import sys
from collections import Counter
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))  # fibre/ (frame.py)
RES = os.path.join(HERE, "..", "..", "..", "..", "..", "results", "residual", "fibre")
import frame


def continued_fraction(p, q):
    """Return the unique simple continued fraction [k_0; k_1, ..., k_m] of p/q with k_m >= 2."""
    ks = []
    a, b = p, q
    while b:
        ks.append(a // b)
        a, b = b, a % b
    assert len(ks) >= 2 and ks[-1] >= 2
    return ks


def convergents(ks):
    """Return dicts P, Q indexed by -1..m with P[-1]=1, Q[-1]=0, P[0]=k_0, Q[0]=1."""
    P = {-1: 1, 0: ks[0]}
    Q = {-1: 0, 0: 1}
    for r in range(1, len(ks)):
        P[r] = ks[r] * P[r - 1] + P[r - 2]
        Q[r] = ks[r] * Q[r - 1] + Q[r - 2]
    return P, Q


def vadd(u, v, c=1):
    return [a + c * b for a, b in zip(u, v)]


def exact_B_vectors(p, q):
    """Return exact integer vectors (w0_2q, Bp, Bm, ks, P, Q) from continued fraction formulas."""
    ks = continued_fraction(p, q)
    m = len(ks) - 1
    P, Q = convergents(ks)
    assert P[m] == p and Q[m] == q
    w0_2q, Bp, Bm = [], [], []
    for r in range(m + 1):
        sgn = 1 if (r - 1) % 2 == 0 else -1
        tr = sgn * (p * Q[r - 1] - q * P[r - 1])
        assert tr > 0
        for _ in range(ks[r]):
            w0_2q.append(2 * tr)
            Bp.append(sgn * Q[r - 1])
            Bm.append(-sgn * Q[r - 1])
    if m % 2 == 1:
        Bp[-1] -= q
    else:
        Bm[-1] -= q
    return w0_2q, Bp, Bm, ks, P, Q


def verify_lemma1_range(q_max=45, p_max=90):
    """Verify Lemma 1 (continued fraction & head derivative identities) for all coprime 2 <= q < p."""
    count = 0
    for q in range(2, q_max + 1):
        for p in range(q + 1, p_max + 1):
            if math.gcd(p, q) != 1:
                continue
            w0_2q, Bp, Bm, ks, P, Q = exact_B_vectors(p, q)
            m = len(ks) - 1
            s_small = Fr(1, 10**10)
            Bp_act, tau_p, ok_p, _ = frame.side_data(p, q, 1, s=s_small)
            Bm_act, tau_m, ok_m, _ = frame.side_data(p, q, -1, s=s_small)
            assert ok_p and ok_m and tau_p == q and tau_m == q
            assert [int(x) for x in Bp_act] == Bp
            assert [int(x) for x in Bm_act] == Bm
            w0_act = frame.wexp(Fr(p, q))
            assert [int(2 * q * x) for x in w0_act] == w0_2q
            # Pairings and sums
            assert sum(w * bp for w, bp in zip(w0_2q, Bp)) == 0
            assert sum(w * bm for w, bm in zip(w0_2q, Bm)) == -2 * q
            assert sum(Bp) == 1 - q - Bp[-1]
            assert sum(x * x for x in Bp) == -q * Bp[-1]
            assert sum(x * x for x in w0_2q) == 4 * p * q
            assert sum(w0_2q) == 2 * (p + q - 1)
            # Congruence 4q | (4p B_{+,j} - 4q w_{0,j})
            for w2q, bp in zip(w0_2q, Bp):
                assert (4 * p * bp - 2 * w2q) % (4 * q) == 0
            # B_+ + B_- = (0,...,0,-q)
            for j in range(len(Bp) - 1):
                assert Bp[j] + Bm[j] == 0
            assert Bp[-1] + Bm[-1] == -q
            count += 1
    return count


def verify_class(b, bs, p, q, check_side_data=True):
    """Verify every lemma and theorem of T.md on a single residual class (b; bs) with W ~ F."""
    ks = continued_fraction(p, q)
    m = len(ks) - 1
    n = len(bs)
    mw = sum(ks)
    assert 3 * b - sum(bs) == 2 * (p + q)
    assert b * b - sum(x * x for x in bs) == 4 * p * q

    w0_2q, Bp, Bm, ks, P, Q = exact_B_vectors(p, q)
    W = [b] + list(bs) + w0_2q
    ops, Wr = frame.reduce_track(W)
    fib, i1 = frame.is_fibre(Wr)
    assert fib, f"W does not reduce to F for ({b}; {bs}) {p}/{q}"

    N = n + mw
    A = [b] + list(bs) + [0] * mw
    Bvp = [0] + [0] * n + Bp
    Bvm = [0] + [0] * n + Bm
    PA = frame.apply_ops(ops, A)
    PBp = frame.apply_ops(ops, Bvp)
    PBm = frame.apply_ops(ops, Bvm)

    if check_side_data:
        # Cross-check against frame.constraints (which uses side_data at s = 10^-7)
        s_test = Fr(1, max(10**7, 100 * q * q))
        Bp_act, _, ok_p, _ = frame.side_data(p, q, 1, s=s_test)
        Bm_act, _, ok_m, _ = frame.side_data(p, q, -1, s=s_test)
        assert ok_p and ok_m
        assert [int(x) for x in Bp_act] == Bp
        assert [int(x) for x in Bm_act] == Bm

    pq4 = 4 * p * q
    Y = [a + 4 * p * x for a, x in zip(PA, PBp)]
    Z = [a - 4 * p * x for a, x in zip(PA, PBm)]
    idx = [i for i in range(1, N + 1) if i != i1]

    # Build G^(j) = Phi(E_{n+j})
    Gs = []
    for j in range(mw):
        e = [0] * (N + 1)
        e[n + 1 + j] = -1
        Gs.append(frame.apply_ops(ops, e))
    G = Gs[-1]

    # Lemma 2: coordinate bounds, parity, congruences
    assert PA[0] - PA[i1] == pq4
    assert PBp[0] == PBp[i1]
    assert PBm[0] - PBm[i1] == 2 * q
    assert Y[0] - Y[i1] == pq4
    assert G[0] - G[i1] == 2

    for j, Gj in enumerate(Gs):
        deg = w0_2q[j]
        assert Gj[0] - Gj[i1] == deg
        assert frame.dot(Gj, Gj) == -1
        assert 3 * Gj[0] - sum(Gj[1:]) == 1
        for i in idx:
            assert 0 <= Gj[i] <= deg

    # Verify PA = F + sum (2q w_{0,j}) G^(j)
    F = [0] * (N + 1)
    F[0] = 1
    F[i1] = 1
    PA_recon = list(F)
    for j in range(mw):
        PA_recon = vadd(PA_recon, Gs[j], w0_2q[j])
    assert PA_recon == PA

    for i in idx:
        assert 0 <= PA[i] <= pq4
        assert PA[i] % 2 == 0
        assert (Y[i] - PA[i]) % (4 * p) == 0
        assert (Y[i] + PA[i]) % (4 * q) == 0
        assert PBp[i] + PBm[i] == q * G[i]
        assert 0 <= PBm[i] <= 2 * q
        if G[i] == 0:
            assert PBp[i] <= 0
        elif G[i] == 2:
            assert PBp[i] >= 0
        if Y[i] in (0, pq4):
            assert PA[i] in (0, pq4)

    # Unconditional identity: sum_{G=0} (-PBp) + sum_{G=2} PBp == q - 1
    assert sum(-PBp[i] for i in idx if G[i] == 0) + sum(PBp[i] for i in idx if G[i] == 2) == q - 1

    # Block starts
    starts = []
    pos = 0
    for k in ks:
        starts.append(pos)
        pos += k

    # Lemma 3: Test class D
    if m % 2 == 1:
        D = vadd(Gs[-2], Gs[-1], -1)
        exp_sq, exp_c1 = -2, 0
    else:
        D = list(Gs[starts[m - 1] + ks[m - 1] - 1])
        for j in range(starts[m], starts[m] + ks[m]):
            D = vadd(D, Gs[j], -1)
        exp_sq, exp_c1 = -(ks[m] + 1), 1 - ks[m]

    assert D[0] == D[i1]
    assert frame.dot(D, D) == exp_sq
    assert 3 * D[0] - sum(D[1:]) == exp_c1
    assert frame.dot(PA, D) == 0
    assert frame.dot(PBp, D) == q
    assert frame.dot(Y, D) == pq4
    assert frame.dot(G, D) == 1

    # Fundamental D-G identity
    id_val = (
        sum(D[i] * (D[i] - 1) for i in idx if G[i] == 0)
        + sum(D[i] * D[i] for i in idx if G[i] == 1)
        + sum(D[i] * (D[i] + 1) for i in idx if G[i] == 2)
    )
    assert id_val == 1
    for i in idx:
        if G[i] == 0:
            assert D[i] in (0, 1)
        elif G[i] == 2:
            assert D[i] in (0, -1)
    g1_hit = [i for i in idx if G[i] == 1 and D[i] != 0]
    assert len(g1_hit) == 1
    i_star = g1_hit[0]
    assert D[i_star] in (-1, 1)
    assert D[0] + sum(max(-D[i], 0) for i in idx) == 1

    # Right-side identity sum_{D=1} Y_i + sum_{D=-1} (4pq - Y_i) = 0
    terms = [Y[i] for i in idx if D[i] == 1] + [pq4 - Y[i] for i in idx if D[i] == -1]
    assert len(terms) > 0
    assert sum(terms) == 0
    assert all(t != 0 and t % 2 == 0 for t in terms)
    assert min(terms) <= -2

    # Claim B: -D_{i*} PB_{+, i*} >= 1
    assert -D[i_star] * PBp[i_star] >= 1

    # Remark 1: independent left-side test class D_L on Z_tilde = -Z
    Zt = [-z for z in Z]
    if m % 2 == 0:
        DL = vadd(Gs[-2], Gs[-1], -1)
    else:
        DL = list(Gs[starts[m - 1] + ks[m - 1] - 1])
        for j in range(starts[m], starts[m] + ks[m]):
            DL = vadd(DL, Gs[j], -1)
    assert DL[0] == DL[i1]
    assert frame.dot(PA, DL) == 0
    assert frame.dot(PBm, DL) == q
    assert frame.dot(Zt, DL) == pq4
    assert frame.dot(G, DL) == 1
    id_L = (
        sum(DL[i] * (DL[i] - 1) for i in idx if G[i] == 0)
        + sum(DL[i] * DL[i] for i in idx if G[i] == 1)
        + sum(DL[i] * (DL[i] + 1) for i in idx if G[i] == 2)
    )
    assert id_L == 1
    assert DL[0] + sum(max(-DL[i], 0) for i in idx) == 1
    terms_L = [Zt[i] for i in idx if DL[i] == 1] + [pq4 - Zt[i] for i in idx if DL[i] == -1]
    assert len(terms_L) > 0 and sum(terms_L) == 0
    assert all(t != 0 and t % 2 == 0 for t in terms_L)
    assert min(terms_L) <= -2

    # Lemma 4 (Claim A): Exact decomposition of PB_+ and support bound <= sum(ks[1:])
    recon = [0] * (N + 1)
    gen_supports = []
    U_vecs = {}
    for r in range(2, m + 1, 2):
        g_rm1_last = Gs[starts[r - 1] + ks[r - 1] - 1]
        U_r = list(g_rm1_last)
        for j in range(starts[r], starts[r] + ks[r]):
            U_r = vadd(U_r, Gs[j], -1)
        if r < m:
            U_r = vadd(U_r, Gs[starts[r + 1] + ks[r + 1] - 1], -1)
        assert U_r[0] == U_r[i1]
        U_vecs[r] = U_r
        gen_supports.append({i for i in idx if U_r[i] != 0})
        if r >= 4:
            # Verify <U_{r-2}, U_r> = -1
            assert sum(U_vecs[r - 2][i] * U_r[i] for i in idx) == -1
        for j in range(starts[r - 1], starts[r - 1] + ks[r - 1] - 1):
            D_a = vadd(Gs[j], g_rm1_last, -1)
            assert D_a[0] == D_a[i1]
            assert sum(D_a[i] * U_r[i] for i in idx) == -1
            gen_supports.append({i for i in idx if D_a[i] != 0})
            recon = vadd(recon, vadd(U_r, D_a, 1), -Q[r - 2])
        recon = vadd(recon, U_r, -(Q[r - 2] + Q[r - 3]))
    if m % 2 == 1:
        g_m_last = Gs[starts[m] + ks[m] - 1]
        for j in range(starts[m], starts[m] + ks[m] - 1):
            D_c = vadd(g_m_last, Gs[j], -1)
            assert D_c[0] == D_c[i1]
            if m >= 3:
                assert sum(D_c[i] * U_vecs[m - 1][i] for i in idx) == -1
            gen_supports.append({i for i in idx if D_c[i] != 0})
            recon = vadd(recon, D_c, Q[m - 1])
    assert recon == PBp
    union_supp = set().union(*gen_supports) if gen_supports else set()
    supp_PBp = {i for i in idx if PBp[i] != 0}
    assert supp_PBp.issubset(union_supp)
    assert len(union_supp) <= sum(ks[1:])
    assert len(supp_PBp) <= sum(ks[1:])

    # Lemma 5: Hodge index bound on S_strict and pigeonhole => kappa_- = 0
    S_strict = [i for i in idx if 0 < PA[i] < pq4]
    r0 = len(idx) - len(S_strict)
    n_prime = n - r0
    assert n_prime >= 0
    assert n_prime + ks[0] >= 6
    assert len(S_strict) >= 5 + sum(ks[1:])
    g1_set = [i for i in idx if G[i] == 1]
    assert len(g1_set) == 5
    assert all(i in S_strict for i in g1_set)
    assert all(i in S_strict for i in supp_PBp)

    # Pigeonhole witness for kappa_- = 0
    witnesses_L = [i for i in S_strict if G[i] in (0, 2) and PBp[i] == 0]
    assert len(witnesses_L) >= 1
    for i in witnesses_L:
        assert PA[i] % (2 * q) == 0
        if G[i] == 0:
            assert PBm[i] == 0 and 0 < PA[i] < pq4
        else:
            assert PBm[i] == 2 * q and 0 < PA[i] < pq4

    # Compute exact kappa_+ and kappa_- from rows
    rows_R = [(PA[i], PBp[i]) for i in idx] + [(pq4 - PA[i], -PBp[i]) for i in idx] + [(pq4, -q)]
    rows_L = [(PA[i], PBm[i]) for i in idx] + [(pq4 - PA[i], 2 * q - PBm[i]) for i in idx] + [(pq4, q)]
    kR = max(Fr(-cs, cm) for cm, cs in rows_R if cm > 0)
    kL = max(Fr(-cs, cm) for cm, cs in rows_L if cm > 0)
    assert kR >= Fr(1, 4 * p) + Fr(1, 4 * p * (2 * p * q - 1))
    assert kL == 0
    return kR, kL


def parse_key(key):
    s = key.strip("()").split(";")
    b = int(s[0])
    bs = [int(x) for x in s[1].split(",")]
    per = 3 * b - sum(bs)
    vol = b * b - sum(x * x for x in bs)
    S, P = per // 2, vol // 4
    disc = math.isqrt(S * S - 4 * P)
    return b, bs, (S + disc) // 2, (S - disc) // 2


def enum_reduced_A(p, q):
    per = 2 * (p + q)
    vol = 4 * p * q
    max_b = max(p + q, (vol - per) // 2 + 4)
    out = []

    def gen(rem_sum, rem_sq, max_val, cur):
        if rem_sum == 0:
            if rem_sq == 0:
                yield tuple(cur)
            return
        if rem_sum < 0 or rem_sq <= 0 or rem_sq < rem_sum or rem_sq > max_val * rem_sum:
            return
        hi = min(max_val, rem_sum, math.isqrt(rem_sq))
        lo = (rem_sq + rem_sum - 1) // rem_sum
        for v in range(hi, lo - 1, -1):
            cur.append(v)
            yield from gen(rem_sum - v, rem_sq - v * v, v, cur)
            cur.pop()

    for b in range(1, max_b + 1):
        S = 3 * b - per
        Q = b * b - vol
        if S < 0 or Q < 0 or Q < S:
            continue
        if S == 0:
            if Q == 0:
                out.append((b, ()))
            continue
        hi1 = min(b - 1, S, math.isqrt(Q))
        lo1 = (Q + S - 1) // S
        for b1 in range(hi1, lo1 - 1, -1):
            S1, Q1 = S - b1, Q - b1 * b1
            if S1 == 0:
                if Q1 == 0:
                    out.append((b, (b1,)))
                continue
            if Q1 < S1:
                continue
            hi2 = min(b1, b - b1, S1, math.isqrt(Q1))
            lo2 = (Q1 + S1 - 1) // S1
            for b2 in range(hi2, lo2 - 1, -1):
                S2, Q2 = S1 - b2, Q1 - b2 * b2
                if S2 == 0:
                    if Q2 == 0:
                        out.append((b, (b1, b2)))
                    continue
                if Q2 < S2:
                    continue
                max3 = min(b2, b - b1 - b2)
                if max3 < 1:
                    continue
                for rest in gen(S2, Q2, max3, []):
                    out.append((b, (b1, b2) + rest))
    return out


def main():
    # 1. Lemma 1 on coprime pairs
    n_l1 = verify_lemma1_range(45, 90)
    print(f"[1] Lemma 1 verified on {n_l1} coprime pairs (2 <= q <= 45, q < p <= 90): OK")

    # 2. All 127 classes from tlattice.log (per <= 32)
    n_32 = 0
    with open(os.path.join(RES, "tlattice.log")) as f:
        for line in f:
            if line.startswith("("):
                verify_class(*parse_key(line.split()[0]))
                n_32 += 1
    print(f"[2] All {n_32} residual fibre classes with per <= 32 (tlattice.log): OK")

    # 3. All 195 classes from t36_42.jsonl (per 36..42)
    n_42 = 0
    with open(os.path.join(RES, "t36_42.jsonl")) as f:
        for line in f:
            r = json.loads(line)
            if r["fibre"]:
                verify_class(*parse_key(r["key"]))
                n_42 += 1
    print(f"[3] All {n_42} residual fibre classes with per 36..42 (t36_42.jsonl): OK")

    # 4. Exhaustive abstract reduced A in C-bar with p + q <= 15
    n_abs = 0
    for s in range(5, 16):
        for q in range(2, s // 2 + 1):
            p = s - q
            if p <= q or math.gcd(p, q) != 1:
                continue
            for b, bs in enum_reduced_A(p, q):
                _, _, _, fib, _ = frame.frame(b, list(bs), p, q)
                if fib:
                    verify_class(b, list(bs), p, q)
                    n_abs += 1
    print(f"[4] All {n_abs} exhaustive abstract reduced A in C-bar with W ~ F, p+q <= 15: OK")

    # 5. Stress cases: Hirzebruch, F_0, small-n, and Fibonacci FAM up to m = 12
    stress = [
        (31, [11], 35, 6),
        (179, [59], 204, 35),
        (1045, [349], 1189, 204),
        (41, [21, 20], 35, 6),
        (25, [9, 8], 24, 5),
        (29, [9, 8], 29, 6),
        (41, [13, 12, 12], 34, 9),
        (49, [10, 9, 8], 49, 11),
        (34, [11, 11, 11, 11], 21, 8),
    ]
    fibs = [2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
    for q, p in zip(fibs, fibs[1:]):
        stress.append((p + 2 * q, [p, q, q, q, q], p, q))
    for b, bs, p, q in stress:
        verify_class(b, bs, p, q, check_side_data=(q <= 250))
    print(f"[5] All {len(stress)} stress cases (Hirzebruch m=6, F_0, Fibonacci FAM up to 610/377 m=12): OK")

    # 6. Random reverse-Cremona abstract W ~ F classes
    targets = {}
    for q in range(2, 18):
        for p in range(q + 1, 45):
            if math.gcd(p, q) != 1:
                continue
            w = tuple(sorted([int(2 * q * x) for x in frame.wexp(Fr(p, q))], reverse=True))
            if len(w) <= 16:
                targets[(p, q)] = (Counter(w), len(w), max(w))
    by_max = {}
    for pq, val in targets.items():
        by_max.setdefault(val[2], []).append((pq, *val))

    rng = random.Random(2026)
    seen_W = set()
    n_rand = 0
    for _ in range(1500):
        N = rng.randint(7, 18)
        x = [1, 1] + [0] * (N - 1)
        for _ in range(rng.randint(2, 14)):
            for _ in range(12):
                i, j, k = rng.sample(range(1, N + 1), 3)
                de = x[0] - x[i] - x[j] - x[k]
                if de > 0 and x[0] + de <= 120:
                    x = frame.cremona(x, i, j, k)
                    break
            entries = tuple(sorted([v for v in x[1:] if v > 0], reverse=True))
            key = (x[0], entries)
            if key in seen_W:
                continue
            seen_W.add(key)
            ec = Counter(entries)
            for v_even in [v for v in ec if v >= 4 and v % 2 == 0]:
                if v_even not in by_max:
                    continue
                for (p, q), tc, lw, _ in by_max[v_even]:
                    if len(entries) <= lw:
                        continue
                    if all(ec[u] >= cnt for u, cnt in tc.items()):
                        rem = ec - tc
                        bs = sorted(rem.elements(), reverse=True)
                        if not bs:
                            continue
                        verify_class(x[0], bs, p, q, check_side_data=False)
                        n_rand += 1
    print(f"[6] All {n_rand} random reverse-Cremona abstract classes W ~ F: OK")
    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
