"""Python face of libgf2hit (gf2hit.c): the same interface as fastspike.FastSpikeHitSpace for P_k^+ (positive), with
the kept monomials and the hit generators produced in C, and FastSplitSpike / gl_invariants built on it."""
import array, ctypes, os, sys, time
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fastspike
from fastspike import addr
from spike import min_spike
from hitlib import weight

from clib import load
lib = load("gf2hit")
THREADS = int(os.environ.get("HIT_THREADS", "1"))          # > 1: hs_gen_par (same pivots and normal forms as hs_gen)
PROGRESS = float(os.environ.get("HIT_PROGRESS", "0"))      # > 0: a progress line on stderr at most every this many seconds
BUDGET = float(os.environ.get("HIT_BUDGET_MB", "256"))      # memory for rows waiting between the parallel and serial steps
CKPT = os.environ.get("HIT_CKPT", "")                       # a directory: checkpoint long hit matrices there and resume
CKPT_EVERY = float(os.environ.get("HIT_CKPT_EVERY", "3600"))  # seconds between checkpoints
V, I32, I64, U32 = ctypes.c_void_p, ctypes.c_int32, ctypes.c_int64, ctypes.c_uint32
for name, res, args in [("hs_new", V, [ctypes.c_int, ctypes.c_int, U32]), ("hs_free", None, [V]),
                        ("hs_ncols", I64, [V]), ("hs_rank", I64, [V]), ("hs_nnz", I64, [V]),
                        ("hs_codes", None, [V, V]), ("hs_lookup", None, [V, V, I64, V]),
                        ("hs_pivot_mask", None, [V, V]), ("hs_nf", I32, [V, V, I32, V]),
                        ("hs_insert", ctypes.c_int, [V, V, I32]), ("hs_dual", None, [V, I32, V]),
                        ("hs_gen", I64, [V, ctypes.c_int]),
                        ("hs_gen_par", I64, [V, ctypes.c_int, ctypes.c_int, ctypes.c_double, ctypes.c_double]),
                        ("hs_gen_par2", I64, [V, ctypes.c_int, ctypes.c_int, ctypes.c_double, ctypes.c_double,
                                              ctypes.c_char_p, ctypes.c_double, ctypes.c_double, I64, I64]),
                        ("hs_save", ctypes.c_int, [V, ctypes.c_char_p, I64, I64, I64]),
                        ("hs_load", ctypes.c_int, [V, ctypes.c_char_p, V]), ("hs_ckpt_age", ctypes.c_double, [])]:
    f = getattr(lib, name); f.restype = res; f.argtypes = args

def wkey(w):
    key = 0
    for j in range(8): key |= w[j] << (4 * (7 - j))
    return key

class MonView:
    def __init__(self, H): self.H = H
    def __len__(self): return self.H.ncols
    def __getitem__(self, c): return self.H.decode(self.H.codes[c])

class CHitSpace:
    def __init__(self, k, N, positive=True, log=print):
        assert positive
        self.k, self.N, self.B = k, N, N + 1
        z = min_spike(N, k)
        self.spike, self.h, self.ncols = z, None, 0
        self.mons, self.sp = MonView(self), self
        if z is None or N < k:
            self.wmin, self.nonpiv, self.codes = None, [], array.array('q'); return
        self.wmin = weight(z)
        assert max(self.wmin) < 16 and N < 256
        self.h = lib.hs_new(k, N, wkey(self.wmin))
        self.ncols = lib.hs_ncols(self.h)
        self.codes = array.array('q', bytes(8 * max(self.ncols, 1)))
        if self.ncols: lib.hs_codes(self.h, addr(self.codes))
        self.out = array.array('i', bytes(4 * max(self.ncols, 1)))
        self.nrows = 0
        r, lo, done = 1, 0, 0
        ck = os.path.join(CKPT, f"hit_{k}_{N}.ckpt").encode() if CKPT else None
        if ck and os.path.exists(ck):
            meta = (I64 * 3)()
            if not lib.hs_load(self.h, ck, meta): raise RuntimeError(f"checkpoint {ck.decode()} does not match P_{k}^+ in degree {N}")
            r, lo, done = meta
            log(f"  resumed from {ck.decode()}: Sq^{r} at prefix {lo} ({done} rows of the stage done), rank {lib.hs_rank(self.h)}, "
                f"stored entries {lib.hs_nnz(self.h)}")
        age = 0.0
        while 2 * r <= N:
            if ck: g = lib.hs_gen_par2(self.h, r, max(THREADS, 1), PROGRESS, BUDGET, ck, CKPT_EVERY, age, lo, done)
            elif THREADS > 1 or PROGRESS > 0: g = lib.hs_gen_par(self.h, r, THREADS, PROGRESS, BUDGET)
            else: g = lib.hs_gen(self.h, r)
            self.nrows += g
            log(f"  Sq^{r}: {g} generators, rank so far {lib.hs_rank(self.h)}, stored entries {lib.hs_nnz(self.h)}")
            r, lo, done = 2 * r, 0, 0
            if ck:                                  # between stages, and after the last one: the next stage starts at 0
                age = lib.hs_ckpt_age()
                if age >= CKPT_EVERY:
                    t = time.time()
                    if not lib.hs_save(self.h, ck, r, 0, 0): raise RuntimeError(f"could not write {ck.decode()}")
                    log(f"  checkpoint before Sq^{r}: {time.time() - t:.0f}s"); age = 0.0
        m = array.array('B', bytes(max(self.ncols, 1)))
        if self.ncols: lib.hs_pivot_mask(self.h, addr(m))
        self.nonpiv = [i for i in range(self.ncols) if not m[i]]
    def __del__(self):
        if getattr(self, "h", None): lib.hs_free(self.h); self.h = None
    def rank(self): return lib.hs_rank(self.h) if self.h else 0
    def dim_Q(self): return self.ncols - self.rank()
    def nonpivots(self): return self.nonpiv
    def encode(self, e):
        c = 0
        for a in e: c = c * self.B + a
        return c
    def decode(self, c):
        e = []
        for _ in range(self.k): c, a = divmod(c, self.B); e.append(a)
        return tuple(reversed(e))
    def project(self, terms):
        if not terms: return []
        codes = array.array('q', [self.encode(e) for e in terms])
        cols = array.array('i', bytes(4 * len(codes)))
        lib.hs_lookup(self.h, addr(codes), len(codes), addr(cols))
        out = []
        for e, c in zip(terms, cols):
            if c >= 0: out.append(c)
            else: assert weight(e) < self.wmin and sum(e) == self.N and all(e), e
        return out
    def normal_form(self, cols):
        if not cols: return []
        a = array.array('i', cols)
        n = lib.hs_nf(self.h, addr(a), len(a), addr(self.out))
        return self.out[:n].tolist()
    def dual(self, c):
        m = array.array('B', bytes(max(self.ncols, 1)))
        lib.hs_dual(self.h, c, addr(m))
        return [i for i in range(self.ncols) if m[i]]

class CSplitSpike(fastspike.FastSplitSpike):
    def __init__(self, k, N, log=print):
        self.k, self.N, self.sp = k, N, {}
        for s in range(1, k + 1):
            S = CHitSpace(s, N, positive=True, log=log)
            log(f"P_{s}^+: kept {S.ncols}, rank {S.rank()}, dim QP_{s}^+ = {S.dim_Q()}")
            if S.dim_Q(): self.sp[s] = S
            else: del S
        self.dim = sum(comb(k, s) * S.dim_Q() for s, S in self.sp.items())

if __name__ == "__main__":
    k, N = int(sys.argv[1]), int(sys.argv[2])
    t0 = time.time()
    lg = lambda s: print(s + f"   ({time.time()-t0:.0f}s)", flush=True)
    X = CSplitSpike(k, N, log=lg)
    print(f"dim (QP_{k})_{N} = {X.dim_Q()}   ({time.time()-t0:.0f}s)", flush=True)
    if "inv" in sys.argv[3:]:
        inv = fastspike.gl_invariants(X, log=lg)
        print(f"dim (QP_{k})_{N}^GL_{k} = {len(inv)}   ({time.time()-t0:.0f}s)", flush=True)
        for p in inv: print(f"  invariant with {len(p)} terms")
