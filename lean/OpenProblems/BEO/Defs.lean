import Mathlib

/-!
# Definitions for the open core of the Benson–Etingof–Ostrik conjecture

We formalize just enough to *state* `BEO-inc` (see `beo-conjecture/01-statement.md`):

> Every incompressible, finitely generated tensor category of moderate growth over an
> algebraically closed field of characteristic `p > 0` is finite.

By Coulembier–Flake (arXiv:2610.04096, Prop. 4.16 and Thm. 4.7) and Coulembier–Flake–Newton–Ostrik
(arXiv:2611.14810, Prop. 4.4), this is equivalent to the full Benson–Etingof–Ostrik conjecture
(Duke Math. J. 172 (2023), Conj. 1.4). That equivalence is *not* formalized here; it rests on
unrefereed preprints.

Conventions follow Coulembier–Flake §2.2.1: a tensor category is an essentially small `k`-linear
abelian category with finite-dimensional Hom spaces and objects of finite length, with a symmetric
rigid monoidal structure, bilinear tensor product and `End(𝟙) = k`.

We require only right duals (`RightRigidCategory`): in a symmetric monoidal category a right dual
is also a left dual via the symmetry, so this is the usual notion. (Mathlib's `FGModuleCat k` is an
instance of `RightRigidCategory` but not of `RigidCategory`.)
-/

open CategoryTheory MonoidalCategory Limits

universe v u

namespace OpenProblems.BEO

variable (k : Type*) [Field k]

/-- The `k`-linear structure and the finiteness axioms of a (symmetric) tensor category,
on top of the instance arguments that carry the abelian, monoidal, symmetric and rigid structure. -/
class IsTensorCategory (C : Type u) [Category.{v} C] [Abelian C] [Linear k C]
    [MonoidalCategory C] [MonoidalPreadditive C] [MonoidalLinear k C]
    [SymmetricCategory C] [RightRigidCategory C] : Prop where
  essentiallySmall : EssentiallySmall.{v} C
  finiteDimensional_hom : ∀ X Y : C, FiniteDimensional k (X ⟶ Y)
  artinian : ∀ X : C, IsArtinianObject X
  noetherian : ∀ X : C, IsNoetherianObject X
  finrank_end_unit : Module.finrank k (𝟙_ C ⟶ 𝟙_ C) = 1

variable {C : Type u} [Category.{v} C]

/-- The `n`-th tensor power `X^{⊗ n}`. -/
def tensorPow [MonoidalCategory C] (X : C) : ℕ → C
  | 0 => 𝟙_ C
  | n + 1 => X ⊗ tensorPow X n

/-- The length of an object, as the height of the top element of its lattice of subobjects. In an
abelian category in which every object has finite length this is the Jordan–Hölder length. -/
noncomputable def length (X : C) : ℕ∞ :=
  Order.height (⊤ : Subobject X)

variable (C) in
/-- Moderate growth: the lengths of tensor powers of each object grow at most exponentially. -/
def ModerateGrowth [MonoidalCategory C] : Prop :=
  ∀ X : C, ∃ K : ℕ, ∀ n : ℕ, length (tensorPow X n) ≤ (K : ℕ∞) ^ n

/-- A property of objects is *closed under the tensor-category operations* if it contains the
unit and is closed under tensor products, right duals, binary biproducts, subobjects and quotients.
The objects satisfying such a property form a tensor subcategory. -/
structure IsTensorClosed [Abelian C] [MonoidalCategory C] [RightRigidCategory C] (P : C → Prop) :
    Prop where
  unit : P (𝟙_ C)
  tensor : ∀ {X Y : C}, P X → P Y → P (X ⊗ Y)
  dual : ∀ {X : C}, P X → P Xᘁ
  biprod : ∀ {X Y : C}, P X → P Y → P (X ⊞ Y)
  sub : ∀ {X Y : C} (f : X ⟶ Y) [Mono f], P Y → P X
  quot : ∀ {X Y : C} (f : X ⟶ Y) [Epi f], P X → P Y

variable (C) in
/-- A tensor category is *finitely generated* if some object `X` generates it: every tensor-closed
property of objects that holds for `X` holds for every object. -/
def FinitelyGenerated [Abelian C] [MonoidalCategory C] [RightRigidCategory C] : Prop :=
  ∃ X : C, ∀ P : C → Prop, IsTensorClosed P → P X → ∀ Y, P Y

variable (C) in
/-- Finitely many simple objects up to isomorphism. -/
def FinitelyManySimples [HasZeroMorphisms C] : Prop :=
  ∃ (n : ℕ) (S : Fin n → C), ∀ X : C, Simple X → ∃ i, Nonempty (X ≅ S i)

variable (C) in
/-- A *finite* tensor category: enough projectives and finitely many simple objects. -/
def IsFinite [HasZeroMorphisms C] : Prop :=
  EnoughProjectives C ∧ FinitelyManySimples C

/-- A tensor functor: an exact `k`-linear symmetric monoidal functor. -/
structure TensorFunctor (C : Type u) [Category.{v} C] [Abelian C] [Linear k C]
    [MonoidalCategory C] [SymmetricCategory C]
    (D : Type u) [Category.{v} D] [Abelian D] [Linear k D]
    [MonoidalCategory D] [SymmetricCategory D] where
  /-- The underlying functor. -/
  F : C ⥤ D
  [braided : F.Braided]
  [linear : F.Linear k]
  [preservesFiniteLimits : PreservesFiniteLimits F]
  [preservesFiniteColimits : PreservesFiniteColimits F]

/-- A tensor category is *incompressible* if every tensor functor out of it (to a tensor category
in the same universes) is fully faithful with essential image closed under subobjects and
quotients, i.e. an equivalence onto a tensor subcategory. -/
def Incompressible (C : Type u) [Category.{v} C] [Abelian C] [Linear k C]
    [MonoidalCategory C] [MonoidalPreadditive C] [MonoidalLinear k C]
    [SymmetricCategory C] [RightRigidCategory C] : Prop :=
  ∀ (D : Type u) [Category.{v} D] [Abelian D] [Linear k D]
    [MonoidalCategory D] [MonoidalPreadditive D] [MonoidalLinear k D]
    [SymmetricCategory D] [RightRigidCategory D] [IsTensorCategory k D]
    (Φ : TensorFunctor k C D),
    Φ.F.Full ∧ Φ.F.Faithful ∧
      (∀ {Y Z : D} (f : Y ⟶ Z) [Mono f], (∃ X, Nonempty (Φ.F.obj X ≅ Z)) →
        ∃ X, Nonempty (Φ.F.obj X ≅ Y)) ∧
      (∀ {Y Z : D} (f : Y ⟶ Z) [Epi f], (∃ X, Nonempty (Φ.F.obj X ≅ Y)) →
        ∃ X, Nonempty (Φ.F.obj X ≅ Z))

end OpenProblems.BEO
