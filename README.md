# Counterexamples to a Conjecture on the Derived Series of One-Relator Groups

**Author:** Linh V. H. Le (ORCID: [0009-0009-4743-5806](https://orcid.org/0009-0009-4743-5806))  
**Zenodo Archive (Concept DOI):** [https://doi.org/10.5281/zenodo.24968896](https://doi.org/10.5281/zenodo.24968896)  
**Source Problem:** [arXiv:2501.18306](https://arxiv.org/abs/2501.18306)  
**Read:** [Overview](proof-overview.pdf) · [Research Note](NOTE.pdf) · [Review Guide](REVIEW_GUIDE.md)

Two torsion-free two-generator one-relator counterexamples disprove Conjecture 2.7.3 of Linton and Nyberg-Brodda. The primary example is a length-14 bicyclic-unit relator; the independent second example is BG(1,3). Exact-arithmetic checks cover both examples, while Lean verifies only the primary length-14 disproof.

- **Axioms.** Every verified theorem depends only on Lean's three standard axioms (`propext`, `Classical.choice`, `Quot.sound`). There is no `sorry`, no `native_decide`, and no custom axiom.
- **Versions.** Lean `v4.35.0` (`leanprover/lean4:v4.35.0`) and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- **Size.** 6 Lean modules (3,843 lines total), including the 96-line standalone specification [`Challenge.lean`](Challenge.lean).

## What is proved

The formal statement is fixed in [`Challenge.lean`](Challenge.lean) (96 lines, SHA-256 `696cf397a1ba0a4c…`), which imports only Mathlib and contains the definitions, sanity anchors, and target theorem statement(s). What a human reviewer must check is only `Challenge.lean` and the Mathlib definitions it uses; Lean's kernel checks everything else.

| declaration | role | module |
|---|---|---|
| `LNB2501C273.answer` | exported answer / definition | [`Challenge.lean`](Challenge.lean) / [`Solution.lean`](Solution.lean) |
| `LNB2501C273.main_target` | main verified theorem | [`Challenge.lean`](Challenge.lean) / [`Solution.lean`](Solution.lean) |

**Scope:** Lean verifies the disproof of Conjecture 2.7.3 using the primary length-14 bicyclic-unit counterexample. It does not formalize the separate BG(1,3) counterexample.

See [`REVIEW_GUIDE.md`](REVIEW_GUIDE.md) for the verbatim specification, module map, and full trust-base audit.

## Verification status

| check | result |
|---|---|
| Lean kernel & Comparator | Verified with `lake build`, `leanchecker`, and `lake comparator --paranoid` (`0` `sorry`, axioms: `propext`, `Classical.choice`, `Quot.sound`). |
| Static anti-cheating scan | `files=6 violations=0` (comment-stripped scan for `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque`, `partial def`, metaprogramming). |
| Frozen specification digests | `Challenge.lean` `696cf397a1ba0a4c…`, `Defs.lean` `78822fba1ba02226…` (full SHA-256 in [`REVIEW_GUIDE.md`](REVIEW_GUIDE.md)). |
| GitHub Actions preflight | [`.github/workflows/palomar-preflight.yml`](.github/workflows/palomar-preflight.yml) runs Palomar Mechanical Preflight on `main`. |
| Independent computational cross-check | [`scripts/verify_alt.py`](scripts/verify_alt.py) |

## How to verify

```bash
git clone https://github.com/linh-math-proofs/linton-nybergbrodda-2501-18306-c273
cd linton-nybergbrodda-2501-18306-c273
lake exe cache get   # fetch prebuilt Mathlib .olean files
lake build
python3 scripts/verify_alt.py
```

## Repository layout

| path | what |
|---|---|
| [`proof-overview.pdf`](proof-overview.pdf) | Short standalone Overview of the result, obstruction, and proof mechanism |
| [`NOTE.pdf`](NOTE.pdf) / [`NOTE.tex`](NOTE.tex) | Complete self-contained Research Note (PDF and LaTeX source) |
| [`Challenge.lean`](Challenge.lean) | **Trusted specification** (standalone problem definitions, sanity anchors, and target theorem) |
| [`Defs.lean`](Defs.lean) | Shared definitions imported by proof modules (AST-identical to `Challenge.lean`) |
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
  doi          = {10.5281/zenodo.24968896},
  url          = {https://doi.org/10.5281/zenodo.24968896}
}
```
