+++
title = "The Mott Metal-Insulator Transition: Models and Methods"
url = "/notes/gebhardmottmetalinsulatortransition1997/"
categories = ["Textbooks"]
date = 2026-12-26
lastmod = 2026-12-26
+++

URL: http://link.springer.com/10.1007/3-540-14858-2
Zotero Link: [Submitted Version](zotero://select/library/items/4J5WZU23)

# F. Gebhard - The Mott Metal-Insulator Transition

## Ch. 1: Discussion of Metal-Insulator Transition with different underlying mechanisms
### 1.1 Classification of Metals and Insulators
#### 1.1.1 Definition of Metals and Insulators

Insulator: static electrical conductivity vanishes at $T=0$ (s.e.c. is a tensor that gets summed up in an Ohm-like fashion with the applied electric field to get the current density. It needs to be $0$ for every index and for every $\vec{q}$ and frequency $\omega$.)

==Question: Is this a macroscopic quantity? How calculated from microscopic quantities?==

Restrictions:
1) Small external fields (large fields can always produce transport of electrons)
2) Distinction is only strictly meaningful at $T=0$ (later: quantum phase transition between metal and insulator)

Metal: finite conductivity, typically Drude behaviour at small frequencies, can get an ideal metal (which can not be distuingished from a superconductor by conductivity alone)

#### 1.1.2 Classes of Insulators

$T=0$, so no interactions with phonons are relevant in the discussion

Classify insulators into two categories:
1) Insulators due to electron-ion interaction
2) Insulators due to electron-electron interaction

Category 1) can be understood in a single-electron theory, category 2) is a many-electron problem

Representatives of class 1):
- band insulators, due to interaction of the electrons with the periodic potential of the ions
- Peierls insulators, due to interactions of the electrons with static lattice deformations
- Andersons insulators, due to the presence of disorder, e.g. impurities

Representative of class 2):
- Mott insulators, due to electron-electron interaction (further distinction later, depending on long-range order of charge and/or spin density of electrons)

In real materials, all these interactions are present simultaneously. A single interaction might drive the transition, the nature of the transition may be strongly affected by the others.

#### 1.1.3 Gap criterion for the insulator

Drude approach can be derived from a Kubo formula for the current-current correlation function. This correlation function probes the collective propagation of an electron-hole excitation of the system at a fixed electron number. This gives two fundamental requirements for electron transport in Fermi systems:
1) qm-states for electron-hole excitations must be available immediately above the energy of the ground state (external field in Kubo formula has vanishingly small energy)
2) these excitations must describe delocalized charges that can contribute to transport over the mascroscopical sample size
If both conditions are met: metallic ground state

This is still a requirement for a two-particle property, the excitations of particles and holes. But if there is no correlated motion between the electron and the hole, the collective electron-hole excitation can be disentangled into a superposition two individual single-particle excitations -> for an insulator there exists a gap for charge-carrying single electron-excitations
Picture here: single-particle excitations are like putting an electron in or removing it -> if there is energy needed for both these processes, it cant happen in the Kubo picture.

Can be used to undertand Bloch-Wilson (band) insulators and Peierls insulators

Some caveats:
- Criterion fails if there is pairing between electron pairs (like in superconductors)
- for Anderson insulators there is no gap between highest occupied/lowest unoccupied states, but the states above the Fermi energy are localised, so they carry no mascroscopic charge -> define mobility edge
### 1.2 Types of Metal-Insulator Transition

Two types of transitions into the gapped phase
1) quantum phase transition: strictly defined at zero temperature, result of varying interaction strength
2) thermodynamical phase transition: result of competition between internal energy and entropy, low entropy states can form at low temperatures (breaks a continuous symmetry of Hamiltonian)
### 1.3 Band, Peierls, Anderson Insulators

Three kinds of insulators that can be described in a single-electron picture:
- Band and Anderson insulators: robust gap, metal-to-insulator transition are quantum phase transitions.
- Peierls insulators: lattice distortion along with gap (-> insulating property) vanishes at higher temperatures -> thermodynamic phase transition
#### 1.3.1 Bloch-Wilson/Band Insulators

Assume ideal lattice, neglect electron-electron interactions. Electrons motion is then dominated by their interaction with the ions.
Bloch's theorem allows to classify one-electron states according to their crystal momentum. The one-electron dispersion relation determines the transport properties.
Bands can be separated from each other due to the influence of the periodic potential.
Full bands do not contribute to conductivity.
Several situations: gap between filled and unfilled band (insulators), band is not fully filled (metal)
#### 1.3.2 Peierls Insulators

The interaction between the electrons and the ions can lead to a periodic lattice distortion, which in turns can open a gap at the Fermi level.
This gap leads to the electrons directly below the Fermi level having a bit less energy, this is the reason the transition is temperature dependent: for higher temperatures there are less electrons in the band directly below the Fermi energy, so the energy savings are less than in the ground state and the energy price for the lattice deformation cannot be paid.
The transition is thus a thermodynamic transition which breaks the symmetry of the original system.
#### 1.3.3 Anderson Insulators

The single-electron band picture does not capture whether the states are localised or delocalised (this is a property of the two-electron correlation function).
Due to disorder, electron states can scatter repeatedly at these impurity sites and interfere in ways that cannot be described in a single-electron picture.
We can still describe Anderson insulators in a single-electron picture by assigning a mobility edge onto the bands at the energy where the states are delocalised (and carry charge).
This means we can have materials that dont have a gap in a band picture, but are still insulators due to having a gap between filled states and unfilled, delocalised states.

### 1.4 Mott Insulators: Basic Theoretical Concepts

#### 1.4.3 Magnetic Moments

Pre-work (in 1.4.2): define electron-electron pair correlation function, which can be used to calculate the average potential energy of the Coulomb interaction and thus the relative strength of the Coulomb interaction and the kinetic energy.

Define instantaneous local magnetic moment, split that up into contributions from the Fermi gas, long range order and correlations. Relative magnetic moments are exclusively due to interactions (==in descriptions like Slater they are not present?==).
#### 1.4.4 Slater Insulator

Formally derived in a Hartree-Fock picture,
#### 1.4.5 Mott Insulator

Basic definition of Mott insulator:
> For a Mott insulator the electron-electron interaction leads to the occurence of (relative) local moments. The gap in the excitation spectrum for charge excitations may arise either from the long-range order of the pre-formed magnetic moments (Mott-Heisenberg insulators) or by a quantum phase transition induced by charge and/or spin correlations (Mott-Hubbard insulator).

This means there is no need for the local moments to be ordered, also the moments are present above the ordering termperature (Neel temperature).
#### 1.4.6 Mott-Hubbard Insulator

Gedankenexperiment: Hydrogen atoms on a lattice with local interaction and next-neighbour hopping.
At half-filling, every lattice site is occupied.
Charge excitations (extra electrons/holes traveling through the material) form bands (upper/lower Hubbard band), but these are not single-electron bands!
For small interaction strengths: band theory applies, system is metallic
For large interaction strengths: gap between lower and upper Hubbard band (-> charge excitations), this means the system is insulating

Basic definition:
> For a Mott-Hubbard insulator the electron-electron interaction leads to the formation of a gap in the spectrum for single charge excitations. The correlations force a quantum phase transition from a correlated metal to a paramagnetic Mott-Hubbard insulator, in which the local magnetic moments do not display long-range order.

Quantum phase transition (strictly defined only at $T=0$, but effect will also be visible at temperatures low in comparison to the single-electron gap

#### 1.4.7 Mott-Heisenberg Insulator

In Mott-Hubbard insulator: potential long-range order of magnetic moments completely dismissed.
Even for large interaction strengths, virtual hopping processes between lattice sites are allowed.
Formal treatment in second-order perturbation theory gives an antiferromagnetic coupling between lattice sites.
For temperatures below the exchange interaction, the local moments long-range order and form an antiferromagnetic Mott-Heisenberg insulator.
This is true for both large and small interaction strengths.

Basic definition:
> The Mott-Heisenberg insulating state is the result of a thermodynamic phase transition in which the pre-formed local (magnetic) moments (antiferromagnetically) order below the critical (Neel) temperature.

From 1.4.6 and 1.4.7 there is a canonical phase diagram describing the Mott transition, with a quantum phase transition between a paramagnetic insulator and a metallic phase at some interaction strength, as well as a thermodynamic phase transition between an antiferromagnetic insulator and a metallic phase. For small interactions the Mott-Hubbard gap closes and there is a quantum phase transition between a correlated metallic state and an insulating state.

### 1.5 Mott Insulators: Some Experimental Observations

V_2O_3 phase diagram.png

Phase diagram of $V_2 O_3$ is what is to be expected from a Mott insulator:
- (hidden) quantum phase transition between metal and Mott-Hubbard insulator, because ordered Mott-Heisenberg phase dominates below Neel temperature
- For temperatures over $T > 380 K$: continuuous crossover between Mott-Hubbard insulator and metal (as expected from quantum phase transition)
- Themodynamic phase transition between Mott-Heisenberg insulator to metal
- Line of first-order phase transition above Neel temperature and belowe $T = 380 K$ is not expected, this is an effect of lattice degrees of freedoms transmuting the quantum phase transition into a thermodynamic phase transition

## Ch. 2: Hubbard Model

Can be derived from solid state Hamiltonian with two assumptions:
- there is only one band at $E_F$
- only the maximal term in the Coulomb interaction

Physical picture: have highly localised electrons, so atomic orbitals as basis. Can hop between neighbouring sites, but exponentially suppressed to next-nearest neighbours. Interaction between electrons only happens when two electrons are in the same orbital (so opposite spins).

Seem to be drastic approximations, but many real materials can be described with only minimal extensions. Furthermore it is the conceptually simplest model for correlated electron physics.

Model parameters:
- interaction strength $U$ (explicit)
- dimension and lattice structure (explicit)
- hopping matrix elements (and corresponding one-electron dispersion relation) (explicit)
- density of spin-up/spin-down electrons (implicit)
- temperature

Edge cases:
- $U=0$: vanishing interaction, Fermi gas -> ideal metal
- $U \gg W$, half filling: equivalent to the antiferromagnetic Heisenberg model -> describes an antiferromagnetic insulator

Can see from this, that the Hubbard describes a Mott transition for some critical interaction strength $U_C$.

Ch. 3: Approximate solutions

Ch. 4: One dimension

Ch. 5: Infinite Dimension

Ch. 6: Further models with Hubbard interaction
## Ch. 7 Conclusion

1) The canonical phase diagram: for undoped models there is a phase diagram with three distinct areas. Vanadium sesquioxide displays this phase diagram. But: other effects break up this picture for a lot of materials, so we study model Hamiltonians to focus on Mott transition in particular
2) Results for the Hubbard model: Different techniques approximate different areas of the phase diagram well, but a full description needs all three. This is done for 1D and in infinite dimension in the book, shows the important properties.
## Chapters and notes
*Per-chapter notes, worked sections, highlights.*

### Chapter

## Why I use this book
*Which topic notes build on it, which chapters matter for them.*

-
