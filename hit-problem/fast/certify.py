"""Certificates for the GL_k-invariants of (QP_k)_N found by scan_fast.py (inv/K_N.json, duals in inv/K_N_f.json).
Invariance: for each invariant q and each generator g of GL_k (swap x1 <-> x2, cycle x_i -> x_(i+1), transvection
x1 -> x1 + x2), a list of pairs (r, z) with g(q) + q = sum Sq^r(x^z) EXACTLY. It is found by eliminating ALL positive
monomials (no Singer criterion) with generator tracking (libgf2cert). Nonvanishing: the A-annihilated duals f_a.
Writes ../data/rankK_N_q.txt, ../data/rankK_N_invariance.txt.gz and ../data/rankK_N_dual.txt.gz (or into OUTDIR);
Sq^r(x^z) terms that occur an even number of times or vanish are dropped. Needs inv/K_N.json (scan_fast.py) and
inv/K_N_f.json (transfer_fast.py K N domain). Checked stand-alone by ../verify_invariants.py.
Usage: python certify.py K N [OUTDIR]"""
import array, ctypes, gzip, json, os, sys, time
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fastspike import addr
from spike import gl_images

from clib import load
lib = load("gf2cert")
V, I32, I64, U32 = ctypes.c_void_p, ctypes.c_int32, ctypes.c_int64, ctypes.c_uint32
for name, res, args in [("hs_new", V, [ctypes.c_int, ctypes.c_int, U32]), ("hs_free", None, [V]),
                        ("hs_ncols", I64, [V]), ("hs_rank", I64, [V]), ("hs_nnz", I64, [V]), ("hs_hist", I64, [V]),
                        ("hs_lookup", None, [V, V, I64, V]), ("hs_nf", I32, [V, V, I32, V]),
                        ("hs_cert", I64, [V, V, V]), ("hs_gen", I64, [V, ctypes.c_int])]:
    f = getattr(lib, name); f.restype = res; f.argtypes = args

class CertSpace:
    def __init__(self, s, N, log):
        self.s, self.N, self.B = s, N, N + 1
        self.h = lib.hs_new(s, N, 0)
        self.ncols = lib.hs_ncols(self.h)
        r = 1
        while 2 * r <= N:
            g = lib.hs_gen(self.h, r)
            log(f"    P_{s}^+ all monomials: Sq^{r}: {g} generators, rank {lib.hs_rank(self.h)}, history {lib.hs_hist(self.h)}")
            r *= 2
        self.rank = lib.hs_rank(self.h)
        self.out = array.array('i', bytes(4 * max(self.ncols, 1)))
        self.cr = array.array('b', bytes(max(self.rank, 1)))
        self.cz = array.array('q', bytes(8 * max(self.rank, 1)))
    def encode(self, e):
        c = 0
        for a in e: c = c * self.B + a
        return c
    def decode(self, c):
        e = []
        for _ in range(self.s): c, a = divmod(c, self.B); e.append(a)
        return tuple(reversed(e))
    def certify(self, terms):
        codes = array.array('q', [self.encode(e) for e in terms])
        cols = array.array('i', bytes(4 * len(codes)))
        lib.hs_lookup(self.h, addr(codes), len(codes), addr(cols))
        assert min(cols) >= 0
        n = lib.hs_nf(self.h, addr(cols), len(cols), addr(self.out))
        if n: return None                               # not hit
        m = lib.hs_cert(self.h, addr(self.cr), addr(self.cz))
        return [(self.cr[i], self.decode(self.cz[i])) for i in range(m)]

def sq(r, z):
    """Sq^r(x^z) as a set of exponent vectors (Cartan formula, Lucas)"""
    out = set()
    def rec(i, rem, acc):
        if i == len(z):
            if rem == 0: out.symmetric_difference_update({tuple(acc)})
            return
        c = z[i]
        while True:
            if c <= rem: rec(i + 1, rem - c, acc + [z[i] + c])
            if c == 0: break
            c = (c - 1) & z[i]
    rec(0, r, [])
    return out

def main():
    k, N = int(sys.argv[1]), int(sys.argv[2])
    t0 = time.time()
    lg = lambda s: print(s + f"   ({time.time()-t0:.0f}s)", flush=True)
    inv = [sorted(set(map(tuple, p))) for p in json.load(open(os.path.join(HERE, "inv", f"{k}_{N}.json")))]
    duals = json.load(open(os.path.join(HERE, "inv", f"{k}_{N}_f.json")))
    spaces = {}
    blocks = []
    for a, q in enumerate(inv, 1):
        for gi, gname in enumerate(("swap", "cycle", "transvection")):
            cnt = defaultdict(int)
            for e in q:
                for m in gl_images(e)[gi]: cnt[m] ^= 1
                cnt[e] ^= 1
            diff = [e for e, c in cnt.items() if c]
            byJ = defaultdict(list)
            for e in diff: byJ[tuple(j for j, x in enumerate(e) if x)].append(e)
            cert = []
            for J, es in sorted(byJ.items()):
                s = len(J)
                if s not in spaces:
                    lg(f"  building P_{s}^+ (all monomials, tracked)")
                    spaces[s] = CertSpace(s, N, lg)
                local = [tuple(e[j] for j in J) for e in es]
                c = spaces[s].certify(local)
                assert c is not None, f"q_{a} {gname}: support {J} part is not hit"
                for r, zl in c:
                    z = [0] * k
                    for j, x in zip(J, zl): z[j] = x
                    cert.append((r, tuple(z)))
            cnt2 = Counter(cert)
            cert = [rz for rz, c in cnt2.items() if c % 2 and sq(*rz)]     # drop pairs that cancel or vanish
            # check exactly
            tot = set(diff)
            for r, z in cert: tot ^= sq(r, z)
            assert not tot, f"certificate check failed for q_{a} {gname}"
            lg(f"q_{a} ({len(q)} terms), {gname}: g(q) + q has {len(diff)} terms = sum of {len(cert)} Sq^r(x^z), checked")
            blocks.append((f"q_{a} {gname}", sorted(cert)))
    outdir = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(HERE), "data")
    os.makedirs(outdir, exist_ok=True)
    base = os.path.join(outdir, f"rank{k}_{N}")
    def gz(path, text):                           # deterministic gzip (no name, no time stamp)
        with open(path, "wb") as raw, gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as g:
            g.write(text.encode())
    with open(base + "_q.txt", "w") as fh:
        fh.write(f"# {k} variables, degree {N}: polynomials q_1..q_{len(inv)} (exponent vectors of x1..x{k}) whose classes form a\n"
                 f"# basis of the GL_{k}-invariants of (QP_{k})_{N}.\n")
        for a, q in enumerate(inv, 1):
            fh.write(f"q_{a}\n" + "".join(" ".join(map(str, e)) + "\n" for e in q))
    gz(base + "_invariance.txt.gz",
       f"# For each q_a and each generator g of GL_{k}: lines 'r z1 .. z{k}' with g(q_a) + q_a = sum Sq^r(x^z) exactly.\n"
       + "".join(name + "\n" + "".join(f"{r} " + " ".join(map(str, z)) + "\n" for r, z in cert) for name, cert in blocks))
    gz(base + "_dual.txt.gz",
       f"# A-annihilated functionals f_1..f_{len(duals['f'])} (sets of monomials where they are 1). Pairing\n"
       f"# matrix (f_a(q_b)) = {duals['M']}, invertible over F2.\n"
       + "".join(f"f_{a}\n" + "".join(" ".join(map(str, e)) + "\n" for e in sorted(map(tuple, f))) for a, f in enumerate(duals["f"], 1)))
    lg("wrote " + base + "_q.txt, _invariance.txt.gz, _dual.txt.gz")

if __name__ == "__main__":
    main()
