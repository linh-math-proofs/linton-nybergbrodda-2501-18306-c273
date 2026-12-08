module

public import Mathlib.GroupTheory.PresentedGroup
public import Mathlib.GroupTheory.Solvable
public import Mathlib.GroupTheory.Commutator.Basic

@[expose] public section

namespace LNB2501C273

open scoped commutatorElement

/-- `G^(ω)`: the intersection of all finite terms `G^(n)` of the derived series of `G`
(`arXiv:2501.18306v1`, Section 2.7.1, PDF p. 132: `G^(i) = [G^(i-1), G^(i-1)]`, and `G` is
residually solvable iff `⋂ i, G^(i) = 1`; the transfinite derived series extends the derived
series to arbitrary ordinals, taking intersections at limit ordinals). -/
def derivedOmega (G : Type*) [instG : Group G] : Subgroup G :=
  ⨅ n : ℕ, derivedSeries G n

/-- `G^(ω+1) = [G^(ω), G^(ω)]`: the next term of the transfinite derived series after `G^(ω)`. -/
def derivedOmegaSucc (G : Type*) [instG : Group G] : Subgroup G :=
  ⁅derivedOmega G, derivedOmega G⁆

/-- The one-relator group `F / ⟨⟨w⟩⟩`, where `F = FreeGroup α` is the free group on `α` and
`⟨⟨w⟩⟩` is the normal closure of the single relator `w` (Mathlib's `PresentedGroup {w}`). -/
abbrev OneRelatorGroup {α : Type*} (w : FreeGroup α) : Type _ :=
  PresentedGroup ({w} : Set (FreeGroup α))

/-- `IsResidualRelator w r`: the word `r` witnesses Conjecture 2.7.3 for the one-relator group
`G = F / ⟨⟨w⟩⟩` (`arXiv:2501.18306v1`, PDF p. 133). The three clauses are, in order:

* `w ∈ r [⟨⟨r⟩⟩, ⟨⟨r⟩⟩]`, i.e. `r⁻¹ * w` lies in the commutator subgroup of the normal closure
  `⟨⟨r⟩⟩` of `r` in the free group `F`;
* `G^(ω) = ⟨⟨r⟩⟩_G`, the normal closure in `G` of the image of `r`;
* `G^(ω+1) = G^(ω)`. -/
def IsResidualRelator {α : Type*} (w r : FreeGroup α) : Prop :=
  r⁻¹ * w ∈ ⁅Subgroup.normalClosure ({r} : Set (FreeGroup α)),
      Subgroup.normalClosure ({r} : Set (FreeGroup α))⁆ ∧
    derivedOmega (OneRelatorGroup w) =
      Subgroup.normalClosure {PresentedGroup.mk ({w} : Set (FreeGroup α)) r} ∧
    derivedOmegaSucc (OneRelatorGroup w) = derivedOmega (OneRelatorGroup w)

/-- Conjecture 2.7.3 of `arXiv:2501.18306v1` (PDF p. 133; originally Conjecture 4.8 of
`arXiv:2407.09272`): for every one-relator group `G = F / ⟨⟨w⟩⟩` there is a word `r ∈ F` with
`w ∈ r [⟨⟨r⟩⟩, ⟨⟨r⟩⟩]` and `G^(ω+1) = G^(ω) = ⟨⟨r⟩⟩_G`. The generating set `α` ranges over all
types (free groups of arbitrary rank). -/
def DerivedSeriesConjecture : Prop :=
  ∀ (α : Type) (w : FreeGroup α), ∃ r : FreeGroup α, IsResidualRelator w r

/-- The relator `[t a t⁻¹, a] a⁻¹` of the Baumslag–Gersten group
`BG(1,2) = ⟨a, t | [a^t, a] = a⟩` (`arXiv:2501.18306v1`, Section 2.7.1, PDF p. 132), written
with `a = of 0`, `t = of 1` and Mathlib's commutator `⁅x, y⁆ = x * y * x⁻¹ * y⁻¹`. -/
def bgRelator : FreeGroup (Fin 2) :=
  ⁅(FreeGroup.of 1 * FreeGroup.of 0 * (FreeGroup.of 1)⁻¹ : FreeGroup (Fin 2)), FreeGroup.of 0⁆ *
    (FreeGroup.of 0)⁻¹

/-- The relator `[a, b]` of the free abelian group `ℤ² = ⟨a, b | [a, b] = 1⟩`
(`arXiv:2501.18306v1`, Section 1.7, PDF p. 62), with `a = of 0`, `b = of 1`. -/
def torusRelator : FreeGroup (Fin 2) :=
  ⁅(FreeGroup.of 0 : FreeGroup (Fin 2)), FreeGroup.of 1⁆

/-- Anchor 1 (rank one): every one-relator group on a single generator, i.e. every cyclic group
`⟨a | a^n⟩` (`n ∈ ℤ`), is abelian, hence residually solvable, and `r = w` witnesses the conjecture
(`G^(ω) = 1 = ⟨⟨w⟩⟩_G`). -/
theorem sanity_cyclic (w : FreeGroup Unit) : IsResidualRelator w w := by
  sorry

/-- Anchor 2 (`arXiv:2501.18306v1`, PDF p. 62: `ℤ² = ⟨a, b | [a, b] = 1⟩`): the free abelian group
of rank two has `H^2(G) ≠ 0` (its relator lies in `[F, F]`), is residually solvable, and `r = w`
witnesses the conjecture. -/
theorem sanity_torus : IsResidualRelator torusRelator torusRelator := by
  sorry

/-- Anchor 3 (the coset condition is not vacuous): for `ℤ² = ⟨a, b | [a, b]⟩` the word `r = a` is
not a witness, because `a⁻¹ [a, b]` has exponent sum `-1` and so lies outside `[F, F]`, hence
outside `[⟨⟨a⟩⟩, ⟨⟨a⟩⟩]`. -/
theorem sanity_torus_not_generator : ¬ IsResidualRelator torusRelator (FreeGroup.of 0) := by
  sorry

/-- Anchor 4 (`arXiv:2501.18306v1`, Section 2.7.1, PDF p. 132): in the Baumslag–Gersten group
`BG(1,2) = ⟨a, t | [a^t, a] = a⟩` one has `G^(1) = G^(2) = ⟨⟨a⟩⟩`, so `G^(ω+1) = G^(ω) = ⟨⟨a⟩⟩_G`
and the word `r = a⁻¹` witnesses the conjecture (`w = [a^t, a] a⁻¹ ∈ a⁻¹ [⟨⟨a⟩⟩, ⟨⟨a⟩⟩]`); this
group is not residually solvable. -/
theorem sanity_baumslag_gersten :
    IsResidualRelator bgRelator (FreeGroup.of 0 : FreeGroup (Fin 2))⁻¹ := by
  sorry

/-- The truth value of Conjecture 2.7.3 (open). -/
def answer : Bool := sorry

/-- Main target: decide Conjecture 2.7.3 of `arXiv:2501.18306v1` (PDF p. 133). -/
theorem main_target :
    if answer then DerivedSeriesConjecture else ¬ DerivedSeriesConjecture := by
  sorry

end LNB2501C273
