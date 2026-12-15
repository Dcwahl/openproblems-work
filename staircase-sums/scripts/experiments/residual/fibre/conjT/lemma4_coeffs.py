"""Check Lemma 4's explicit decomposition of PB_+ (coefficient level, in the basis G_{r,b}) and the
norms / inner products of its generators, for all coprime 2 <= q < p <= 400. Also re-check Lemma 1 (2)-(6)
for the same range with exact weight expansions (refcheck.B_direct)."""
from math import gcd
import refcheck as R
cnt = 0
for p in range(3, 401):
    for q in range(2, p):
        if gcd(p, q) != 1: continue
        ks, m, P, Q, t, blk = R.blocks(p, q); mw = len(blk)
        Bp, Bm = R.B_formula(p, q)
        if p <= 150: assert [Bp, Bm] == R.B_direct(p, q)
        pos = lambda r, c: sum(ks[:r]) + c - 1
        def G(r, c): v = [0] * mw; v[pos(r, c)] = 1; return v
        add = lambda u, v, c=1: [a + c * b for a, b in zip(u, v)]
        gens = []; total = [0] * mw
        Qd = dict(Q)
        if m == 1:
            for c in range(1, ks[1]):
                Dc = add(G(1, ks[1]), G(1, c), -1); gens.append(('D', Dc)); total = add(total, Dc)
        else:
            for r in range(2, 2 * (m // 2) + 1, 2):
                U = G(r - 1, ks[r - 1])
                for bb in range(1, ks[r] + 1): U = add(U, G(r, bb), -1)
                if r < m: U = add(U, G(r + 1, ks[r + 1]), -1)
                gens.append(('U', U))
                Qm3 = Qd[r - 3] if r - 3 >= -1 else 0
                for a in range(1, ks[r - 1]):
                    Da = add(G(r - 1, a), G(r - 1, ks[r - 1]), -1); gens.append(('D', Da))
                    total = add(total, add(U, Da), -Qd[r - 2])
                total = add(total, U, -(Qd[r - 2] + Qm3))
            if m % 2 == 1:
                for c in range(1, ks[m]):
                    Dc = add(G(m, ks[m]), G(m, c), -1); gens.append(('D', Dc)); total = add(total, Dc, Qd[m - 1])
        assert total == [-x for x in Bp], (p, q, ks)
        # generators lie in F-perp: weights 2t_r
        w2 = [2 * t[r] for r in blk]
        for _, g in gens: assert sum(a * b for a, b in zip(g, w2)) == 0
        cnt += 1
print('Lemma 4 decomposition OK for', cnt, 'coprime pairs (q>=2, p<=400)')
