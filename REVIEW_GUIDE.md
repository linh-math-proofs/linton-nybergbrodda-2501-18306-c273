# Review guide: Counterexamples to a Conjecture on the Derived Series of One-Relator Groups

This guide is for human readers auditing the formalization on GitHub without installing Lean. The accompanying mathematical exposition is in [`NOTE.pdf`](NOTE.pdf).

- **Permanent archive (Zenodo Concept DOI):** [https://doi.org/10.5281/zenodo.24968896](https://doi.org/10.5281/zenodo.24968896)
- **Source problem:** [arXiv:2501.18306](https://arxiv.org/abs/2501.18306)
- **Pinned toolchain:** `leanprover/lean4:v4.35.0`, Mathlib `56a005855ea1`

## 1. The trusted specification

A single standalone specification file, [`Challenge.lean`](Challenge.lean), fixes what is proved. It imports only Mathlib submodules and contains the definitions, sanity anchors, and target theorem statement(s). **This is the only Lean file whose mathematical meaning a human reviewer needs to check; Lean's kernel and Comparator check everything else.**

| file | lines | SHA-256 |
|---|---:|---|
| [`Challenge.lean`](Challenge.lean) | 96 | `696cf397a1ba0a4c9685677496e1df11550554c71995aae22b1761d62106d1f5` |
| [`Defs.lean`](Defs.lean) | 62 | `78822fba1ba02226c70df5f42cfeb527364472ae523010c83389c8e99c602b0a` |
| [`comparator.json`](comparator.json) | 15 | `426879d2b0ec06ce87fe621a2c36c22cfce55066005cdcc244d082f2f5dd8a24` |

**Comparator verification contract (`comparator.json`):**

- **Target theorem(s):** `LNB2501C273.main_target`
- **Exported answer/definition(s):** `LNB2501C273.answer`
- **Permitted axioms:** `propext, Classical.choice, Quot.sound`

### Verbatim `Challenge.lean`

```lean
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
```

## 2. Dictionary to the paper and mechanization boundary

- **Formalized scope:** Lean verifies the disproof of Conjecture 2.7.3 using the primary length-14 bicyclic-unit counterexample. It does not formalize the separate BG(1,3) counterexample.
- **Statement divergences from source paper:** None.

## 3. Proof architecture and module map

Total Lean source: **6 modules** (**3,843 lines**).

| module | lines | key declarations / role |
|---|---:|---|
| [`Challenge.lean`](Challenge.lean) | 96 | `derivedOmega` (L17), `derivedOmegaSucc` (L21), `OneRelatorGroup` (L26), `IsResidualRelator` (L36), `DerivedSeriesConjecture` (L47), `bgRelator` (L53), +7 more |
| [`Defs.lean`](Defs.lean) | 62 | `derivedOmega` (L17), `derivedOmegaSucc` (L21), `OneRelatorGroup` (L26), `IsResidualRelator` (L36), `DerivedSeriesConjecture` (L47), `bgRelator` (L53), +1 more |
| [`Freiheitssatz.lean`](Freiheitssatz.lean) | 2056 | Section 1: Exponent sums and word reduction helpers — `listExpSum` (L23), `listExpSum_append` (L27), `expSum` (L36), `expSumInt` (L40), `expSumInt_one` (L43), `expSumInt_mul` (L46), +55 more |
| [`HnnEmbed.lean`](HnnEmbed.lean) | 289 | `rightCosetSetoid` (L18), `rep` (L31), `rep_spec` (L36), `rep_eq_of_mem` (L46), `rep_mul_left` (L53), `rep_eq_one_iff` (L57), +18 more |
| [`SanovResidual.lean`](SanovResidual.lean) | 738 | Part 1: Sanov's representation `F₂ ↪ SL₂(ℤ)` and residual solvability of `F₂` — `SL2Z` (L20), `matA` (L22), `matB` (L23), `matA_npow_val` (L25), `matB_npow_val` (L32), `matA_zpow_val` (L39), +47 more |
| [`Solution.lean`](Solution.lean) | 602 | Counterexample relator `w = a t a⁴ t⁻¹ a t a⁻⁴ t⁻¹` in `F(a, t)` — `aGen` (L20), `tGen` (L21), `wRel` (L24), `Xconj` (L28), `Xconj_zpow` (L31), `wRel_eq_Xconj` (L37), +27 more |

## 4. Verification checks and anti-cheating scan

- **Static forbidden-token scan:** `files=6 violations=0` (strips Lean comments and string literals, then rejects `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque`, `partial def`, `csimp`, `skipKernelTC`, `Lean.Elab`, `Lean.Meta`, `IO.`, and `unsafeCast`; `Challenge.lean` target stubs exempt from `sorry` only).
- **Kernel & Comparator replay:** Verified with `lake build`, `leanchecker`, and `lake comparator --paranoid` against `comparator.json`.
- **CI mechanical preflight:** [`.github/workflows/palomar-preflight.yml`](.github/workflows/palomar-preflight.yml) runs Palomar's independent verification workflow on pushes to `main`.
- **Companion numerical/finite sanity check:** [`scripts/verify_alt.py`](scripts/verify_alt.py) (Python 3 standard library only) (accompanies the paper proof for finite/numerical cross-checks; not a formal proof).
- **Pinned Lake packages (`lake-manifest.json`):** `mathlib` (`56a005855e`), `plausible` (`dfa4f38190`), `LeanSearchClient` (`d6b4c7be5b`), `importGraph` (`a41f0e9a4d`), `proofwidgets` (`df72b022e5`), `aesop` (`4a174c490d`), `Qq` (`dce0ad79c4`), `batteries` (`66e469188f`), `Cli` (`c24fe6078c`)

## 5. Trust base and axioms

**Trusted:**
- The Lean `v4.35.0` kernel.
- Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679` and its dependencies pinned in `lake-manifest.json`.
- [`Challenge.lean`](Challenge.lean) and the Mathlib definitions it references.

**Not trusted:** All proof modules (`Solution.lean` and helper modules) are compiled from source and checked by Lean's kernel.

Every verified theorem depends only on Lean's three standard axioms: `propext` (propositional extensionality), `Classical.choice` (axiom of choice), and `Quot.sound` (soundness of quotient types). There is no `sorry`, no `native_decide`, and no custom axiom in any proof module (`Defs.lean`, `Solution.lean`, and helper modules); `Challenge.lean` uses `sorry` stubs by design as the problem specification.

To inspect the axioms locally after `lake build`:

```bash
lake env lean --stdin <<< $'import Solution\n#print axioms LNB2501C273.main_target'
```
