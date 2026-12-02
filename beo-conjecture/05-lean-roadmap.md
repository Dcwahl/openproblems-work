# 5. Lean roadmap

Status (2026-12-02): **stage 1 done.** The exact statement of BEO-inc compiles against Mathlib, with one deliberate `sorry`. It lives in `../lean/` (Lean 4 `v4.37.0-rc1`, Mathlib at the same tag). CI (`../.github/workflows/lean.yml`) builds it on every push and lists every `sorry`.

## Why a formal statement is worth having

The open core can be stated without Verlinde categories or Frobenius functors (see `01-statement.md`):

> **BEO-inc.** Every incompressible, finitely generated tensor category of moderate growth over an algebraically closed field of characteristic p > 0 is finite.

A compiled Lean statement pins down every definition with no ambiguity. It also gives a future model a target it cannot fudge. The equivalence BEO ⇔ BEO-inc depends on two unrefereed preprints; it stays informal, and the docstrings say so.

## How each notion is formalized (`lean/OpenProblems/BEO/Defs.lean`)

| Notion | Formalization | Notes |
|---|---|---|
| Abelian, k-linear, symmetric monoidal, bilinear ⊗ | Mathlib instance arguments: `Abelian`, `Linear k`, `MonoidalCategory`, `MonoidalPreadditive`, `MonoidalLinear k`, `SymmetricCategory` | |
| Rigid | `RightRigidCategory` | In a symmetric category right duals are left duals via the braiding. Mathlib's `FGModuleCat k` has `RightRigidCategory` but no `RigidCategory` instance, so requiring `RigidCategory` would have excluded the main example. |
| Remaining tensor-category axioms | class `IsTensorCategory k C` | essentially small; finite-dimensional Homs; every object artinian and noetherian (finite length); `finrank k (End 𝟙) = 1` |
| Length | `Order.height (⊤ : Subobject X)`, valued in `ℕ∞` | Equals Jordan–Hölder length for finite-length objects |
| Moderate growth | `∀ X, ∃ K : ℕ, ∀ n, length (X^{⊗n}) ≤ K^n` | Natural-number K is no loss: take the ceiling |
| Finitely generated | some X such that every tensor-closed property holding at X holds everywhere | "Tensor-closed": contains 𝟙, closed under ⊗, right duals, ⊞, subobjects, quotients |
| Finite | `EnoughProjectives C ∧` finitely many simples up to iso | |
| Tensor functor | structure: functor with `Braided`, `Linear k`, preserves finite limits and colimits | Braided monoidal functors between symmetric categories are symmetric |
| Incompressible | every tensor functor to a tensor category in the same universes is full, faithful, and its essential image is closed under subobjects and quotients | Universe restriction: target categories live in the same universes as C. Harmless in practice (every tensor category is essentially small) but it is a formal choice. |

Sanity check (`#synth`, not committed): `FGModuleCat k` gets every instance argument from Mathlib (abelian, linear, monoidal, monoidal-preadditive, monoidal-linear, symmetric, right rigid). So the hypotheses of `beo_inc` are satisfiable and the statement is not vacuous for that reason.

## Known gaps between the Lean statement and the paper statement

- The equivalence BEO ⇔ BEO-inc is not formalized (it rests on 2610.04096 and 2611.14810).
- `Incompressible` quantifies only over targets in the same universes as C.
- The characteristic hypothesis is `CharP k p` with `p` prime; the field is `IsAlgClosed`.

## Next stages

1. ~~**Statement file.**~~ Done.
2. **Sanity lemmas** (small, genuinely provable):
   - (a) `FGModuleCat k` is a tensor category, finite, and incompressible. This is the first test that the definitions mean what they should.
   - (b) Moderate growth passes to tensor subcategories.
3. **BEO-fg ⇒ BEO-inc.** State BEO-fg ("admits a tensor functor to a finite tensor category") and prove the easy direction. It needs: a tensor subcategory of a finite tensor category is finite. That fact needs a reference and probably a real formalization effort.
4. **Partial results.** Whatever survives review in `attempts/` gets a Lean statement before it gets a Lean proof.

## Practical notes

- Install: `brew install elan-init` and then `elan` picks up `lean/lean-toolchain`. Run `lake exe cache get` before `lake build`; without the cache, Mathlib takes hours to compile.
- Disk: about 3.3 GB in `~/.elan` plus 7.8 GB in `lean/.lake`. Both are outside git (`lean/.gitignore`).
