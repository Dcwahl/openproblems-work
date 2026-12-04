"""Rank of Singer's transfer Tr_k on the degree-n domain, from the A-annihilated duals in inv/K_N_f.json (written by
transfer_fast.py ... domain). Like transfer_fast.py, but the boundaries d(Lambda^{k-1}_{n+1}) in Lambda^k_n are
eliminated with the sparse C engine instead of Python integers (memory). Same output line in results/transfer_K.jsonl.
Usage: python transfer_c.py K N"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fastspike import Sparse
import lambda_transfer as LT
from lam import phi_stream
k, n = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time()
dd = json.load(open(os.path.join(HERE, "inv", f"{k}_{n}_f.json")))
F, M = [set(map(tuple, f)) for f in dd["f"]], dd["M"]
D = len(F)
basis = LT.admissible(k, n)
index = {J: i for i, J in enumerate(basis)}
S = Sparse(len(basis))
src = LT.admissible(k - 1, n + 1)
for i, K in enumerate(src):
    S.insert([index[J] for J in LT.d(K)])
    if i % 20000 == 0: print(f"  boundaries: {i}/{len(src)} sources, rank {S.rank()}   ({time.time()-t0:.0f}s)", flush=True)
base = S.rank()
print(f"Lambda^{k}_{n}: {len(basis)} admissible words; boundaries of rank {base}   ({time.time()-t0:.0f}s)", flush=True)
zero = []
for a, f in enumerate(F):
    y = phi_stream(f)
    assert not LT.d_elt(y), "non-cycle"
    cols = [index[J] for J in y]
    nf = S.normal_form(cols)
    if not nf: zero.append(a)
    S.insert(cols)
    print(f"  phi_{k}(f_{a+1}): {len(y)} words, {'in the span of the boundaries and the earlier images' if not nf else 'independent of the boundaries and the earlier images'}   ({time.time()-t0:.0f}s)", flush=True)
res = {"k": k, "n": n, "inv": D, "rank": S.rank() - base, "f_sizes": [len(f) for f in F], "M": M,
       "boundary_f": zero, "t": round(time.time() - t0, 1), "engine": "c"}
res["injective"] = res["rank"] == D
from rows import record
record(f"transfer_{k}.jsonl", res, ["inv", "rank", "boundary_f"])
print(json.dumps(res), flush=True)
