# Referee review (Gemini 4 Carbon)

* `brief.md`: what the referee (Gemini 4 Carbon, High, via the Antigravity CLI, 2026-12-03) was asked to do: find
  errors in `lifting.md` and `crown.md`, assuming nothing beyond published theorems and standard facts.
* `lifting.md`, `crown.md`, `README.md`: the versions it was given. Line numbers in the report refer to these copies;
  the current versions are in the parent folder.
* `*.txt`: the scripts it read. It could not run them.
* `review.md`: its report, with local file paths removed.

**Verdict.** No theorem is wrong. Theorem A, Corollary B, the §4 decompositions (Figs. 38, 39) and Props. 1–5, Cor. 4
and Lemma 6 of `crown.md` are "substantively proved", subject to local fixes. It found no earlier work proving Theorem
A, Corollary B, or general-gate decompositions for Figs. 35, 38 or 39 ("not known to me").

**What it found, and what we did** (all applied in the parent folder):

| Point | Our check | Change |
|---|---|---|
| Lemma 1(a) needs *-algebras: as written, C = C′ = span{1, \|0⟩⟨1\|} is a counterexample | Correct | "*-algebras" in the statement; the proof now says why the slices are †-closed |
| §0 says every gate is an isometry except one at f; false for §4, where there is no f and gates discard leftover wires | Correct | §0 reworded; §4 now explains F = C in the first lift and why leftover wires carry an input-independent state |
| Corollary B: the lattice sentence must keep "unless crown"; Cor. 4.25(a), (b) is cited for exactness | Correct | "If, in addition, …"; the case \|A\| ≤ 2 or \|B\| ≤ 2 now cites Thm. 3.18 + Cor. 4.23 + Prop. 4.15 directly |
| `crown.md` Prop. 1: the B2, B3 conditions are R_111 = zyz⁻¹xz and R_111 = xzx⁻¹yx, not [y, ξ2] = 1 and [z, ξ3] = 1 | Correct about the wording. Its permutation counterexample is wrong: there xz is a 4-cycle, so all three r-words agree. In fact the three commutation conditions together are equivalent to the relations | Proof rewritten. New remark: r2⁻¹r3 = x⁻¹(y⁻¹ξ2yξ2⁻¹)x and cyclically, so Γ is also presented by any two of the commutation relations (checked numerically on random unitaries) |
| Cor. 4: "factor through bΓ/N" must mean continuously | Correct | Restated via the continuous extension σ̂ |
| §5: the arc argument needs x, y, z non-scalar; for one non-scalar ξ, x = 1 is a counterexample | Correct (we checked its example) | Hypothesis added; it is automatic when two or more ξ's are non-scalar |
| Norms unspecified | Correct | Operator norm stated in Prop. 2; Frobenius for the scripts |
| §6 and README call uncertified floating-point solutions "exact" and the monomial conjecture "refuted" | Correct | Marked numerical; certification gap stated (√(24c) ≈ 1.1e-6 residual bound); rigorous non-Clifford examples via Prop. 3 noted; the triple-commutator refutation is marked as proved, since ρ_g ∈ R_ex |
| README: "Fig. 35 with e and f added" misplaces the modifier | Correct | Reworded |
| Could not check the Fig. 38 / 39 labels (no figures in the text) | We matched them by viewing the figure images of arXiv:2001.07774 | None |
| Could not check `icosa_5` (not bundled, not in §7) | — | `fg_icosa_5` and its best ring data are now in `data/`, in §7's table and in CI; image order 120 checked |

The reference texts it was given (`refs/`) are extracted from the papers and are not included here.
Nothing here has been checked by a person.
