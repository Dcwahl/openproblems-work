# Benson–Etingof–Ostrik conjecture: groundwork

openproblems.space problem `301370292206`: every symmetric tensor category of moderate growth in characteristic p > 0 fibres over Ver_{p^∞}.

**Status (2026-12-02).**
- The finite case was proved by Coulembier–Flake, [arXiv:2610.04096](https://arxiv.org/abs/2610.04096).
- Maximal nilpotence of the higher Verlinde categories was proved in [arXiv:2611.14810](https://arxiv.org/abs/2611.14810).
- Together these reduce the conjecture to one statement: *every incompressible, finitely generated tensor category of moderate growth is finite.* That statement is open. We have not solved it.
- The exact Lean statement of it compiles (`../lean/`); CI checks every push.
- Our top subcase, T1 (finitely many simples, no projectives), was attempted independently by Gemini and Claude and cross-reviewed. Neither attempt proves it. Under stated assumptions, both reduce it to one module-theoretic statement (★). See [`attempts/T1/STATUS.md`](attempts/T1/STATUS.md).

This folder is preparation, written so that a later attempt, by a person or a stronger model, can start further along.

| File | Contents |
|---|---|
| `01-statement.md` | Exact statement, definitions, what is proved, the reduction to the open core, a plain-language version |
| `02-literature.md` | What each relevant paper proves and assumes, and how much of it we read |
| `03-finite-proof-map.md` | The finite-case proof step by step, marking where it uses finitely many simples vs enough projectives |
| `04-subcases.md` | Ranked intermediate targets: (S) without (P), (P) without (S), incompressible ⇒ MN, necessary conditions |
| `05-lean-roadmap.md` | How to state the open core in Lean 4 + mathlib, and a staged plan |
| `attempts/` | Briefs for, and results of, independent model attempts on the targets. Results are cross-reviewed before we draw conclusions. |

## Rules we hold ourselves to

- Every claim cites a numbered statement in a paper. Our own observations are marked as such.
- "Read" means read, not checked. The two key results are unrefereed preprints.
- Nothing here claims progress on the conjecture unless the argument is written out and has survived review.

## Resuming

1. Re-run the arXiv searches first; this area moves monthly. Useful queries: "Benson-Etingof-Ostrik conjecture", "higher Verlinde categories", "incompressible tensor categories", "maximally nilpotent tensor category".
2. Fetch the papers in `02-literature.md` into `papers/<arXiv id>/`; that folder is not committed. `tools/grep_pdf.py` extracts the text.
3. Pick the top open target in `04-subcases.md` and read the latest `attempts/` before starting.
