"""Compare the sparse engine with every row of the repo scan (dim (QP_k)_n and number of GL_k-invariants)."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fastspike import FastSplitSpike, gl_invariants
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scan")
which = [int(a) for a in sys.argv[1:]] or [2, 3, 4, 5, 6, 7]
bad = 0
for k in which:
    rows = [json.loads(l) for l in open(f"{R}/results_{k}.jsonl")]
    for r in rows:
        n = r["n"]; t0 = time.time()
        X = FastSplitSpike(k, n, log=lambda s: None)
        inv = len(gl_invariants(X, log=lambda s: None)) if X.dim_Q() else 0
        ok = (X.dim_Q() == r["dimQ"] and inv == r["inv"])
        bad += not ok
        print(f"k={k} n={n}: dim {X.dim_Q()} (scan {r['dimQ']}), inv {inv} (scan {r['inv']}) {'OK' if ok else 'MISMATCH'}"
              f"   ({time.time()-t0:.1f}s)", flush=True)
        del X
print("mismatches:", bad)
