+++
title = "DMFT"
url = "/notes/dmft/"
categories = ["Science Topics"]
date = 2026-12-26
lastmod = 2026-12-26
download = "240604_Bremer_Zwischenvortrag.pdf"
+++

**Status legend:** `stub` (links only) → `collecting` (papers gathered) → `learning` (summary exists, gaps known) → `solid` (could teach it)

**In one sentence:**

### Self-test and recall questions
*Try to answer before reading further; the answer location is in parentheses.*
- [ ]

### Remaining to do / to understand
- Where is SparseIR used in practice? Relationship to TRIQS? (Niklas talk, see References)

---

## Summary and intuition
*Plain language first, formulas only where they carry the idea.*

There are cases where the approximations might not be valid:
- [Adequacy of the dynamical mean field theory for low density and Dirac materials](../muadequacydynamicalmean2024/)

Computational implementation:
[sparse-ir: Optimal compression and sparse sampling of many-body propagators](../wallerbergersparseiroptimalcompression2023/)

---

## Definitions and notation
| Symbol | Meaning | Formula |
| ------ | ------- | ------- |
|  |  |  |

---

## Derivations
###

---

## Connections
*Related topics in the vault: what this note explains, and what it needs.*

- [Greens Functions](../greens-functions/): the impurity Green's function is the central object, and the self-consistency condition $G_{\text{imp}} = G_{\text{local}}$ is a Dyson-type relation
- [Superfluid stiffness, superfluid weight](../superfluid-stiffness-superfluid-weight/): Niklas gets the stiffness from DMFT via a finite-momentum pairing constraint

---

## Flashcards
*Spaced repetition: add `flashcards` to the note's tags in frontmatter to activate the plugin, then write cards as `Question::Answer` (or multi-line with `?` on its own line).*

---

## References
- Comprehensive review by Georges et. al. [Dynamical mean-field theory of strongly correlated fermion systems and the limit of infinite dimensions](../georgesdynamicalmeanfieldtheory1996/)
- Lara had a nice representation in her M.Sc. half time talk: [240604_Bremer_Zwischenvortrag](<240604_Bremer_Zwischenvortrag.pdf#page=6>)
- Jülich autumn schools 2018 and 2022 had DMFT as big topics, see:
  - [Why Calculate in Infinite Dimensions?](../vollhardtwhycalculateinfinite/)
  - [LDA+DMFT for Strongly Correlated Materials](../lichtensteinldadmftstrongly2022/)
  - [Cluster Extensions of Dynamical Mean-Field Theory](../potthoffclusterextensionsdynamical2018/)
  - [Quantum Monte Carlo Impurity Solvers](../wernerquantummontecarlo/)
  - [The Foundations of Dynamical Mean-Field Theory](../kollarfoundationsdynamicalmeanfield2018/)
  - [Dynamical Mean-Field and Dynamical Cluster Approximation Based Theory of Superconductivity](../maierdynamicalmeanfielddynamical2018/)
  - [The Physics of Quantum Impurity Models](../vondelftphysicsquantumimpurity2022/)
  - [From Materials to Models: Deriving Insight from Bands](../andersenmaterialsmodelsderiving2018/)
- Niklas code is based on: [Efficient DMFT-simulation of the Holstein-Hubbard Model](../wernerefficientdmftsimulationholsteinhubbard2007/) and [Ordered phases in the Holstein-Hubbard model: Interplay of strong Coulomb interaction and electron-phonon coupling](../murakamiorderedphasesholsteinhubbard2013/) ()
- Niklas' talk on low-rank Green's functions: [240618_Witt_Low-rank_GF](<240618_Witt_Low-rank_GF.pdf>)
