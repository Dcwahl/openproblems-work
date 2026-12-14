# The residual family (PROOF_rational.md §3b–3c)

Run these from this folder, with Python 3, numpy and the repo's `scripts/` on the path (the scripts add it). Outputs are in `../../../results/residual/`.

**Classes and exact capacities**
- `classes.py`: enumerates the primitive monotone residual weight classes (per = 2(p+q), vol = 4pq). Its output is `classes20.json` / `classes26.json`.
- `lp.py`: exact ECH capacities by an exhaustive convex-lattice-path DP. It is independent of the sequence-subtraction formula (2.7) in `../conj123/ech.py`.

**Proposition 5 (local rigidity)**
- `tight.py`: the exact tightness check, `python tight.py 20 2000`. Output: `tight20.log`.
- `tight68.py`: the same check for the non-monotone (6,8).

**Theorem P (pivot, q = 1)**
- `pivot_lemma.py`: brute force for Lemmas A, A′ and B.
- `certify_q1.py classes20.json`: (L), (R) and (Lt), with Wormleighton's onset, using `lp.py`.
- `certify_ext.py classes26.json classes20.json`: the same for perimeter 22–26.
- `recheck.py`: the main session's independent re-implementation. It uses (2.7) capacities and H_p by direct lattice counting.
- `bhm_control.py`: reproduces Claim 97 of BHM, arXiv 2010.08567.
- `global_check.py`: c_X(z) ≤ (z+p)/(4p) on (p, p+3] via ECH ratios.
- `nonmono68.py`: the (6,8) class, numerically.
- `certify_q1_helpers.py`: H_p and the last-index formula.

**Cremona certificates (Conjecture R)**
- `cremona.py`: exact Cremona reduction of (λb; λb_i, w(z)). If it succeeds at the ECH lower bound, that bound is c_X(z) exactly.
- `allopen.py`: all classes left open by Proposition 5, 40 random z each.
- `generic.py`: 10 classes, 60 points each.
- `ellp.py`: shows E(1,p) is rigid right of p.

**Authorship.** lp.py, classes.py and the Theorem P scripts were written by a separate Claude (Opus) instance acting as referee and then as author of Theorem P. The rest are the main session's.
