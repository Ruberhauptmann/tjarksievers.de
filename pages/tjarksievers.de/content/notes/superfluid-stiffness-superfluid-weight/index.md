+++
title = "Superfluid stiffness, superfluid weight"
url = "/notes/superfluid-stiffness-superfluid-weight/"
categories = ["Textbooks"]
tags = ["flashcards"]
date = 2026-12-26
lastmod = 2026-12-26
+++

**Status legend:** `stub` (links only) → `collecting` (papers gathered) → `learning` (summary exists, gaps known) → `solid` (could teach it)

**In one sentence:** The superfluid weight (a.k.a. superfluid stiffness or phase stiffness) is the energy cost of twisting the phase of the superconducting order parameter, microscopically the zero-momentum transverse current-current response function, and it is the quantity that actually decides the transition temperature (via BKT in 2D) and the London penetration depth, which is why flat-band superconductivity hinges on its geometric, quantum-metric contribution.

### Self-test and recall questions
*Try to answer before reading further; the working notes behind each answer live in the paper notes and Bruus chapters.*
- [ ] What exactly does $D_s$ measure, and why is it called weight, stiffness and density? (→ )
- [ ] Write down the microscopic definition via the current-current response. What enters through the Peierls substitution? (→ )
- [ ] How do $\lambda_L$ and $D_s$ connect, and what role does the Anderson-Higgs mechanism play? (→ )
- [ ] Why does $D_s$, not the gap $\Delta$, decide $T_c$ in 2D? State the BKT universal jump. (→ )
- [ ] What are the conventional and geometric contributions, and which current-operator matrix elements do they come from? (→ [Band geometry, Berry curvature, and superfluid weight](<https://doi.org/10.1103/PhysRevB.95.024515>))
- [ ] What carries $D_s$ in a perfectly flat band, and what is the Chern-number bound? (→ [Superfluidity in topologically nontrivial flat bands](<https://doi.org/10.1038/ncomms9944>))
- [ ] How does the DMFT route compute $D_s$ beyond mean field? (→ [Bypassing the lattice BCS-BEC crossover in strongly correlated superconductors: resilient coherence from multiorbital physics](<https://arxiv.org/abs/2310.09063>))

### Remaining to do / to understand
- What exactly is superfluid weight/stiffness/phase stiffness? *(umbrella question; the summary below is the first pass, the delimitation of conventions across the wu/iskin/liang papers is still open)*
- Work the Kubo current-current derivation: prerequisite tracked in [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/)
- Paramagnetic vs. diamagnetic terms: in single-band systems the paramagnetic term vanishes at $T=0$, in multiband it remains finite ([Band geometry, Berry curvature, and superfluid weight](<https://doi.org/10.1103/PhysRevB.95.024515>)) — why?
- The Witt framework's details live in the notes for my master thesis manuscript (see [Bypassing the lattice BCS-BEC crossover in strongly correlated superconductors: resilient coherence from multiorbital physics](<https://arxiv.org/abs/2310.09063>))

---

## Summary and intuition
*Plain language first, formulas only where they carry the idea.*

### Phase rigidity is what superconductivity *is*
Pairing alone is not superconductivity: a condensate with a gap but no phase rigidity is a "paired insulator". The superfluid weight $D_s$ is the rigidity itself. It sets two directly measurable things:
- the **London penetration depth** $\lambda_L$: $D_s$ specifies the energy cost of spatial phase variations, which is the mass term the vector potential gains through the Anderson-Higgs mechanism ([Bypassing the lattice BCS-BEC crossover in strongly correlated superconductors: resilient coherence from multiorbital physics](<https://arxiv.org/abs/2310.09063>))
- the **transition temperature in 2D**: $T_c$ comes from the BKT universal jump of $D_s$, not from the mean-field gap

### The two-step structure of the theory (Iskin's framing)
BCS mean-field theory for the stationary Cooper pairs (amplitude), plus the universal Berezinskii-Kosterlitz-Thouless relation for the phase fluctuations. Mean field says $\Delta \neq 0$; BKT says the phase only stiffens below $T_{BKT}$; the observed $T_c$ is the lower of the two.

### Microscopic definition
Linear response (Kubo): introduce a slowly varying vector potential by the Peierls substitution $t_{ij} \to t_{ij} e^{-i\mathbf{A}\cdot(\mathbf{r}_j-\mathbf{r}_i)}$; the superfluid weight is the static Meissner response, the proper zero-momentum, zero-frequency limit of the transverse current-current response function ([Band geometry, Berry curvature, and superfluid weight](<https://doi.org/10.1103/PhysRevB.95.024515>)). This is a two-particle Green's function object, one level above the single-particle GF machinery in [Greens Functions](../greens-functions/).

### Conventional vs. geometric contribution
In multiband systems the current operator has intraband (diagonal) and interband (off-diagonal) matrix elements:
- **Conventional** $D_s^{\text{conv}}$: diagonal elements, directly controlled by the single-particle energy spectrum. Vanishes with the band dispersion, hence zero in a flat band.
- **Geometric** $D_s^{\text{geom}}$: interband elements, expressible through the **quantum metric** of the noninteracting band structure. Survives in flat bands.

Flat-band consequence ([Superfluidity in topologically nontrivial flat bands](<https://doi.org/10.1038/ncomms9944>)): a flat band carries finite superfluid weight proportional to the BZ-integrated quantum metric, with a lower bound $D_s \geq |C|$ from the Chern number; and $D_s$ is *linear in the pairing strength*, unlike in ordinary superconductors. This is why [Quantum Metric](../quantum-metric/) and this note always travel together, and why flat-band systems ([Twisted Bilayer Graphene](../twisted-bilayer-graphene/)) are interesting for $T_c$.

### Beyond mean field (the DMFT route)
[Bypassing the lattice BCS-BEC crossover in strongly correlated superconductors: resilient coherence from multiorbital physics](<https://arxiv.org/abs/2310.09063>): Nambu-Gor'kov Green functions under a finite-momentum pairing constraint; $\lambda_L$ and the coherence length $\xi_0$ extracted from the tolerance of pairing to order-parameter variations. This is also where [Superconductivity with finite-momentum pairing](../superconductivity-with-finite-momentum-pairing/) enters.

---

## Definitions and notation
| Symbol | Meaning | Formula |
| ------ | ------- | ------- |
| $D_s^{\mu\nu}$ | superfluid weight | proper zero-momentum, zero-frequency limit of the transverse current-current response: $D_s^{\mu\nu} = K^{\mu\nu}(\mathbf{q} \to 0, \omega = 0)$ |
| Phase twist | definition via free energy | $F(\mathbf{q}) = F(0) + \frac{1}{2} D_s q^2$ for a uniform phase gradient $\mathbf{q}$ |
| $\lambda_L$ | London penetration depth | mass term of the vector potential (Anderson-Higgs); $\lambda_L^{-2} \propto D_s$ |
| $\xi_0$ | coherence length | intrinsic scale of order-parameter *amplitude* variations (Higgs mode) |
| Continuum link | stiffness vs. density | $D_s = \hbar^2 n_s / m$ |
| Splitting | multiband | $D_s = D_s^{\text{conv}} + D_s^{\text{geom}}$ (diagonal vs. off-diagonal current-operator elements) |
| Flat band | geometric weight | $D_s \propto$ BZ-integrated quantum metric, $D_s \geq |C|$; linear in pairing strength |
| BKT jump | 2D transition | $D_s(T_c) = 2 k_B T_c / \pi$ |
| Peierls substitution | coupling to $\mathbf{A}$ | $t_{ij} \to t_{ij} e^{-i\mathbf{A}\cdot(\mathbf{r}_j-\mathbf{r}_i)}$ |

---

## Derivations
*The working math lives in the source notes; this note keeps the synthesis. Distill each result here once it is worked out there.*

- [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/): Kubo formalism, the response-function machinery underneath (not yet worked)
- [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/): Nambu / Gor'kov Green functions for the superconducting case
- [Band geometry, Berry curvature, and superfluid weight](<https://doi.org/10.1103/PhysRevB.95.024515>): full BCS mean-field derivation (BdG Hamiltonian, current operator, the $D_s^{\text{conv}}/D_s^{\text{geom}}$ separation); worked through for the EG-X model in my master thesis
- [Superfluidity in topologically nontrivial flat bands](<https://doi.org/10.1038/ncomms9944>): the flat-band result and the Chern bound
- [Bypassing the lattice BCS-BEC crossover in strongly correlated superconductors: resilient coherence from multiorbital physics](<https://arxiv.org/abs/2310.09063>): the finite-momentum-pairing framework, $\lambda_L$ and $\xi_0$
- [Superfluid density and collective modes of fermion superfluid in dice lattice](<https://doi.org/10.1038/s41598-021-93007-z>): superfluid density formulas for the dice lattice
- [Superfluid stiffness for the attractive Hubbard model on a honeycomb optical lattice](<https://doi.org/10.1103/PhysRevA.99.023608>): honeycomb with NNN hopping, conventional + geometric phase diagrams

---

## Connections
*Related topics in the vault: what this note explains, and what it needs.*

- [Greens Functions](../greens-functions/): this is the two-particle (Kubo current-current) level above the single-particle GFs; needs Bruus Ch. 6
- [Quantum Metric](../quantum-metric/): the geometric contribution is the quantum metric made measurable
- [Twisted Bilayer Graphene](../twisted-bilayer-graphene/): the flat-band host where $D_s \geq |C|$ matters for $T_c$
- [Attractive Hubbard model on the hexagonal lattice](../attractive-hubbard-model-on-the-hexagonal-lattice/): the model family of liang/iskin/wu
- [DMFT](../dmft/): the beyond-mean-field route
- [Superconductivity with finite-momentum pairing](../superconductivity-with-finite-momentum-pairing/): the pairing constraint used to extract $D_s$ in the Witt framework
- [d-wave superconductivity](../d-wave-superconductivity/) / [Cuprates](../cuprates/): penetration-depth and BKT phenomenology of the cuprates

---

## Flashcards
*Picked up by the Spaced Repetition plugin: this note is tagged `flashcards`, cards are `Question::Answer`. Review with the command "Review flashcards in this note".*

What does the superfluid weight (stiffness) physically measure?::The energy cost of spatially varying the superconducting phase: $F(\mathbf{q}) = F(0) + \frac{1}{2} D_s q^2$ for a phase gradient $\mathbf{q}$. It is the phase rigidity of the condensate.

How are the names superfluid weight, superfluid stiffness, phase stiffness and superfluid density related?::The same object up to conventions; in the continuum $D_s = \hbar^2 n_s / m$, i.e. the stiffness is the superfluid density in units of $\hbar^2/m$.

How is $D_s$ defined microscopically?::As the proper zero-momentum, zero-frequency limit of the transverse current-current response function, $D_s^{\mu\nu} = K^{\mu\nu}(\mathbf{q} \to 0, \omega = 0)$: the static Meissner response.

How does the vector potential enter the lattice Hamiltonian for computing $D_s$?::Through the Peierls substitution, $t_{ij} \to t_{ij} e^{-i\mathbf{A}\cdot(\mathbf{r}_j-\mathbf{r}_i)}$.

What experimentally measured quantity is directly tied to $D_s$?::The London penetration depth $\lambda_L$: $D_s$ is the mass term the vector potential gains through the Anderson-Higgs mechanism, $\lambda_L^{-2} \propto D_s$.

Why does $D_s$, not the gap $\Delta$, set the transition temperature in 2D?::The BKT universal jump $D_s(T_c) = 2 k_B T_c/\pi$: phase fluctuations destroy superconductivity above it even when the mean-field gap is nonzero.

How is the superfluid weight split in multiband systems?::$D_s = D_s^{\text{conv}} + D_s^{\text{geom}}$: the conventional part from diagonal (intraband) current-operator elements, controlled by the single-particle spectrum; the geometric part from off-diagonal (interband) elements, related to the quantum metric.

What carries $D_s$ in a perfectly flat band?::The quantum metric: $D_s$ is proportional to the BZ-integrated quantum metric, with the lower bound $D_s \geq |C|$ from the Chern number. In flat bands $D_s$ is linear in the pairing strength, unlike in ordinary superconductors.

How does the DMFT route compute $D_s$ beyond mean field?::With Nambu-Gor'kov Green functions under a finite-momentum pairing constraint, extracting $\lambda_L$ and $\xi_0$ from the tolerance of the pairing to order-parameter variations (Witt 2024).

What are the two length scales of a superconducting condensate?::The London penetration depth $\lambda_L$ (phase / gauge-field scale) and the coherence length $\xi_0$ (amplitude / Higgs-mode scale).

---

## References
- [Band geometry, Berry curvature, and superfluid weight](<https://doi.org/10.1103/PhysRevB.95.024515>): the full multiband mean-field theory, conv/geom separation
- [Superfluidity in topologically nontrivial flat bands](<https://doi.org/10.1038/ncomms9944>): flat-band $D_s$ and the Chern bound
- [Bypassing the lattice BCS-BEC crossover in strongly correlated superconductors: resilient coherence from multiorbital physics](<https://arxiv.org/abs/2310.09063>): beyond mean field, $\lambda_L$ and $\xi_0$
- [Superfluid density and collective modes of fermion superfluid in dice lattice](<https://doi.org/10.1038/s41598-021-93007-z>): dice lattice, superfluid density formulas
- [Superfluid stiffness for the attractive Hubbard model on a honeycomb optical lattice](<https://doi.org/10.1103/PhysRevA.99.023608>): honeycomb, conventional + geometric phase diagrams
- [Superconductivity, superfluidity and quantum geometry in twisted multilayer systems](<https://doi.org/10.1038/s42254-022-00466-y>): review of superconductivity and superfluidity in flat bands
