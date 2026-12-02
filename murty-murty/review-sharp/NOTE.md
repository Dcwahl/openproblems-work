# Review of the sharp lower bound

* `brief.md`: what the referee (Gemini 4 Neon, via the Antigravity CLI) was asked to check.
* `attempt-under-review.md`: the version it reviewed. Line numbers in the report refer to this file.
* `P-proof.md`: the copy of `../proof.md` it was given (cited there as [P]).
* `npos.c.txt`: the numerics code it read.
* `review.md`: its report, with local file paths removed. Verdict: Theorem A is proved. The report lists local gaps
  (an empty-range case in Lemma 2, summation ranges left implicit in Propositions 5 and 6, a missing log factor and a
  domain slip in the informal §4) and recommends fixes. All are applied in `../sharp-lower-bound.md`.

The reference texts it was given (`refs/`) are extracted from the papers and are not included here.
Nothing here has been checked by a person.
