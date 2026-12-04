"""dim H^s(Lambda) in stem n = dim Ext^{s,s+n}, with the ranks of d: Lambda^{s-1}_{n+1} -> Lambda^s_n and
d: Lambda^s_n -> Lambda^{s+1}_{n-1} computed by the heap-tracked sparse C elimination (gf2hit.c).
Usage: python lambda_ext_c.py S N"""
import array, ctypes, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.dirname(HERE), HERE]
import lambda_transfer as LT
from clib import load
lib = load("gf2hit")
V, I32, I64 = ctypes.c_void_p, ctypes.c_int32, ctypes.c_int64
for name, res, args in [("gsp_new", V, [I64]), ("gsp_free", None, [V]), ("gsp_insert", ctypes.c_int, [V, V, I32]),
                        ("gsp_rank", I64, [V]), ("gsp_nnz", I64, [V])]:
    f = getattr(lib, name); f.restype = res; f.argtypes = args
def rank_of_d(src, dst, t0, label):
    index = {J: i for i, J in enumerate(dst)}
    h = lib.gsp_new(len(dst))
    for i, K in enumerate(src):
        cols = array.array('i', [index[J] for J in LT.d(K)])
        if len(cols): lib.gsp_insert(h, cols.buffer_info()[0], len(cols))
        if i % 100000 == 0:
            print(f"  {label}: {i}/{len(src)}, rank {lib.gsp_rank(h)}   ({time.time()-t0:.0f}s)", flush=True)
            LT.d.cache_clear(); LT.reduce_word.cache_clear() if hasattr(LT.reduce_word, "cache_clear") else None
    r = lib.gsp_rank(h); lib.gsp_free(h)
    return r
s, n = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time()
B = LT.admissible(s, n)
r_in = rank_of_d(LT.admissible(s - 1, n + 1), B, t0, "d into") if s >= 1 else 0
r_out = rank_of_d(B, LT.admissible(s + 1, n - 1), t0, "d out") if n >= 1 else 0
print(f"H^{s}(Lambda) in stem {n}: dim {len(B) - r_in - r_out}  (|Lambda^{s}_{n}| = {len(B)}, rank in {r_in}, "
      f"rank out {r_out})   ({time.time()-t0:.0f}s)", flush=True)
