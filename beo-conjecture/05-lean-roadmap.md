# 5. Lean roadmap

Status: Lean is not yet installed on this machine, so nothing here has been compiled. Claims about what mathlib contains come from memory (mathlib as of mid-2026). Check them against current mathlib before relying on them.

## Why a formal statement is worth having

The open core can be stated without Verlinde categories or Frobenius functors (see `01-statement.md`):

> **BEO-inc.** Every incompressible, finitely generated tensor category of moderate growth over an algebraically closed field of characteristic p > 0 is finite.

A compiled Lean statement pins down every definition with no ambiguity. It also gives a future model a target it cannot fudge. The equivalence BEO ⇔ BEO-inc depends on two unrefereed preprints; it would stay informal, and that should be said wherever the formal statement is used.

## What is needed and where it might come from

| Notion | Likely in mathlib? | Notes |
|---|---|---|
| k-linear, abelian, monoidal, braided/symmetric categories | yes | `CategoryTheory.Linear`, `Abelian`, `MonoidalCategory`, `SymmetricCategory` |
| Rigid (duals) | yes | `ExactPairing`, `HasLeftDual`/`HasRightDual`, `RigidCategory` |
| Hom spaces finite-dimensional; End(1) = k | assemble | `FiniteDimensional k (X ⟶ Y)` and an iso `End (𝟙_ C) ≃ₗ k` |
| Finite length of objects; length as a number | partly | Artinian and noetherian objects exist for subobject lattices; a `length` function on objects may be missing |
| Tensor functor (exact + symmetric monoidal + linear) | assemble | `Functor.Monoidal`/`Braided`, `PreservesFiniteLimits`/`Colimits`, `Functor.Linear` |
| Tensor subcategory; finitely generated | **missing** | Define as the smallest full subcategory containing X that is closed under ⊗, duals, direct sums and subquotients |
| Incompressible | **missing** | Every tensor functor out of C is fully faithful with image closed under subquotients |
| Moderate growth | **missing** | ∃ K, ∀ n, length(X^{⊗n}) ≤ K^n; needs length |
| Finite tensor category | partly | `EnoughProjectives` exists; "finitely many simples up to iso" must be assembled |

## Staged targets

1. **Statement file.** `BEO/Defs.lean` holds the definitions above, with no `sorry` in any definition. `BEO/Statement.lean` holds `theorem beo_inc : ... := sorry`. CI builds both and reports exactly one `sorry`.
2. **Sanity lemmas** (small and genuinely provable):
   - (a) Moderate growth passes to tensor subcategories.
   - (b) A tensor subcategory of a finitely generated category need not be finitely generated. This one is only a remark; skip it.
   - (c) Vec_k is finite and incompressible.
3. **Typed BEO-fg.** State BEO-fg ("admits a tensor functor to a finite tensor category") and prove BEO-fg ⇒ BEO-inc. This direction is "obvious" per Coulembier–Flake, but it uses the fact that a tensor subcategory of a finite tensor category is finite (needs a reference).

## Practical setup (when we do it)

- Install `elan` and create a Lake project that depends on mathlib. Use `lake exe cache get` to fetch prebuilt mathlib, a few GB.
- Add a GitHub Actions workflow that runs `lake build`. The site's join guide asks for a public repo whose automatic checks build the proof.
