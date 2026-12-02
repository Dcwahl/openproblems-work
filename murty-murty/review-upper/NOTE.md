# Review of the explicit upper bound

* `brief.md`: what the referee (Gemini 4 Neon, via the Antigravity CLI) was asked to check.
* `attempt-under-review.md`: the version it reviewed. Line numbers in the report refer to this file.
* `P-proof.md`, `theorem-A.md`: the copies of `../proof.md` and `../sharp-lower-bound.md` it was given.
* `constants_K.py.txt`, `check_lemmas.py.txt`: the scripts it read.
* `review.md`: its report, with local file paths removed. Verdict: Theorems B and B′ are proved, and every step of the
  proof is marked correct. It asked for fixes outside the proof: qualify the parity remark (it applies to classical
  Type I sieves, not to Harman-type sieves), correct the Gabdullin and Montgomery–Vaughan citations, fix a display slip,
  and describe the check script accurately. All are applied in `../upper-bound.md` and the scripts.

The reference texts it was given (`refs/`) are extracted from the papers and are not included here.
Nothing here has been checked by a person.
