"""Check lam.phi_stream (the transfer computed one level at a time) against the term-by-term sum of
lambda_transfer.phi, on random sums of terms a_1^(t_1) ... a_k^(t_k) for k = 2 to 6 and stems up to 40, and on the
domains in fast/inv/ with at most 50,000 terms, if any are there.
Usage: python fast/validate_phi.py   (under a minute)"""
import json, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import lambda_transfer as LT
from lam import phi_stream

t0 = time.time()
rng = random.Random(2026)
def composition(k, n):
    cuts = sorted(rng.randint(0, n) for _ in range(k - 1))
    return tuple(b - a for a, b in zip([0] + cuts, cuts + [n]))

cases = 0
for k in range(2, 7):
    for n in (5, 12, 17, 23, 31, 40):
        X = {composition(k, n) for _ in range(150)}
        assert phi_stream(X) == LT.phi_elt(X), (k, n)
        cases += 1
inv = os.path.join(HERE, "inv")
for fn in sorted(os.listdir(inv)) if os.path.isdir(inv) else []:
    if not fn.endswith("_f.json"): continue
    for f in json.load(open(os.path.join(inv, fn)))["f"]:
        if len(f) > 50_000: continue
        X = [tuple(T) for T in f]
        assert phi_stream(X) == LT.phi_elt(X), fn
        cases += 1
print(f"OK: phi_stream equals the sum of LT.phi in all {cases} cases   ({time.time()-t0:.0f}s)")
