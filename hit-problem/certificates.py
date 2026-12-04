"""Write explicit, independently checkable certificates for the two disputed claims.

  python certificates.py sum108   -> data/sum108_certificates.txt   (checked by verify_hit_certificates.py)
  python certificates.py phuc36   -> data/phuc36_invariance.txt and data/phuc36_dual.txt   (checked by verify_rank6.py)

A hit certificate for a polynomial q is a list of pairs (r, z) such that q + sum Sq^r(x^z) has only monomials below
the minimal spike's weight vector, which are hit by Singer's criterion. The elimination records, for each pivot row, the
generator it started from and the pivot rows it was reduced by; a combination of pivot rows is turned back into
generators by propagating parities through that record, newest pivot first.

A dual certificate is a linear functional f (the set of monomials where it is 1) that vanishes on every hit element.
Then f(q) = 1 proves that q is not hit, with no use of Singer's criterion. On the kept columns, f is chosen to be 1 on a
single admissible monomial c and 0 on the others; its values on pivot columns follow, in increasing order, from
f(row) = 0. Below the spike weight f is 0, which is consistent because the hit generators project onto the kept
columns as the rows of the elimination."""
import sys, os, json, heapq
from array import array
from collections import defaultdict
from itertools import combinations
from spike import SpikeHitSpace, gl_images

HERE = os.path.dirname(os.path.abspath(__file__))

class TrackedSpike(SpikeHitSpace):
    def __init__(self, k, N, positive=False, log=lambda s: None):
        self.gens, self.made, self.used = [], {}, {}
        super().__init__(k, N, positive=positive, log=log)
        self.order = {l: i for i, l in enumerate(sorted(self.made, key=self.made.get))}

    def _insert(self, row, gen=None):
        g = len(self.gens); self.gens.append(gen)
        u, piv = array("I"), self.piv
        while row:
            lead = row.bit_length() - 1
            p = piv.get(lead)
            if p is None:
                piv[lead] = row; self.made[lead] = g; self.used[lead] = u; return
            row ^= p; u.append(lead)

    def generators_of(self, pivots):
        """generators (r, z) whose sum is the sum of the given pivot rows"""
        parity, heap, pushed, out = defaultdict(int), [], set(), set()
        for l in pivots:
            parity[l] ^= 1
            if l not in pushed: heapq.heappush(heap, (-self.order[l], l)); pushed.add(l)
        while heap:
            _, l = heapq.heappop(heap)
            if not parity[l]: continue
            out ^= {self.made[l]}
            for m in self.used[l]:
                parity[m] ^= 1
                if m not in pushed: heapq.heappush(heap, (-self.order[m], m)); pushed.add(m)
        return [self.gens[g] for g in sorted(out)]

    def hit_certificate(self, terms):
        v, used = self.project(terms), set()
        while v:
            l = v.bit_length() - 1
            assert l in self.piv, "not hit"
            v ^= self.piv[l]; used ^= {l}
        return self.generators_of(used)

    def inadmissible_certificate(self, mono):
        l = self.col[mono]
        assert l in self.piv, "admissible"
        return self.generators_of({l})

    def dual_functional(self, c):
        """the functional that is 1 on the admissible monomial c, 0 on the other admissible ones, and vanishes on hits"""
        assert c not in self.piv
        f = 1 << c
        for l in sorted(self.piv):
            if ((self.piv[l] ^ (1 << l)) & f).bit_count() & 1: f |= 1 << l
        return [self.mons[i] for i in range(len(self.mons)) if f >> i & 1]

def split(terms):
    byJ = defaultdict(set)
    for e in terms:
        J = tuple(j for j, a in enumerate(e) if a)
        byJ[J] ^= {tuple(e[j] for j in J)}
    return byJ

def embed(J, e, k):
    v = [0] * k
    for j, a in zip(J, e): v[j] = a
    return tuple(v)

def write_blocks(path, header, blocks):
    with open(path, "w") as f:
        f.write(header)
        for name, lines in blocks:
            f.write(name + "\n")
            for line in lines: f.write(" ".join(map(str, line)) + "\n")

def read_blocks(path):
    out, cur = {}, None
    for line in open(path):
        line = line.split("#")[0].strip()
        if not line: continue
        if not line[0].isdigit(): cur = out.setdefault(line, []); continue
        cur.append(tuple(int(x) for x in line.split()))
    return out

if __name__ == "__main__":
    which = sys.argv[1]
    if which == "sum108":
        H = TrackedSpike(5, 108)
        P = read_blocks(os.path.join(HERE, "data", "sum108_p.txt"))
        a = [tuple(int(x) for x in l.split()) for l in open(os.path.join(HERE, "data", "sum108_a.txt"))
             if l.strip() and not l.startswith("#")]
        blocks = [(f"p_{j}", [(r,) + z for r, z in H.hit_certificate(P[f"p_{j}"])]) for j in range(1, 15)]
        blocks += [(f"a_{t}", [(r,) + z for r, z in H.inadmissible_certificate(a[t - 1])]) for t in range(1457, 1471)]
        write_blocks(os.path.join(HERE, "data", "sum108_certificates.txt"),
                     "# Degree 108. For p_j: lines 'r z1 z2 z3 z4 z5' with p_j + sum Sq^r(x^z) consisting only of monomials\n"
                     "# of weight below (4,4,4,2,2,1). For a_t: the same, except that monomials smaller than a_t may also\n"
                     "# remain. Written by certificates.py; checked by verify_hit_certificates.py.\n", blocks)
        print("written", [(n, len(l)) for n, l in blocks])
    elif which == "phuc36":
        K, N = 6, 36
        Z = read_blocks(os.path.join(HERE, "data", "phuc36_zeta.txt"))
        zeta = [Z["zeta_1"], Z["zeta_2"]]
        spaces = {s: TrackedSpike(s, N, positive=True) for s in range(4, K + 1)}
        for s, S in spaces.items(): print(f"P_{s}^+ in degree {N}: kept {len(S.mons)}, dim QP_{s}^+ = {S.dim_Q()}", flush=True)
        def certificate(terms):
            out = []
            for J, ts in split(terms).items():
                if len(J) in spaces:
                    out += [(r,) + embed(J, z, K) for r, z in spaces[len(J)].hit_certificate(list(ts))]
            return out
        names = ["swap", "cycle", "transvection"]
        blocks = []
        for i, q in enumerate(zeta):
            for g in range(3):
                img = [m for e in q for m in gl_images(e)[g]]
                blocks.append((f"zeta_{i + 1} {names[g]}", certificate(img + list(q))))
                print(blocks[-1][0], len(blocks[-1][1]), flush=True)
        write_blocks(os.path.join(HERE, "data", "phuc36_invariance.txt"),
                     "# Degree 36, six variables. For zeta_i and a generator g of GL_6: lines 'r z1 ... z6' with\n"
                     "# g(zeta_i) + zeta_i + sum Sq^r(x^z) consisting only of monomials of weight below (4,2,1,1,1).\n"
                     "# Written by certificates.py; checked by verify_rank6.py.\n", blocks)
        # dual functionals: normal forms of zeta_1, zeta_2, piece by piece
        nf = []
        for q in zeta:
            d = {}
            for J, ts in split(q).items():
                if len(J) in spaces:
                    S = spaces[len(J)]; v = S.normal_form(S.project(list(ts)))
                    for c in range(v.bit_length()):
                        if v >> c & 1: d[(J, c)] = 1
            nf.append(set(d))
        assert nf[0] and nf[1] and nf[0] != nf[1]
        # pick (J, c) for f_1 in nf(zeta_1); for f_2 in nf(zeta_2) \ ... so that the 2x2 matrix is invertible
        def pick(cands):
            return min(cands, key=lambda Jc: (len(Jc[0]), Jc))       # fewest variables first: smaller functionals
        c1 = pick(nf[0])
        c2 = pick(nf[1] if c1 not in nf[1] else nf[0] ^ nf[1])
        blocks = []
        for name, (J, c) in (("f_1", c1), ("f_2", c2)):
            S = spaces[len(J)]
            f = [embed(J, e, K) for e in S.dual_functional(c)]
            blocks.append((name, f))
            print(name, "support", J, "size", len(f), flush=True)
        write_blocks(os.path.join(HERE, "data", "phuc36_dual.txt"),
                     "# Degree 36, six variables. Two linear functionals f_1, f_2 on (P_6)_36, each given as the set of\n"
                     "# monomials where it equals 1. Each vanishes on every hit element, and the matrix (f_a(zeta_b)) is\n"
                     "# invertible, so [zeta_1], [zeta_2] are linearly independent in (QP_6)_36.\n"
                     "# Written by certificates.py; checked by verify_rank6.py.\n", blocks)
