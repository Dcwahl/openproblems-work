"""dim (QP_k)_n and the GL_k-invariants for n = N1..N2 with the sparse engine; one JSON line per degree in
results/scan_K.jsonl (see rows.py) and the invariants in inv/K_N.json. Ext from ext.py's minimal resolution.
Options after N2: noext (skip Ext), log (stage lines with times on stderr). Environment: HIT_THREADS=T runs the hit
matrix on T threads, HIT_PROGRESS=S adds a progress line (rows done, rank, an estimate of the time left in the stage)
at most every S seconds (see chit.py); HIT_CKPT=DIR writes a checkpoint of a long hit matrix to DIR every
HIT_CKPT_EVERY seconds (default 3600) and a rerun of the same command resumes from it."""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fastspike import gl_invariants
from chit import CSplitSpike as FastSplitSpike, CKPT
from spike import min_spike
import ext as EXT
k, n1, n2 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
NOEXT = "noext" in sys.argv[4:]
T0 = time.time()
LOG = (lambda s: print(f"{s}   ({time.time() - T0:.0f}s)", file=sys.stderr, flush=True)) if "log" in sys.argv[4:] else (lambda s: None)
mr = {} if NOEXT else EXT.resolve(k, k + n2)
os.makedirs(os.path.join(HERE, "inv"), exist_ok=True)
from rows import record, recorded
done = recorded(f"scan_{k}.jsonl")
for n in range(n1, n2 + 1):
    if n in done and os.path.exists(os.path.join(HERE, "inv", f"{k}_{n}.json")): continue   # else recompute and compare
    t0 = time.time()
    r = {"k": k, "n": n, "ext_mr": None if NOEXT else mr.get((k, k + n), 0)}
    if min_spike(n, k) is None:
        r.update(dimQ=0, inv=0)
    else:
        X = FastSplitSpike(k, n, log=LOG)
        r["dimQ"] = X.dim_Q()
        r["dim_plus"] = {s: S.dim_Q() for s, S in X.sp.items()}
        r["t_dim"] = round(time.time() - t0, 1)
        inv = gl_invariants(X, log=LOG) if X.dim_Q() else []
        r["inv"] = len(inv)
        r["inv_terms"] = [len(p) for p in inv]
        with open(os.path.join(HERE, "inv", f"{k}_{n}.json"), "w") as fh: json.dump([sorted(map(list, p)) for p in inv], fh)
        if CKPT:                                    # the invariants are written: this degree's checkpoints are done with
            for s in range(1, k + 1):
                fn = os.path.join(CKPT, f"hit_{s}_{n}.ckpt")
                if os.path.exists(fn): os.remove(fn)
        del X
    r["t"] = round(time.time() - t0, 1)
    r["flag"] = "inv > ext: NOT INJECTIVE" if r["ext_mr"] is not None and r["inv"] > r["ext_mr"] else ""
    record(f"scan_{k}.jsonl", r, ["dimQ", "dim_plus", "inv", "inv_terms"])
    print(json.dumps(r), flush=True)
