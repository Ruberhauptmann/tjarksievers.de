+++
title = "Electron-Phonon Interaction"
url = "/notes/electron-phonon-interaction/"
categories = ["Science"]
date = 2026-12-26
lastmod = 2026-12-26
+++

**In one sentence:** The electron-phonon interaction is the coupling of electrons to lattice vibrations, and in conventional superconductors it provides the retarded, effectively attractive interaction that binds Cooper pairs, treated with Green's functions via the phonon propagator and the Eliashberg framework.

<!--more-->

### Self-test and recall questions
*Try to answer before reading further; the working notes behind each answer live in the Bruus chapter sections and paper notes.*
- [ ] Why can phonons mediate an *attractive* electron-electron interaction when the bare Coulomb interaction is repulsive? (→ )
- [ ] What is the isotope effect, and why was it the historical smoking gun for BCS? (→ )
- [ ] Write down the Fröhlich Hamiltonian. What are the three terms? (→ )
- [ ] What does Migdal's theorem justify, and why does it work? (→ )
- [ ] What do the real and imaginary parts of the electron-phonon self-energy do to the electrons? (→ )
- [ ] Peierls vs. BCS: what competes with what, and what decides? (→ )
- [ ] Why is d-wave superconductivity incompatible with a purely phonon-mediated mechanism? (→ )

### Open questions
*What to understand, sources to import, experiments to run, recipes to add.*

- Work the coupling forms (deformation potential, Fröhlich, Holstein, SSH) and when each applies
- Eliashberg equations: work through at least the structure (why they go beyond BCS)
- How does screening modify the coupling $g$? (connects to [Coloumb engineering](../coloumb-engineering/) and RPA screening)

---

## Summary and intuition

### The physical picture: slow ions, fast electrons
The mass ratio $m/M \sim 10^{-3}$ splits the problem: electrons adapt instantaneously to ion positions, ions respond sluggishly to electrons. An electron passing through polarizes the lattice and leaves a positive wake that a second electron can feel: a *retarded* attraction. The retardation is the loophole around Coulomb repulsion: the two electrons never need to be at the same place at the same time, and momenta up to the phonon frequency $\omega_D$ (Debye) participate.

### The historical role: BCS and the isotope effect
The isotope effect ($T_c \propto M^{-\alpha}$, $\alpha \approx 0.5$ in BCS theory) showed that the *lattice* is involved in superconductivity, which was the key hint that led to BCS (see [History of Superconductivity Research](../history-of-superconductivity-research/)). In BCS the e-ph interaction is integrated out into an effective attraction $-|g|^2/(\omega - \omega_q)$; Cooper pairs form below the Debye scale.

### The Green's function treatment
- **Phonon propagator** $D(\mathbf{q},\omega)$: the vibrational analog of the electron Green's function.
- **Electron self-energy** from e-ph coupling: real part renormalizes the electron mass ($m^* = m(1+\lambda)$), imaginary part gives the scattering rate (resistivity, lifetime).
- **Migdal's theorem:** vertex corrections are suppressed by $\sqrt{m/M} \sim 0.01$, so the self-energy can be computed without renormalizing the coupling vertex. This is why the **Eliashberg** framework (self-consistent, frequency-dependent interaction) is controlled while its electron-electron analogue (screening) is not.

### Model zoo
| Model | Coupling | Where it shows up in my notes |
| Fröhlich | long-range, to longitudinal phonons | the textbook minimal model |
| Deformation potential | $g \propto q \sqrt{\hbar/2M\omega_q}$, acoustic phonons | semiconductors |
| Holstein | local, $g\, c^\dagger_i c_i (b_i + b^\dagger_i)$ | Holstein-Hubbard: Niklas' code basis ([Efficient DMFT-simulation of the Holstein-Hubbard Model](../wernerefficientdmftsimulationholsteinhubbard2007/), [Ordered phases in the Holstein-Hubbard model: Interplay of strong Coulomb interaction and electron-phonon coupling](../murakamiorderedphasesholsteinhubbard2013/)) |
| SSH (Su-Schrieffer-Heeger) | bond coupling, $t$ modulated by lattice | [Downfolding the Su-Schrieffer-Heeger model](../schobertdownfoldingsuschriefferheegermodel2021/) in [Downfolding](../downfolding/) |

### Instabilities: Peierls vs. BCS
The same interaction causes both: at $2k_F$ nesting it drives a charge density wave (Peierls), elsewhere it pairs. Which one wins is a competition of susceptibilities (see [Charge Density Waves](../charge-density-waves/)). In 1D the CDW always wins in the weak-coupling limit.

### The counter-example that defines the field
The cuprates (see [Cuprates](../cuprates/), [d-wave superconductivity](../d-wave-superconductivity/)) have $d$-wave order parameter symmetry and a *repulsive* effective interaction: phonon-mediated attraction gives $s$-wave, so unconventional superconductivity needs a different glue (spin fluctuations, see [Doping fingerprints of spin and lattice fluctuations in moir'e superlattice systems](../wittdopingfingerprintsspin2022/)). The e-ph note is the reference point that makes "unconventional" meaningful.

### Modern ab initio and flat bands
DFPT computes phonon self-energies in real materials ([Ab initio phonon self-energies and fluctuation diagnostics of phonon anomalies: Lattice instabilities from Dirac pseudospin physics in transition metal dichalcogenides](../bergesinitiophononselfenergies2020/)), downfolding maps DFT to e-ph tight-binding models ([Downfolding approaches to electron-ion coupling: Constrained density-functional perturbation theory for molecules](../vanloondownfoldingapproacheselectronion2021/)), and in flat bands the e-ph pairing competes with the geometric pairing ([Flat-band ratio and quantum metric in the superconductivity of modified Lieb lattices](../penttilaflatbandratioquantum2024/), [Quantum Metric](../quantum-metric/)).

---

## Definitions and notation

| Symbol | Meaning | Formula |
| ------ | ------- | ------- |
| Fröhlich Hamiltonian | minimal e-ph model | $H = \sum_{\mathbf{k}} \epsilon_{\mathbf{k}} a^\dagger_{\mathbf{k}} a_{\mathbf{k}} + \sum_{\mathbf{q}} \omega_{\mathbf{q}} b^\dagger_{\mathbf{q}} b_{\mathbf{q}} + \sum_{\mathbf{k},\mathbf{q}} g_{\mathbf{q}}\, a^\dagger_{\mathbf{k}+\mathbf{q}} a_{\mathbf{k}} (b_{\mathbf{q}} + b^\dagger_{-\mathbf{q}})$ |
| $D(\mathbf{q},\omega)$ | phonon propagator | $D_0(\mathbf{q},\omega) = 2\omega_{\mathbf{q}}/(\omega^2 - \omega_{\mathbf{q}}^2)$ |
| $\lambda$ | e-ph coupling constant | $\lambda = 2 \int d\omega\, \alpha^2 F(\omega)/\omega$; mass enhancement $m^* = m(1+\lambda)$ |
| $\alpha^2 F(\omega)$ | Eliashberg spectral function | coupling-weighted phonon DOS |
| Isotope effect | $T_c$ vs. ion mass $M$ | $T_c \propto M^{-\alpha}$, $\alpha \approx 0.5$ (BCS) |
| Migdal parameter | small expansion parameter | $\sqrt{m/M} \sim 10^{-2}$: vertex corrections suppressed |
| Peierls instability | CDW at $2k_F$ | susceptibility $\chi(2k_F)$ diverges |
| Holstein coupling | local e-ph | $g\, c^\dagger_i c_i (b^\dagger_i + b_i)$ |

---

## Derivations
*The working math lives in the chapter sections of [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/) and the paper notes; this note keeps the synthesis. Distill each result here once it is worked out there.*

- [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/): coupling forms, retarded effective interaction
- [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/): phonon propagator, e-ph self-energy, Migdal's theorem
- [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/): the intro-level treatment (jellium, Debye model)
- [Ab initio phonon self-energies and fluctuation diagnostics of phonon anomalies: Lattice instabilities from Dirac pseudospin physics in transition metal dichalcogenides](../bergesinitiophononselfenergies2020/): ab initio phonon self-energies (DFPT)
- [Downfolding approaches to electron-ion coupling: Constrained density-functional perturbation theory for molecules](../vanloondownfoldingapproacheselectronion2021/) and [Downfolding the Su-Schrieffer-Heeger model](../schobertdownfoldingsuschriefferheegermodel2021/): downfolded e-ph models
- [Efficient DMFT-simulation of the Holstein-Hubbard Model](../wernerefficientdmftsimulationholsteinhubbard2007/) / [Ordered phases in the Holstein-Hubbard model: Interplay of strong Coulomb interaction and electron-phonon coupling](../murakamiorderedphasesholsteinhubbard2013/): Holstein-Hubbard in DMFT (Niklas' code basis)

---

## Connections
*Related topics in the vault: what this note explains, and what it needs.*

- [Greens Functions](../greens-functions/): the self-energy machinery this note is built on (Bruus Ch. 14-15 sit directly on top of Ch. 8-12)
- [Charge Density Waves](../charge-density-waves/): the Peierls instability is the e-ph order competing with SC; often phonon-mediated
- [History of Superconductivity Research](../history-of-superconductivity-research/): the isotope effect as the empirical road to BCS
- [Downfolding](../downfolding/): how e-ph models are derived from first principles (SSH, electron-ion)
- [DMFT](../dmft/): Holstein-Hubbard code basis (Niklas)
- [Cuprates](../cuprates/) / [d-wave superconductivity](../d-wave-superconductivity/): the counter-example; unconventional pairing needs a non-phonon glue
- [Quantum Metric](../quantum-metric/): flat-band e-ph pairing vs. geometric pairing ([Flat-band ratio and quantum metric in the superconductivity of modified Lieb lattices](../penttilaflatbandratioquantum2024/))
- [Coloumb engineering](../coloumb-engineering/): screening changes $g$; the same RPA machinery on the interaction side

---

## Flashcards
*Spaced repetition: add `flashcards` to the note's tags in frontmatter to activate the plugin, then write cards as `Question::Answer` (or multi-line with `?` on its own line).*

---

## References
- [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/): Ch. 3 (intro), Ch. 14 (electron-phonon), Ch. 15 (GFs and phonons), Ch. 16 (superconductivity)
- [Theory of Superconductivity](../bardeentheorysuperconductivity1957/) and [Bound Electron Pairs in a Degenerate Fermi Gas](../cooperboundelectronpairs1956/): the phonon-mediated pairing theory itself
- [Ab initio phonon self-energies and fluctuation diagnostics of phonon anomalies: Lattice instabilities from Dirac pseudospin physics in transition metal dichalcogenides](../bergesinitiophononselfenergies2020/), [Downfolding approaches to electron-ion coupling: Constrained density-functional perturbation theory for molecules](../vanloondownfoldingapproacheselectronion2021/), [Downfolding the Su-Schrieffer-Heeger model](../schobertdownfoldingsuschriefferheegermodel2021/): ab initio and downfolding
- [Efficient DMFT-simulation of the Holstein-Hubbard Model](../wernerefficientdmftsimulationholsteinhubbard2007/), [Ordered phases in the Holstein-Hubbard model: Interplay of strong Coulomb interaction and electron-phonon coupling](../murakamiorderedphasesholsteinhubbard2013/): Holstein-Hubbard DMFT
