# Language pass and meaning check (2026-12-03)

After the referee's fixes (`../NOTE.md`), a separate Claude instance (Opus 5.5), with no part in writing the
originals, edited `lifting.md`, `crown.md` and `README.md` for readability. It added abstracts and introductions,
described the Lorenz–Barrett figures in words, gathered the hedges into a "Scope" paragraph and condensed the record of
refuted working conjectures. It was told not to change any mathematical content.

* `CHANGES.md`: the editor's account.
  * §2: every place where the wording of a claim changed.
  * §3: eighteen queries it raised about the originals.
  * §4: the fixes Claude made in answer to those queries. Several corrected real imprecisions: a cost threshold that one
    table row exceeded; a claim about `pt0` contradicted by the table; an over-broad "equivalently" in §8; the
    diamond-norm step of Prop. 2.
  * §5: the fixes made after the meaning check.
* `brief.md`, `review.md`: the brief to Gemini 4 Carbon and its report, which compares the versions before and after the
  edit. Line references in `review.md` are to the edited versions as Carbon saw them, before the §5 fixes.
  * Verdict: no lemma, theorem or proof changed meaning; the resolutions in §4 are right; six slips in the new
    abstracts and introductions need fixing.
  * All six are fixed (`CHANGES.md` §5).

The versions before the edit are in the git history (commit eeccbb9). Nothing here has been checked by a person.
