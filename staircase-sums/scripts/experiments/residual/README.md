# The residual family (PROOF_rational.md §3b–3e)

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

## §3d: Proposition G1, Theorem G, (6,8)

- `capformula.py`: library for Proposition G1 (cap as a maximum over the orthant), Lemmas G2–G3 (φ, C, gap0), Proposition G4 and the Theorem G onsets.
- `onset68.py`: Theorem 68. The a priori onset is t1 = 70, cap = H_2 on [0, 400] by two exact methods, plus the exact φ table, (R) and (Lt). Log: `onset68.log`.
- `certify_q1_G.py`: Corollary G′, re-certifying all 51 monotone q = 1 classes with per ≤ 26 plus (6,8) without Wormleighton (52/52). Log: `certify_q1_G.log`.
- `family_check.py`: Conjecture W instances, 2 ≤ p ≤ 12, 0 ≤ j ≤ 8 (99/99).
- `identity_check.py`: Proposition G1 against (2.7) and against the lattice-path DP.
- `general_check.py`: Theorem G's predictions on 99 domains, including random non-monotone polygons.
- `lp_general.py`: the referee's lattice-path DP over all convex lattice polygons, with no weight expansion. For (6,8) it equals H_2 for t ≤ 96 (`lp_general96.log`).

## §3e: Theorem Q and the census

- `pivq.py`: H, L0, S and ehr_z for a0 = p/q and a line (m′ + n′z)/c.
- `certq.py`: the Theorem Q certificate for one class ((L), (R), (Lt), Lemma Q3). Run on its own, it certifies (11;7,2,2,2,2). Log: `certq_11-7-2-2-2-2.log`.
- `range_scan.py`: an exact event sweep that extends c_X = λ to the whole interval [a0, a0 + ε1] for the five Theorem Q classes.
- `case7_2.py`: all checks for (11;7,2,2,2,2).
- `census.py` and `table.py`: the census of all 348 classes with per ≤ 26 (`census20.jsonl`, `census26.jsonl`, `table.log`).
- `pivot_test.py` and `sanity_pivot_test.py`: brute force of Lemmas Q1–Q3; the sanity test confirms that injected failures are detected.
- `delta0.py`: counterexamples showing H is not a lower bound for tangent lines (δ = 0) with q ≥ 2.
- `cremona_range.py`: Cremona packing certificates on the Theorem Q lines.
- `family2.py` and `famsearch2.py`: the family (p+4; p, 2⁴), p = 7, …, 23.
- `refQ/`: the referee's independent re-implementation, sharing no code with the above.
  - `lemma2_bf.py`: exact brute force of Lemmas Q1–Q3.
  - `caps.py`: its own capacity DP.
  - `certQ_indep.py`: its own certificates.
  - `thmG_check.py` and `thmG_family.py`: Corollary Q′ via Theorem G.
  - Logs are `results/residual/refQ_*.log`.
