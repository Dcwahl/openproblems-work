# Checks for PROOF_rational.md (Lemma E, Lemma R, the residual family)

Most of these scripts were written by the referee, a separate Claude (Opus) instance; rational.py is the main session's. Run them from this folder.

- `ech.py`: ECH capacities of convex toric domains by two independent methods:
  - CGHMP's sequence subtraction (2.7);
  - a DP over convex lattice paths.
- `check_cap.py`: the two methods agree.
- `genweights.py`: negative weight expansions of lattice domains in general position (including non-monotone ones), and Lemma E's lower bound.
- `nonmono_checks.py`:
  - CGHMP footnote 9's constants;
  - (6.3) on the domains (6, 8), (8, 16) and (12, 36);
  - Lemma E's bound against the exact cap.
- `residual.py`, `general_polys.py`: the residual family, and which (per, vol) are realised.
- `corR_check.py`: non-residual rational domains fail (6.3).
- `lemmaR.py`, `rational.py`: exact checks of Lemma R.
- `worm_display.py`: the misprint in the first display of Wormleighton's Theorem 5.11.
