# Integer a0 in general (PROOF_rational.md §3f, Theorem 6)

Run these from this folder with Python 3 and numpy; the scripts add the repo's `scripts/` and `experiments/residual/` to the path. Logs are in `../../../results/qone/`.

- `wclosed.py`: Lemma W1 (H_p as a one-variable maximum) and Theorem W (cap of W(p,j) = H_p). Covers the closed form for p ≤ 40, an exhaustive check, the explicit orthant point, and negative levels.
- `conic.py`: Proposition CB (conic bundles), brute force.
- `polylib.py`: lattice-polygon helpers (hull, Pick, normal form, lattice width, placements).
- `polyenum.py`, `enum2.py` and `filtercheck.py`: the agent's classification of polygons with I = p and B = 2p+2, by growth within the layer Q(−1), to I ≤ 17. The output is `polys_B2i2.json` and `nonhyper_B2i2_to17.json`.
- `toric.py` and `toric_check.py`: the weight-free F_unc(L) = max{χ(A) : A·D_Ω = L} on the minimal resolution of Ω's normal fan. It equals H_p for width-2 polygons and is ≤ H_p for the 18 exceptions.
- `classify.py`: the weight route for the 18 exceptions, via Proposition G1 and Theorem G (exact). Output: `classify.json`.
- `lt_check.py`: (R) and (Lt) from the no-expansion lattice-path DP.
- `hyper_extra.py`: weight expansions of width-2 placements, which are all W(p,j) for p ≤ 13.
- `refW/`: the referee's independent code.
  - `thmW.py`: Theorem W for p = 13..16.
  - `cb.py`: Proposition CB.
  - `width2.py`: toric F_unc on width-2 classes.
  - `strip_enum.py`: an independent polygon enumeration that pairs boundary chains by area, with no growth lemma. Run it as `strip_enum.py 24 5`, or `40 7`.
  - `exc.py`: the 18 exceptions.
  - `diag.py`: the lattice-path convention example.
