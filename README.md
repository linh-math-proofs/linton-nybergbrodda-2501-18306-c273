# Counterexamples to a Conjecture on the Derived Series of One-Relator Groups

[![Palomar Verified (PALOMAR-2026-12-18-000081)](https://img.shields.io/badge/Palomar-Verified-2ea44f)](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000081&version=1) [![Palomar Mechanical Preflight](https://github.com/linh-math-proofs/linton-nybergbrodda-2501-18306-c273/actions/workflows/palomar-preflight.yml/badge.svg)](https://github.com/linh-math-proofs/linton-nybergbrodda-2501-18306-c273/actions/workflows/palomar-preflight.yml)

**Author:** Linh V. H. Le (ORCID: [0009-0009-4743-5806](https://orcid.org/0009-0009-4743-5806))  
**Palomar Registry (Lean-verified):** [PALOMAR-2026-12-18-000081](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000081&version=1)  
**Zenodo Archive (Concept DOI):** [https://doi.org/10.5281/zenodo.24968895](https://doi.org/10.5281/zenodo.24968895)  
**Source Problem:** [arXiv:2501.18306](https://arxiv.org/abs/2501.18306)  
**Read:** [Overview](OVERVIEW.pdf) · [Research Note](RESEARCH_NOTE.pdf) · [Review Guide](REVIEW_GUIDE.md) · [Palomar Registry](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000081&version=1)

## Quick Idea (Overview)

[![Research Overview](OVERVIEW.png)](OVERVIEW.pdf)

**Download:** [Overview PDF](https://github.com/linh-math-proofs/linton-nybergbrodda-2501-18306-c273/raw/main/OVERVIEW.pdf) · [Research Note PDF](https://github.com/linh-math-proofs/linton-nybergbrodda-2501-18306-c273/raw/main/RESEARCH_NOTE.pdf) · [Preview PDFs on Zenodo](https://doi.org/10.5281/zenodo.24968895)

We refute Conjecture 2.7.3 of Linton and Nyberg-Brodda (originally Conjecture 4.8 of Linton, Bull. Lond. Math. Soc. 2026), which asserts that every one-relator group G = F/⟨⟨w⟩⟩ admits a word r ∈ F with w ∈ r[⟨⟨r⟩⟩, ⟨⟨r⟩⟩] and G^(ω+1) = G^(ω) = ⟨⟨r⟩⟩_G. We exhibit two explicit torsion-free two-generator counterexamples: a length-14 relator w = a t a^4 t^-1 a t a^-4 t^-1 lifted from a bicyclic unit in ℤ[C_2 * ℤ]^× (giving G^(ω+1) = G^(ω) = ⟨⟨a^2⟩⟩_G ≠ 1 and G/G^(ω) ≅ C_2 * ℤ, yet admitting no witness r), and the Baumslag-Gersten group BG(1,3) = ⟨a, t | [t a t^-1, a] = a^2⟩ (which we show is not residually solvable and likewise admits no witness r). The disproof via the length-14 counterexample is formally verified in Lean using only standard axioms.

- **Axioms.** Every verified theorem depends only on Lean's three standard axioms (`propext`, `Classical.choice`, `Quot.sound`). There is no `sorry`, no `native_decide`, and no custom axiom in any proof module (`Defs.lean`, `Solution.lean`, and helper modules); `Challenge.lean` holds `sorry` stubs by design as the challenge specification.
- **Versions.** Lean `v4.35.0` (`leanprover/lean4:v4.35.0`) and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- **Size.** 6 Lean modules (3,843 lines total), including the 96-line standalone specification [`Challenge.lean`](Challenge.lean).

## What is proved

The formal statement is fixed in [`Challenge.lean`](Challenge.lean) (96 lines, SHA-256 `696cf397a1ba0a4c…`), which imports only Mathlib and contains the definitions, sanity anchors, and target theorem statement(s). What a human reviewer must check is only `Challenge.lean` and the Mathlib definitions it uses; Lean's kernel checks everything else.

| declaration | role | module |
|---|---|---|
| `LNB2501C273.answer` | exported answer / definition | [`Challenge.lean`](Challenge.lean) / [`Solution.lean`](Solution.lean) |
| `LNB2501C273.main_target` | main verified theorem | [`Challenge.lean`](Challenge.lean) / [`Solution.lean`](Solution.lean) |

**Dictionary to the paper:**

| Lean | Paper |
|---|---|
| `LNB2501C273.derivedOmega` | G^(ω) = ⋂_{n ≥ 0} G^(n) |
| `LNB2501C273.derivedOmegaSucc` | G^(ω+1) = [G^(ω), G^(ω)] |
| `LNB2501C273.OneRelatorGroup` | One-relator group G = F(α) / ⟨⟨w⟩⟩_F |
| `LNB2501C273.IsResidualRelator` | Witness condition: r^-1 w ∈ [⟨⟨r⟩⟩_F, ⟨⟨r⟩⟩_F], G^(ω) = ⟨⟨q(r)⟩⟩_G, and G^(ω+1) = G^(ω) |
| `LNB2501C273.DerivedSeriesConjecture` | Conjecture 2.7.3 of Linton-Nyberg-Brodda (Conjecture 4.8 of Linton) |
| `LNB2501C273.wRel` | Length-14 counterexample relator w = a t a^4 t^-1 a t a^-4 t^-1 ∈ F(a, t) |
| `LNB2501C273.H_le_derivedOmega` | H = ⟨⟨q(a^2)⟩⟩_G ≤ G^(ω) (Lemma 3) |
| `LNB2501C273.SanovResidual.derivedOmega_c2_free_z` | Residual solvability of Q = ⟨a, t | a^2 = 1⟩ ≅ C_2 * ℤ (Theorem 1(ii)) |
| `LNB2501C273.derivedOmega_wRel_eq_H` | G^(ω) = ⟨⟨q(a^2)⟩⟩_G for G = F(a, t) / ⟨⟨w⟩⟩_F |
| `LNB2501C273.Freiheitssatz.magnus_freiheitssatz` | Magnus's Freiheitssatz (1930), proved via HnnEmbed.exists_hnn_embedding |
| `LNB2501C273.normalClosure_r_eq_N_and_conj` | Any witness r has ⟨⟨r⟩⟩_F = ⟨⟨a^2⟩⟩_F and r = g a^(±2) g^-1 (Lemma 4) |
| `LNB2501C273.phiTilde` | Homomorphism F(a, t) → ℤ^3 ⋊ S_3 killing [N, N] and separating w from conjugates of a^(±2) |
| `LNB2501C273.not_derivedSeriesConjecture` | Theorem 1(i): Conjecture 2.7.3 is false |
| `LNB2501C273.main_target` | Specification target theorem (answer = false, ¬ DerivedSeriesConjecture) |

**Scope:** Verifies the full disproof of Conjecture 2.7.3 (LNB2501C273.answer = false, ¬ LNB2501C273.DerivedSeriesConjecture over arbitrary generating types α : Type) using the length-14 bicyclic-unit counterexample w = a t a^4 t^-1 a t a^-4 t^-1 in F(a, t), including G^(ω) = ⟨⟨q(a^2)⟩⟩_G and a self-contained proof of Magnus's Freiheitssatz using only standard axioms. Does not formalize torsion-freeness of G, non-triviality G^(ω) ≠ 1 via S_8, or the independent second counterexample BG(1,3) (Theorem 2).

**Mechanization boundary:** Formally verified in Lean (standard axioms only): the specification (Defs.lean), the HNN embedding theorem via van der Waerden's trick (HnnEmbed.lean), Magnus's Freiheitssatz (Freiheitssatz.lean), residual solvability of C_2 * ℤ (SanovResidual.lean), G^(ω) = ⟨⟨q(a^2)⟩⟩_G, and ¬ DerivedSeriesConjecture via w = a t a^4 t^-1 a t a^-4 t^-1 (Solution.lean). Prose-only (also checked in exact-arithmetic Python scripts): torsion-freeness of G via Karrass-Magnus-Solitar, non-triviality G^(ω) ≠ 1 via G ↠ S_8, and the independent counterexample BG(1,3) (Theorem 2).

See [`REVIEW_GUIDE.md`](REVIEW_GUIDE.md) for the verbatim specification, module map, and full trust-base audit.

## Verification status

| check | result |
|---|---|
| Palomar Registry | VERIFIED — independently re-checked and registered as [`PALOMAR-2026-12-18-000081`](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000081&version=1). |
| Lean kernel & Comparator | PASS — verified with `lake build`, `leanchecker`, and `lake comparator --paranoid` (`0` `sorry` in proof modules; axioms: `propext`, `Quot.sound`, `Classical.choice`). |
| Static anti-cheating scan | PASS (`files=6 violations=0`) — comment-stripped scan for `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque`, `partial def`, and metaprogramming (`Challenge.lean` target stubs exempt from `sorry` only). |
| Frozen specification digests | `Challenge.lean` `696cf397a1ba0a4c…`, `Defs.lean` `78822fba1ba02226…` (full SHA-256 in [`REVIEW_GUIDE.md`](REVIEW_GUIDE.md)). |
| GitHub Actions preflight | [`.github/workflows/palomar-preflight.yml`](.github/workflows/palomar-preflight.yml) runs Palomar Mechanical Preflight on `main`. |
| Companion computational sanity check | PASS — [`scripts/verify_alt.py`](scripts/verify_alt.py) (finite/numerical checks accompanying the paper proof, not a formal proof; Python 3 standard library only). |

## How to verify

**Prerequisites:**
- **Lean / elan:** Install [elan](https://github.com/leanprover/elan) (automatically selects `leanprover/lean4:v4.35.0` from `lean-toolchain`). Allow ~7 GB of disk space for the prebuilt Mathlib `.olean` cache.
- **Comparator (optional full replay):** On Linux, `lake comparator --paranoid` uses `bubblewrap` (`bwrap`, e.g. `sudo apt install bubblewrap`).
- **Python 3.10+:** Standard library only (no third-party packages required).

```bash
git clone https://github.com/linh-math-proofs/linton-nybergbrodda-2501-18306-c273
cd linton-nybergbrodda-2501-18306-c273
lake exe cache get   # fetch prebuilt Mathlib .olean files
lake build
lake env lean --stdin <<< $'import Solution\n#print axioms LNB2501C273.main_target'
lake comparator --paranoid   # independent kernel & spec-equivalence check (Linux + bwrap)
python3 scripts/verify_alt.py
```

## Repository layout

| path | what |
|---|---|
| [`OVERVIEW.pdf`](OVERVIEW.pdf) / [`OVERVIEW.tex`](OVERVIEW.tex) | Short standalone Overview of the result, obstruction, and proof mechanism |
| [`RESEARCH_NOTE.pdf`](RESEARCH_NOTE.pdf) / [`RESEARCH_NOTE.tex`](RESEARCH_NOTE.tex) | Complete self-contained Research Note (PDF and LaTeX source) |
| [`Challenge.lean`](Challenge.lean) | **Trusted specification** (standalone problem definitions, sanity anchors, and target theorem) |
| [`Defs.lean`](Defs.lean) | Shared definitions imported by proof modules (matching the definitions in `Challenge.lean`) |
| [`Solution.lean`](Solution.lean) | Top-level Lean 4 proof assembly |
| [`Freiheitssatz.lean`](Freiheitssatz.lean), [`HnnEmbed.lean`](HnnEmbed.lean), [`SanovResidual.lean`](SanovResidual.lean) | Supporting Lean 4 proof modules |
| [`comparator.json`](comparator.json) | Comparator target declarations and permitted axiom list |
| [`formalization.yaml`](formalization.yaml) | Machine-readable formalization metadata (Palomar / Mathlib initiative schema v0.4) |
| `lean-toolchain`, `lakefile.toml`, `lake-manifest.json` | Pinned Lean toolchain and Mathlib dependency versions |
| [`REVIEW_GUIDE.md`](REVIEW_GUIDE.md) | Human review guide: verbatim specification, module map, anti-cheating scan, and trust base |
| [`scripts/verify_alt.py`](scripts/verify_alt.py) | Independent standalone verification script(s) |
| [`CITATION.cff`](CITATION.cff), [`LICENSE`](LICENSE) | Citation metadata and Apache-2.0 license |

## Trust base

You trust:
- the Lean `v4.35.0` kernel;
- Mathlib (`56a005855ea1`) and its pinned dependencies in `lake-manifest.json`;
- [`Challenge.lean`](Challenge.lean) (or the top-level theorem statements) and the Mathlib definitions it uses.

All proof modules are compiled from source and checked by Lean's kernel.

## Notes

- **AI assistance.** The proof search, computational verification, Lean formalization, and exposition were developed with extensive assistance from AI language models. AI systems are not authors; the author takes full responsibility for the released work.

## License

This repository is licensed under the Apache License, Version 2.0 (SPDX: `Apache-2.0`); see [`LICENSE`](LICENSE).

## Citation

Citation metadata is also provided in [`CITATION.cff`](CITATION.cff):

```bibtex
@misc{le_2026_linton_nybergbrodda_2501_18306_c273,
  author       = {Linh V. H. Le},
  title        = {Counterexamples to a Conjecture on the Derived Series of One-Relator Groups},
  year         = {2026},
  doi          = {10.5281/zenodo.24968895},
  url          = {https://doi.org/10.5281/zenodo.24968895}
}
```
