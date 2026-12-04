"""Rank 6, internal degree 31: Singer's transfer Tr_6 is not injective there.

Everything is recomputed from scratch and written to data/ (CI checks the files are reproduced exactly):

  data/rank6_31_q.txt           q_1, q_2: a basis of the GL_6-invariants (QP_6)_31^GL_6 (spike.split_invariants)
  data/rank6_31_invariance.txt  for each q_i and each generator g of GL_6 (swap, cycle, transvection): pairs (r, z)
                                with g(q_i) + q_i = sum Sq^r(x^z) exactly. In degree 31 no monomial lies below the
                                minimal spike x^31, so no use is made of Singer's criterion.
  data/rank6_31_dual.txt        f_1, f_2: A-annihilated elements of H_31(BV_6) with (f_a(q_b)) = [[1, 1], [1, 0]]
  data/tr6_31_boundary.txt      z in Lambda^5, stem 32, with d z = phi_6(f_1 + f_2)
  data/tr6_31_cocycle.txt       a functional on Lambda^6, stem 31, vanishing on boundaries, equal to 1 on phi_6(f_1)
  data/tr6_31_kernel_boundary.txt  c in Lambda^5, stem 32, with d c = phi_6(z), for the much smaller representative z of
                                the kernel class in data/tr6_31_kernel_witness.txt (input, found by Gemini; checked here)

With e_1, e_2 the classes of the transfer's domain dual to [q_1], [q_2]: [f_1] = e_1 + e_2 and [f_2] = e_1. The
transfer gives Tr_6(e_1) = h_0^5 h_5 (nonzero) and Tr_6(e_2) = Tr_6([f_1 + f_2]) = 0. Independently of the transfer
formula, the domain has dimension 2 while Ext_A^{6,37} = F2 h_0^5 h_5 has dimension 1.
verify_rank6_31.py checks the three hit-problem files with no shared code. Usage: python degree31.py (about 10 min)"""
import os, sys, time
import spike
from certificates import TrackedSpike, split, embed, write_blocks
import lambda_transfer as LT

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
K, N = 6, 31

def main():
    t0 = time.time()
    spike.SpikeHitSpace = TrackedSpike          # SplitSpike builds TrackedSpike pieces, which also keep certificates
    X = spike.SplitSpike(K, N, log=lambda s: print(s, flush=True) if s.startswith("P_") else None)
    print(f"dim (QP_6)_31 = {X.dim_Q()}   ({time.time()-t0:.0f}s)", flush=True)
    assert X.dim_Q() == 9492
    qs = spike.split_invariants(X)
    print(f"dim (QP_6)_31^GL_6 = {len(qs)}   ({time.time()-t0:.0f}s)", flush=True)
    assert len(qs) == 2
    qs = [sorted(set(map(tuple, q))) for q in qs]
    # invariance certificates
    assert sorted(X.sp) == [1, 2, 3, 4, 5, 6]      # every support size has a nonzero QP piece in degree 31
    def certificate(terms):
        out = []
        for J, ts in split(terms).items():
            out += [(r,) + embed(J, z, K) for r, z in X.sp[len(J)].hit_certificate(list(ts))]
        return out
    names = ["swap", "cycle", "transvection"]
    blocks = []
    for i, q in enumerate(qs):
        for g in range(3):
            img = [m for e in q for m in spike.gl_images(e)[g]]
            blocks.append((f"q_{i + 1} {names[g]}", certificate(img + list(q))))
    # dual functionals: for the two basis elements chosen (fewest variables first) with invertible pairing
    vecs = [X.coords(q) for q in qs]
    order = sorted(range(len(X.basis)), key=lambda t: (len(X.basis[t][0]), t))
    chosen, rows = [], {}
    for t in order:
        v = sum(((w >> t) & 1) << a for a, w in enumerate(vecs))
        while v and (v.bit_length() - 1) in rows: v ^= rows[v.bit_length() - 1]
        if v:
            rows[v.bit_length() - 1] = v; chosen.append(t)
            if len(chosen) == 2: break
    F = []
    for t in chosen:
        J, c = X.basis[t]
        F.append(sorted(embed(J, e, K) for e in X.sp[len(J)].dual_functional(c)))
    M = [[len(set(f) & set(q)) % 2 for q in qs] for f in F]
    print(f"f_1, f_2: {[len(f) for f in F]} monomials; pairing f_a(q_b) = {M}   ({time.time()-t0:.0f}s)", flush=True)
    assert M == [[1, 1], [1, 0]]
    write_blocks(os.path.join(DATA, "rank6_31_q.txt"),
                 "# Degree 31, six variables: q_1, q_2, a basis of (QP_6)_31^GL_6 (exponent vectors of x1..x6).\n"
                 "# Written by degree31.py; checked by verify_rank6_31.py.\n", [(f"q_{i + 1}", q) for i, q in enumerate(qs)])
    write_blocks(os.path.join(DATA, "rank6_31_invariance.txt"),
                 "# Degree 31, six variables. For q_i and a generator g of GL_6: lines 'r z1 ... z6' with\n"
                 "# g(q_i) + q_i = sum Sq^r(x^z) exactly. Written by degree31.py; checked by verify_rank6_31.py.\n", blocks)
    write_blocks(os.path.join(DATA, "rank6_31_dual.txt"),
                 "# Degree 31, six variables: f_1, f_2, each the set of monomials where the functional is 1 (equivalently\n"
                 "# an element of H_31(BV_6) in the divided-power basis). Each vanishes on all hit elements; (f_a(q_b)) is\n"
                 "# invertible. Written by degree31.py; checked by verify_rank6_31.py.\n",
                 [(f"f_{a + 1}", f) for a, f in enumerate(F)])
    del X
    # the transfer
    f1, f2 = set(F[0]), set(F[1])
    h, B, src = LT.homology(K, N, track=True)
    print(f"dim H^6(Lambda), stem 31 = {h}   ({time.time()-t0:.0f}s)", flush=True)
    assert h == 1
    y = {}
    for name, x in (("f_1", f1), ("f_2", f2), ("f_1 + f_2", f1 ^ f2)):
        assert LT.is_primitive(x)
        y[name] = LT.phi_elt(x)
        assert not LT.d_elt(y[name])
        r, _ = B.reduce(B.vec(y[name]), full=True)
        print(f"Tr_6([{name}]): phi_6 has {len(y[name])} admissible terms, a cycle; "
              f"{'zero (a boundary)' if r == 0 else 'nonzero, so h_0^5 h_5'}   ({time.time()-t0:.0f}s)", flush=True)
        assert (r == 0) == (name == "f_1 + f_2")
    for name in ("f_1", "f_1 + f_2"):
        x = f1 if name == "f_1" else f1 ^ f2
        for gname, gx in LT.g_images_elt(x).items():
            yg = LT.phi_elt(gx)
            assert LT.is_primitive(gx) and not LT.d_elt(yg)
            assert B.reduce(B.vec(yg ^ y[name]), full=True)[0] == 0, (name, gname)
    print("GL_6 images (swap, cycle, transvection, reverse) of f_1 and f_1 + f_2 give the same classes", flush=True)
    r, combo = B.reduce(B.vec(y["f_1 + f_2"]), full=True, track=0)
    z = [src[i] for i in range(len(src)) if combo >> i & 1]
    chk = set()
    for Kw in z: chk ^= LT.d(Kw)
    assert chk == y["f_1 + f_2"]
    with open(os.path.join(DATA, "tr6_31_boundary.txt"), "w") as out:
        out.write("# z in Lambda^5, stem 32 (admissible words, Ravenel's convention) with d(z) = phi_6(f_1 + f_2).\n"
                  "# Written and checked by degree31.py.\n")
        for Kw in z: out.write(" ".join(map(str, Kw)) + "\n")
    v, _ = B.reduce(B.vec(y["f_1"]), full=True)
    c = 1 << (v.bit_length() - 1)
    for lead in sorted(B.piv):
        if ((B.piv[lead] ^ (1 << lead)) & c).bit_count() & 1: c |= 1 << lead
    cw = [B.basis[i] for i in range(len(B.basis)) if c >> i & 1]
    cs = set(cw)
    assert all(len(cs & LT.d(Kw)) % 2 == 0 for Kw in src) and len(cs & y["f_1"]) % 2 == 1
    with open(os.path.join(DATA, "tr6_31_cocycle.txt"), "w") as out:
        out.write("# A functional c on Lambda^6, stem 31 (the admissible words where it is 1, Ravenel's convention).\n"
                  "# c vanishes on d(w) for every admissible w of length 5 and stem 32, and c(phi_6(f_1)) = 1.\n"
                  "# Written and checked by degree31.py.\n")
        for J in cw: out.write(" ".join(map(str, J)) + "\n")
    print(f"certificates: boundary with {len(z)} words, cocycle with {len(cw)} words")
    # a much smaller representative of the kernel class (input file; found by Gemini's independent implementation)
    from certificates import read_blocks
    zw = set(read_blocks(os.path.join(DATA, "tr6_31_kernel_witness.txt"))["z"])
    assert LT.is_primitive(zw) and [len(zw & set(q)) % 2 for q in qs] == [0, 1]
    yz = LT.phi_elt(zw)
    assert not LT.d_elt(yz)
    r, combo = B.reduce(B.vec(yz), full=True, track=0)
    assert r == 0
    cz = [src[i] for i in range(len(src)) if combo >> i & 1]
    chk = set()
    for Kw in cz: chk ^= LT.d(Kw)
    assert chk == yz
    with open(os.path.join(DATA, "tr6_31_kernel_boundary.txt"), "w") as out:
        out.write("# c in Lambda^5, stem 32 (admissible words, Ravenel's convention) with d(c) = phi_6(z), z the kernel\n"
                  "# witness in tr6_31_kernel_witness.txt. Written and checked by degree31.py.\n")
        for Kw in cz: out.write(" ".join(map(str, Kw)) + "\n")
    print(f"kernel witness z: {len(zw)} terms, A-annihilated, z(q_1) = 0, z(q_2) = 1; phi_6(z) has {len(yz)} terms "
          f"and is d of {len(cz)} words")
    print("Tr_6(e_1) = h_0^5 h_5, Tr_6(e_2) = 0: Tr_6 is not injective in degree 31; its kernel is F2 e_2")
    print(f"OK   ({time.time()-t0:.0f}s)")

if __name__ == "__main__":
    main()
