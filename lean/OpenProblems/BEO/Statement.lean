import OpenProblems.BEO.Defs

/-!
# The open core of the Benson–Etingof–Ostrik conjecture (statement only)

This is an **open problem**. The `sorry` below is deliberate: this file pins down the exact
statement so that a proof attempt has an unambiguous target. Do not read the presence of this
theorem as a claim that it has been proved.
-/

open CategoryTheory MonoidalCategory

universe v u

namespace OpenProblems.BEO

/-- **BEO-inc** (open). Over an algebraically closed field of characteristic `p > 0`, every
incompressible, finitely generated tensor category of moderate growth is finite.

Equivalent to the Benson–Etingof–Ostrik conjecture by arXiv:2610.04096 (Prop. 4.16, Thm. 4.7)
and arXiv:2611.14810 (Prop. 4.4); that equivalence is not formalized here. -/
theorem beo_inc (k : Type*) [Field k] [IsAlgClosed k] (p : ℕ) [Fact p.Prime] [CharP k p]
    (C : Type u) [Category.{v} C] [Abelian C] [Linear k C]
    [MonoidalCategory C] [MonoidalPreadditive C] [MonoidalLinear k C]
    [SymmetricCategory C] [RightRigidCategory C] [IsTensorCategory k C]
    (hfg : FinitelyGenerated C) (hmg : ModerateGrowth C) (hinc : Incompressible k C) :
    IsFinite C := by
  sorry

end OpenProblems.BEO
