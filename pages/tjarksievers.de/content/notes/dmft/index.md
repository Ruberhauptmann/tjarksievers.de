+++
title = "DMFT"
url = "/notes/dmft/"
categories = ["Computing"]
date = 2026-09-06
lastmod = 2026-09-06
download = "240604_Bremer_Zwischenvortrag.pdf"
+++
Comprehensive review by Georges et. al. [Dynamical mean-field theory of strongly correlated fermion systems and the limit of infinite dimensions](<https://doi.org/10.1103/RevModPhys.68.13>)

Lara had a nice representation in her M.Sc. half time talk:
[240604_Bremer_Zwischenvortrag](<240604_Bremer_Zwischenvortrag.pdf#page=6>)

Jülich autumn schools 2018 and 2022 had DMFT as big topics, see:
- Why Calculate in Infinite Dimensions?
- LDA+DMFT for Strongly Correlated Materials
- Cluster Extensions of Dynamical Mean-Field Theory
- Quantum Monte Carlo Impurity Solvers
- The Foundations of Dynamical Mean-Field Theory
- Dynamical Mean-Field and Dynamical Cluster Approximation Based Theory of Superconductivity
- The Physics of Quantum Impurity Models
- From Materials to Models: Deriving Insight from Bands

There are cases where the approximations might not be valid:
- [Adequacy of the dynamical mean field theory for low density and Dirac materials](<https://doi.org/10.1103/PhysRevB.109.115154>)

Niklas code is based on:
[Efficient DMFT-simulation of the Holstein-Hubbard Model](<https://arxiv.org/abs/cond-mat/0701730>) and [Ordered phases in the Holstein-Hubbard model: Interplay of strong Coulomb interaction and electron-phonon coupling](<https://arxiv.org/abs/1305.5771>) ()

Computational implementation:
[sparse-ir: Optimal compression and sparse sampling of many-body propagators](<https://doi.org/10.1016/j.softx.2022.101266>)
Question: where is that used? Relationship to TRIQS? -> Niklas had a talk about that, link that here!
[240618_Witt_Low-rank_GF](<240618_Witt_Low-rank_GF.pdf>)