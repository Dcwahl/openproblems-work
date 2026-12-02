# Lean formalizations

A Lean 4 + Mathlib project. It holds exact formal statements of the open problems we work on, plus whatever is proved about them. CI (`.github/workflows/lean.yml`) builds it on every push.

**A `sorry` here marks an open problem's statement, not a gap in a claimed proof.** Every `sorry` is listed by the CI job, and each must be the statement of an open problem, documented as such in its docstring.

| File | Contents |
|---|---|
| `OpenProblems/BEO/Defs.lean` | Tensor category, tensor functor, length, moderate growth, tensor-closed properties, finitely generated, finite, incompressible |
| `OpenProblems/BEO/Statement.lean` | `beo_inc`: every incompressible, finitely generated tensor category of moderate growth in characteristic p > 0 is finite. **Open**; equivalent to the Benson–Etingof–Ostrik conjecture by two unrefereed preprints (see `../beo-conjecture/01-statement.md`) |

Build locally:

```
cd lean
lake exe cache get
lake build
```
