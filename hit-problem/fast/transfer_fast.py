"""Rank of Singer's transfer Tr_k on its degree-n domain. Domain from the sparse engine (invariants in inv/K_N.json,
written by scan_fast.py); A-annihilated duals f_a with invertible pairing; then, as in the repo's scan.py, the rank
of the cycles phi_k(f_a) modulo the boundaries d(Lambda^{k-1}_{n+1}) (lambda_transfer.py).
Usage: python transfer_fast.py K N     (appends to results/transfer_K.jsonl; duals to inv/K_N_f.json)"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from chit import CSplitSpike as FastSplitSpike
import lambda_transfer as LT
k, n = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time()
inv = [list(map(tuple, p)) for p in json.load(open(os.path.join(HERE, "inv", f"{k}_{n}.json")))]
D = len(inv)
assert D
X = FastSplitSpike(k, n, log=lambda s: None)
keysets = [X.keys(p) for p in inv]
cands = sorted(set().union(*keysets), key=lambda key: (len(key[0]), key))
chosen, piv = [], {}
for key in cands:
    r = sum(1 << b for b in range(D) if key in keysets[b])
    while r:
        l = r.bit_length() - 1
        if l in piv: r ^= piv[l]
        else: break
    if r:
        piv[r.bit_length() - 1] = r; chosen.append(key)
        if len(chosen) == D: break
assert len(chosen) == D, "invariants are dependent"
F = []
for J, c in chosen:
    S = X.sp[len(J)]
    f = []
    for col in S.sp.dual(c):
        e = [0] * k
        for j, a in zip(J, S.mons[col]): e[j] = a
        f.append(tuple(e))
    F.append(f)
del X
invsets = [set(p) for p in inv]
M = [[len(invsets[b].intersection(f)) % 2 for b in range(D)] for f in F]
rows, pv = [sum(M[a][b] << b for b in range(D)) for a in range(D)], {}
for r in rows:
    while r:
        l = r.bit_length() - 1
        if l in pv: r ^= pv[l]
        else: pv[l] = r; break
assert len(pv) == D, "pairing not invertible"
for f in F: assert LT.is_primitive(f), "a dual is not A-annihilated"
t_dom = time.time() - t0
with open(os.path.join(HERE, "inv", f"{k}_{n}_f.json"), "w") as fh:
    json.dump({"f": [sorted(map(list, f)) for f in F], "M": M, "chosen": [[list(J), c] for J, c in chosen]}, fh)
if "domain" in sys.argv[3:]:
    print(json.dumps({"k": k, "n": n, "inv": D, "f_sizes": [len(f) for f in F], "M": M, "t": round(time.time() - t0, 1)}))
    sys.exit(0)
B = LT.Elim(LT.admissible(k, n))
for K in LT.admissible(k - 1, n + 1): B.insert(B.vec(LT.d(K)))
base = len(B.piv)
zero = []
for a, f in enumerate(F):
    y = LT.phi_elt(f)
    assert not LT.d_elt(y), "non-cycle"
    r, _ = B.reduce(B.vec(y), full=True)
    if r == 0: zero.append(a)
    B.insert(B.vec(y))
res = {"k": k, "n": n, "inv": D, "rank": len(B.piv) - base, "f_sizes": [len(f) for f in F], "M": M,
       "boundary_f": zero, "t_domain": round(t_dom, 1), "t": round(time.time() - t0, 1)}
res["injective"] = res["rank"] == D
from rows import record
record(f"transfer_{k}.jsonl", res, ["inv", "rank", "boundary_f"])
print(json.dumps(res), flush=True)
