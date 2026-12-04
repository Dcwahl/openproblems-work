"""Six variables, degree 40: Phúc's second counterexample (arXiv:2612.04865), checked with this folder's code.

Phúc states that Tr_6 from the degree-40 domain to Ext_A^{6,46} is neither injective nor surjective. The domain is
2-dimensional, with basis ([zeta])^*, ([eta])^* represented by A-annihilated elements u_zeta (28,766 terms) and
u_eta (62 terms). He finds Tr_6(u_zeta) = 0 and Tr_6(u_eta) = h_0 h_3 p_0, while Ext^{6,46} is 2-dimensional.

python phuc40.py             (about 30 s) uses his two representatives (data/phuc40_dual.txt, copied from his Zenodo
                             archive 10.5281/zenodo.22868522, CC BY 4.0) and checks them with our code only:
  1. u_zeta and u_eta are A-annihilated: every positive down-square vanishes (lambda_transfer.is_primitive);
  2. their pairings with our basis q_1, q_2 of (QP_6)_40^GL_6 (data/rank6_40_q.txt) form the identity matrix, so
     their classes form a basis of the domain;
  3. phi_6(u_zeta) is a boundary in the lambda algebra (Tr_6 = 0); phi_6(u_eta) is not (Tr_6 != 0).
  With dim Ext^{6,46} = 2 (python ext.py 6 46), Tr_6 has rank 1 in this bidegree: it is neither injective nor
  surjective.
python phuc40.py invariants  (about 30 minutes and 8 GB of memory) recomputes dim (QP_6)_40 = 23,869 and the
                             invariants (spike.SplitSpike, spike.split_invariants), checks there are 2, and rewrites
                             data/rank6_40_q.txt.
python products.py 6 40      shows that no sum of products of lower-rank classes is in the kernel: the products
                             span the line of [u_eta] (u_eta is itself the product a^(0) a^(7) p of Phúc's paper).
"""
import os, sys, time
import lambda_transfer as LT
from certificates import read_blocks, write_blocks

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")

def invariants():
    from spike import SplitSpike, split_invariants
    t0 = time.time()
    X = SplitSpike(6, 40, log=lambda s: None)
    print(f"dim (QP_6)_40 = {X.dim_Q()}   ({time.time()-t0:.0f}s)", flush=True)
    assert X.dim_Q() == 23869
    qs = [sorted(set(map(tuple, p))) for p in split_invariants(X)]
    print(f"dim (QP_6)_40^GL_6 = {len(qs)}   ({time.time()-t0:.0f}s)", flush=True)
    assert len(qs) == 2
    write_blocks(os.path.join(DATA, "rank6_40_q.txt"),
                 "# Degree 40, six variables: q_1, q_2, a basis of (QP_6)_40^GL_6 (exponent vectors of x1..x6), computed by\n"
                 "# spike.SplitSpike and spike.split_invariants; written by phuc40.py invariants.\n",
                 [("q_1", qs[0]), ("q_2", qs[1])])

def transfer():
    t0 = time.time()
    Q = read_blocks(os.path.join(DATA, "rank6_40_q.txt"))
    U = read_blocks(os.path.join(DATA, "phuc40_dual.txt"))
    qs = [set(Q["q_1"]), set(Q["q_2"])]
    reps = {"u_zeta": U["u_zeta"], "u_eta": U["u_eta"]}
    assert [len(u) for u in reps.values()] == [28766, 62]
    pairing = []
    for name, u in reps.items():
        assert all(len(e) == 6 and sum(e) == 40 for e in u)
        prim = LT.is_primitive(u)
        pairing.append([len(q.intersection(u)) % 2 for q in qs])
        print(f"{name}: {len(u)} terms, A-annihilated: {prim}, pairing with (q_1, q_2): {pairing[-1]}", flush=True)
        assert prim
    assert pairing == [[1, 0], [0, 1]]
    B = LT.Elim(LT.admissible(6, 40))
    for K in LT.admissible(5, 41): B.insert(B.vec(LT.d(K)))
    print(f"boundaries d(Lambda^5_41): rank {len(B.piv)} in Lambda^6_40 of dimension {len(B.basis)}   "
          f"({time.time()-t0:.0f}s)", flush=True)
    image = {}
    for name, u in reps.items():
        y = LT.phi_elt(u)
        assert not LT.d_elt(y)
        r, _ = B.reduce(B.vec(y), full=True)
        image[name] = r != 0
        print(f"phi_6({name}) is a cycle with {len(y)} terms, {'not a boundary' if r else 'a boundary'}: "
              f"Tr_6({name}) {'!= 0' if r else '= 0'}   ({time.time()-t0:.0f}s)", flush=True)
    assert image == {"u_zeta": False, "u_eta": True}
    print("OK: Tr_6 has rank 1 on the 2-dimensional domain in degree 40; its kernel is the line of [u_zeta]")

if __name__ == "__main__":
    invariants() if sys.argv[1:] == ["invariants"] else transfer()
