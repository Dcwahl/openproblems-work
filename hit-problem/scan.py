"""Scan Singer's transfer degree by degree.

For rank k and degree n: dim (QP_k)_n and a basis q_1..q_D of its GL_k-invariants (spike.py); A-annihilated classes
f_1..f_D in H_n(BV_k) with invertible pairing (f_a(q_b)), so their classes form a basis of the transfer's domain
F2 (x)_{GL_k} P_A H_n(BV_k); then the rank of Tr_k on that basis: the rank of the cycles phi_k(f_a) modulo the
boundaries d(Lambda^{k-1}_{n+1}) (lambda_transfer.py). Tr_k is injective in degree n iff that rank equals D.
dim Ext^{k,k+n} comes from the minimal resolution of ext.py in every degree, and optionally also as H^k(Lambda) in
stem n, when the next lambda group is small enough; the two must agree.

Results are appended as JSON lines to scan/results_K.jsonl (degrees already there are skipped); the domain bases
(invariants q_b, functionals f_a, pairing matrix) go to scan/fK/f_N.json, which products.py reads.
Fields: dimQ = dim (QP_k)_n, inv = dim of its GL_k-invariants (= dim of the transfer's domain), rank = rank of Tr_k
on the domain, ext_mr = dim Ext^{k,k+n} from the minimal resolution, ext = the same from the lambda algebra (when
computed), injective = (rank == inv). Degree 0 is not meaningful here.

Usage: python scan.py K N1 N2 [ext=LIMIT]"""
import sys, os, time, json, gc, resource
REPO = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(REPO, "scan")
from spike import SplitSpike, split_invariants, min_spike
import lambda_transfer as LT
import ext as EXT

def peak():                                       # GB; ru_maxrss is in bytes on macOS, kilobytes on Linux
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1e9 if sys.platform == "darwin" else 1e6)

def dual_functional(S, c):
    f = 1 << c
    for l in sorted(S.piv):
        if ((S.piv[l] ^ (1 << l)) & f).bit_count() & 1: f |= 1 << l
    return [S.mons[i] for i in range(len(S.mons)) if f >> i & 1]

def count_admissible(s, n):
    from functools import lru_cache
    @lru_cache(maxsize=None)
    def cnt(s, n, prev):
        if s == 0: return 1 if n == 0 else 0
        hi = n if prev is None else min(n, 2 * prev)
        return sum(cnt(s - 1, n - x, x) for x in range(hi + 1))
    return cnt(s, n, None)

def degree(k, n, ext_limit=0, save=None):
    t0 = time.time()
    res = {"k": k, "n": n}
    if min_spike(n, k) is None:
        res.update(dimQ=0, inv=0, rank=0, injective=True, note="mu(n) > k: every monomial is hit")
        if save:
            with open(save, "w") as fh: json.dump({"inv": [], "f": [], "M": []}, fh)
        return res
    X = SplitSpike(k, n, log=lambda s: None)
    res["dimQ"] = X.dim_Q()
    inv = split_invariants(X)
    D = res["inv"] = len(inv)
    res["t_domain"] = round(time.time() - t0, 1)
    if save and not D:
        with open(save, "w") as fh: json.dump({"inv": [], "f": [], "M": []}, fh)
    if D:
        vecs = [X.coords(p) for p in inv]
        order = sorted(range(len(X.basis)), key=lambda t: (len(X.basis[t][0]), t))
        chosen, rows = [], {}
        for t in order:
            v = 0
            for a, w in enumerate(vecs): v |= (w >> t & 1) << a
            r = v
            while r:
                l = r.bit_length() - 1
                if l in rows: r ^= rows[l]
                else: break
            if r:
                rows[r.bit_length() - 1] = r; chosen.append(t)
                if len(chosen) == D: break
        assert len(chosen) == D
        F = []
        for t in chosen:
            J, c = X.basis[t]
            f = []
            for m in dual_functional(X.sp[len(J)], c):
                e = [0] * k
                for j, a in zip(J, m): e[j] = a
                f.append(tuple(e))
            F.append(f)
        invsets = [set(map(tuple, q)) for q in inv]
        M = [[len(invsets[b].intersection(f)) % 2 for b in range(D)] for f in F]
        # rank of M over F2 must be D
        rws, piv = [sum(M[a][b] << b for b in range(D)) for a in range(D)], {}
        for r in rws:
            while r:
                l = r.bit_length() - 1
                if l in piv: r ^= piv[l]
                else: piv[l] = r; break
        assert len(piv) == D, "pairing not invertible"
        res["f_sizes"] = [len(f) for f in F]
        if save:
            with open(save, "w") as fh:
                json.dump({"inv": [sorted(map(list, q)) for q in inv], "f": [sorted(map(list, f)) for f in F], "M": M}, fh)
        res["f_supports"] = [len(X.basis[t][0]) for t in chosen]
        del X, inv, invsets; gc.collect()
        for f in F: assert LT.is_primitive(f)
        t1 = time.time()
        B = LT.Elim(LT.admissible(k, n))
        for K in LT.admissible(k - 1, n + 1):
            B.insert(B.vec(LT.d(K)))
        base = len(B.piv)
        zero = []
        for a, f in enumerate(F):
            y = LT.phi_elt(f)
            assert not LT.d_elt(y), "non-cycle"
            r, _ = B.reduce(B.vec(y), full=True)
            if r == 0: zero.append(a)
            B.insert(B.vec(y))
        res["rank"] = len(B.piv) - base
        res["boundary_f"] = zero
        res["t_transfer"] = round(time.time() - t1, 1)
        del B; gc.collect()
    else:
        res["rank"] = 0
        if save:
            with open(save, "w") as fh: json.dump({"inv": [], "f": [], "M": []}, fh)
    if ext_limit and count_admissible(k + 1, n - 1) <= ext_limit:
        t2 = time.time()
        res["ext"] = LT.homology(k, n)[0]
        res["t_ext"] = round(time.time() - t2, 1)
    LT.phi.cache_clear(); LT.d.cache_clear()
    gc.collect()
    res["injective"] = res["rank"] == res["inv"]
    res["peak_GB"] = round(peak(), 2)
    res["t"] = round(time.time() - t0, 1)
    return res

if __name__ == "__main__":
    k, n1, n2 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    ext_limit = int(next((a[4:] for a in sys.argv[4:] if a.startswith("ext=")), 0))
    out = os.path.join(OUT, f"results_{k}.jsonl")
    os.makedirs(os.path.join(OUT, f"f{k}"), exist_ok=True)
    mr = EXT.resolve(k, k + n2)                   # dim Ext^{s,t}, s <= k, t <= k + n2 (minimal resolution)
    done = set()
    if os.path.exists(out):
        for line in open(out):
            r = json.loads(line)
            if "error" not in r: done.add(r["n"])
    for n in range(n1, n2 + 1):
        if n in done: continue
        try:
            r = degree(k, n, ext_limit, save=os.path.join(OUT, f"f{k}", f"f_{n}.json"))
            r["ext_mr"] = mr.get((k, k + n), 0)
            assert r.get("ext", r["ext_mr"]) == r["ext_mr"], "lambda algebra and minimal resolution disagree"
        except Exception as ex:
            import traceback
            r = {"k": k, "n": n, "error": repr(ex), "tb": traceback.format_exc()[-1500:]}
        with open(out, "a") as fh: fh.write(json.dumps(r) + "\n")
        print(json.dumps({a: b for a, b in r.items() if a != "tb"}), flush=True)
