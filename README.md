# Counterexamples to a Conjecture on the Derived Series of One-Relator Groups

**Author:** Linh V. H. Le · [1-Page Proof Overview](proof-overview.pdf) · [Full Note](NOTE.pdf)  
**Zenodo Archive:** [10.5281/zenodo.24968896](https://doi.org/10.5281/zenodo.24968896)

We disprove Conjecture 2.7.3 of Linton and Nyberg-Brodda (`arXiv:2501.18306`, originally Conjecture 4.8 of Linton, *Bull. Lond. Math. Soc.* 2025) by exhibiting two torsion-free two-generator one-relator counterexamples: a length-14 relator arising from a bicyclic unit in $\mathbb{Z}[C_2 * \mathbb{Z}]^\times$ and the Baumslag–Gersten group $\mathrm{BG}(1,3)$ (which we also prove is not residually solvable). The disproof via the length-14 counterexample is machine-checked in Lean 4 using only standard axioms.

Verify locally (`leanprover/lean4:v4.35.0`): `lake exe cache get && lake build`
