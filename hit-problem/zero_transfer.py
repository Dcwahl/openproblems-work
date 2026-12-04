"""Six variables, degrees 33 and 35: the domain of Singer's transfer Tr_6 is a line, while Ext_A^{6,6+N} = 0.

  N = 33: dim (QP_6)_33 = 13102; (QP_6)_33^GL_6 is spanned by the class of one polynomial q (48 monomials)
  N = 35: dim (QP_6)_35 = 12642; (QP_6)_35^GL_6 is spanned by the class of one polynomial q (170 monomials)
Ext_A^{6,39} = Ext_A^{6,41} = 0: ext.py's minimal resolution, and independently H^6 of the lambda algebra in stems 33
and 35 (lambda_transfer.py). So in these degrees Tr_6 is the zero map on a nonzero space: it is not injective.

Everything is recomputed from scratch and written to data/ (CI checks the files are reproduced exactly):

  data/rank6_N_q.txt           q (spike.split_invariants)
  data/rank6_N_invariance.txt  for each generator g of GL_6 (swap, cycle, transvection): pairs (r, z), r >= 1, with
                               g(q) + q = sum Sq^r(x^z) EXACTLY. The elimination leaves monomials below the minimal
                               spike; each is written out by the chi-trick (chi_expand below). So the files make no use
                               of Singer's criterion.
  data/rank6_N_dual.txt        f: an A-annihilated element of H_N(BV_6) (divided-power basis) with f(q) = 1

verify_zero_transfer.py N checks the three files with no shared code.
Usage: python zero_transfer.py N   (N = 33 or 35; about 7 / 23 minutes, 2.5 / 4.5 GB)"""
import os, sys, time
from itertools import product
import spike
from hitlib import sq_terms, weight
from certificates import TrackedSpike, split, embed, write_blocks

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
K = 6
DIM = {33: 13102, 35: 12642}

def sq(r, z):
    return {tuple(a + c for a, c in zip(z, cs)) for cs in sq_terms(z, r)}

def chi_terms(U, s):
    """monomials of chi(Sq^s)(prod_{i in U} x_i): chi(Sq)(x) = x + x^2 + x^4 + ..., and chi(Sq) is multiplicative"""
    out = []
    for ts in product(range(8), repeat=len(U)):
        if sum(1 << t for t in ts) == len(U) + s:
            e = [0] * K
            for i, t in zip(U, ts): e[i] = 1 << t
            out.append(tuple(e))
    return out

def chi_expand(m):
    """pairs (r, z) with m = sum Sq^r(x^z) exactly, for a monomial m of one of two kinds, using the chi-trick
    u Sq^r(v) = sum_j Sq^j(chi(Sq^(r-j))(u) v), and Sq^r(v) = v^2 when r = deg v:
    (a) exactly one odd exponent: m = x_i y^2, deg y = d, d + 1 not a power of 2. With u = x_i, v = y, r = d:
        x_i y^2 = sum over 2^t <= d + 1 of Sq^(d + 1 - 2^t)(x_i^(2^t) y), since chi(Sq^s)(x_i) is x_i^(s+1) when
        s + 1 is a power of 2 and 0 otherwise;
    (b) exactly three odd exponents and none with binary digit 2: m = U w^4, U = x_a x_b x_c. With u = U, v = w^2,
        r = deg v: the j = 0 term chi(Sq^r)(U) v is a sum of monomials of kind (a), expanded in turn."""
    odd = [j for j in range(K) if m[j] % 2]
    if len(odd) == 1:
        i, y = odd[0], [a // 2 for a in m]
        d = sum(y)
        assert (d + 1) & d, "d + 1 is a power of 2"
        out, t = [], 1
        while t <= d + 1:
            z = list(y); z[i] += t
            out.append((d + 1 - t, tuple(z)))
            t *= 2
        return out
    if len(odd) == 3 and all(a % 4 in (0, 1) for a in m):
        v = [2 * (a // 4) for a in m]
        r = sum(v)
        out = []
        for j in range(r + 1):
            for c in chi_terms(odd, r - j):
                z = tuple(a + b for a, b in zip(v, c))
                out += chi_expand(z) if j == 0 else [(j, z)]
        return out
    raise AssertionError(f"no expansion for {m}")

def main(N):
    t0 = time.time()
    spike.SpikeHitSpace = TrackedSpike          # SplitSpike builds TrackedSpike pieces, which also keep certificates
    X = spike.SplitSpike(K, N, log=lambda s: print(s, flush=True) if s.startswith("P_") else None)
    print(f"dim (QP_6)_{N} = {X.dim_Q()}   ({time.time()-t0:.0f}s)", flush=True)
    assert X.dim_Q() == DIM[N]
    # the weight vectors below that of the minimal spike are exactly those of the two kinds chi_expand handles
    w0 = weight(spike.min_spike(N, K))
    assert all((w < w0) == (w[0] == 1 or (w[0] == 3 and w[1] == 0)) for w in spike.weight_vectors(N, K))
    qs = spike.split_invariants(X)
    print(f"dim (QP_6)_{N}^GL_6 = {len(qs)}   ({time.time()-t0:.0f}s)", flush=True)
    assert len(qs) == 1
    q = sorted(set(map(tuple, qs[0])))
    extra = {}
    def space(s):                               # SplitSpike drops sizes |J| whose QP piece is 0; rebuild if needed
        if s in X.sp: return X.sp[s]
        if s not in extra: extra[s] = TrackedSpike(s, N, positive=True)
        return extra[s]
    def certificate(terms):
        out = []
        for J, ts in split(terms).items():
            out += [(r,) + embed(J, z, K) for r, z in space(len(J)).hit_certificate(list(ts))]
        left = set()
        for e in terms: left ^= {e}
        for r, *z in out: left ^= sq(r, tuple(z))
        assert all(weight(e) < w0 for e in left)                 # only monomials below the spike are left
        for m in sorted(left): out += [(r,) + z for r, z in chi_expand(m)]
        chk = set()
        for e in terms: chk ^= {e}
        for r, *z in out: chk ^= sq(r, tuple(z))
        assert not chk
        return out, len(left)
    names = ["swap", "cycle", "transvection"]
    blocks = []
    for g in range(3):
        img = [m for e in q for m in spike.gl_images(e)[g]]
        cert, nleft = certificate(img + q)
        blocks.append((f"q {names[g]}", cert))
        print(f"g = {names[g]}: g(q) + q = sum of {len(cert)} Sq^r(x^z) "
              f"({nleft} monomials below the spike written out by the chi-trick)   ({time.time()-t0:.0f}s)", flush=True)
    v = X.coords(q)
    t = min((t for t in range(len(X.basis)) if v >> t & 1), key=lambda t: (len(X.basis[t][0]), t))
    J, c = X.basis[t]
    f = sorted(embed(J, e, K) for e in X.sp[len(J)].dual_functional(c))
    assert len(set(f) & set(q)) % 2 == 1
    print(f"q: {len(q)} monomials; f: {len(f)} monomials, f(q) = 1   ({time.time()-t0:.0f}s)", flush=True)
    write_blocks(os.path.join(DATA, f"rank6_{N}_q.txt"),
                 f"# Degree {N}, six variables: q, whose class spans (QP_6)_{N}^GL_6 (exponent vectors of x1..x6).\n"
                 f"# Written by zero_transfer.py; checked by verify_zero_transfer.py.\n", [("q", q)])
    write_blocks(os.path.join(DATA, f"rank6_{N}_invariance.txt"),
                 f"# Degree {N}, six variables. For each generator g of GL_6: lines 'r z1 ... z6' with\n"
                 f"# g(q) + q = sum Sq^r(x^z) exactly. Written by zero_transfer.py; checked by verify_zero_transfer.py.\n",
                 blocks)
    write_blocks(os.path.join(DATA, f"rank6_{N}_dual.txt"),
                 f"# Degree {N}, six variables: f, the set of monomials where the functional is 1 (equivalently an\n"
                 f"# element of H_{N}(BV_6) in the divided-power basis). It vanishes on all hit elements and f(q) = 1.\n"
                 f"# Written by zero_transfer.py; checked by verify_zero_transfer.py.\n", [("f", f)])
    print(f"OK   ({time.time()-t0:.0f}s)")

if __name__ == "__main__":
    main(int(sys.argv[1]))
