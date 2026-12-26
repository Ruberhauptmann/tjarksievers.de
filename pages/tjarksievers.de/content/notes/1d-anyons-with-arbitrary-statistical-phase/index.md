+++
title = "1D Anyons with Arbitrary Statistical Phase"
url = "/notes/1d-anyons-with-arbitrary-statistical-phase/"
categories = ["Science Topics"]
date = 2026-12-26
lastmod = 2026-12-26
download = "Presentation 1D Anyons with Arbitrary Statistical Phase.pdf"
+++

**Status legend:** `stub` (links only) → `collecting` (papers gathered) → `learning` (summary exists, gaps known) → `solid` (could teach it)

**In one sentence:**

### Self-test and recall questions
*Try to answer before reading further; the answer location is in parentheses.*
- [ ]

### Remaining to do / to understand
- (draw into phase diagram: parameters proposed by the paper and how tuning the statistical angle gives a phase transition)

---

## Summary and intuition
*Plain language first, formulas only where they carry the idea.*

### Definition of anyons in 1D
$$a_j a_k^{\dagger} - e^{-i \theta sgn(j-k)} a_k^{\dagger} a_j = \delta_{jk},\; a_j a_k = e^{i \theta sgn(j-k)} a_k a_j$$
With sign function $sgn(j-k)=0$ for $j=k$, so particles on the same site behave as bosons. For $\theta = \pi$, the anyons behave as pseudofermions: bosons on-site and fermions off-site.

1D anyons can acquire phase by exchange in Fock space

Anyon-Hubbard model is not inversion symmetric -> associated with fractional statistics

### Proposed experimental realisation
Assisted Raman tunneling scheme (proposed by Jaksch and Zoller): have an excited state (easiest picture: in a second lattice that vibrates), couple the occupational states via 4 independent external driving fields, this results in an effective coupling between lattice sites

### Phase diagram & statistically induced phase transition
Phase diagrams for Bosons and anyons similar to Bose-Hubbard model: insulating phase (Mott) and superfluid phase. Characterised by seeing what energy is required to add/remove a particle. If there is a gap between those energies -> insulating phase, no gap -> superfluid phase.

This gap expands wider into the parameter regime with increasing statistical angle. This gives a possibility to induce a phase transition by changing the particle statistics.
Proposed: N/L = 1, J/U = 1, mu=0.

### Kwan et. al. - Realization of 1D Anyons with Arbitrary Statistical Phase
Floquet engineering: periodic modulation of a quantum system (e.g. bosons in an optical lattice). Very fast oscillations cancel out (Random Wave Approximation?), leaves an effective time-independent Hamiltonian

3 Color modulation: lattice is vibrated with three different frequencies, that are the frequencies correspond to the energies of the different hoppings in the lattice

Experimental results are quantum walks of two particles.
Due to the Hanbury Brown-Twiss effect, the particle statistics have an influence on the correlations after the quantum walk: all two-particle processes add coherently to produce correlations.
For fermions: anti-diagonal
For bosons: diagonal
For anyons: between that

Start from (optical) lattice, apply magnetic field (skew the lattice), then periodically shake the lattice (oscillating laser) to enable tunneling again
-> results in effective lattice with the desired hopping terms and statistical phase
(see Keilman 2011, Cardirell 2016)

---

## Definitions and notation
| Symbol | Meaning | Formula |
| ------ | ------- | ------- |
| $a_j$ | anyonic operator | obeys the anyonic commutation relations above |
| $b_j$ | bosonic operator | related via the fractional Jordan-Wigner mapping |
| $n_i$ | number operator | $n_i = a_i^{\dagger} a_i = b_i^{\dagger} b_i$ |

---

## Derivations
*The working math. Each subsection should end with the result boxed and a one-line takeaway.*

### Mapping between anyons and bosons
Introduce a fractional version of a Jordan-Wigner transformation:
$$a_j = b_j exp^{i \theta \sum_{i=1}^{j-1} n_i}$$
with anyonic operators $a_j$, bosonic operators $b_j$ and the number operator $n_i = a_i^{\dagger} a_i = b_i^{\dagger} b_i$. Given bosonic commutation relations, the $a_j$ obey the anyonic commutation relations defined earlier.

Jordan-Wigner transformation (originally): mapping between spin-1/2 system and fermion system

Introduce Anyon-Hubbard model:
$$H^a = -J \sum_j^L (a_j^{\dagger} a_{j+1} + h.c.) + \frac{U}{2} \sum_j^L n_j (n_j - 1)$$

By inserting the Anyon-Boson mapping, we can rewrite the Anyon-Hubbard model in terms of Bosons:
$$H^b = -J \sum_j^L (b_j^{\dagger} b_{j+1} e^{i \theta n_j} + h.c.) + \frac{U}{2} \sum_j^L n_j (n_j - 1)$$
This describes a bosons with an occupation dependent hopping for hopping from right to left ($j+1 \to j$).

---

## Connections
*Related topics in the vault: what this note explains, and what it needs.*

- Did a presentation about this topic in Prof. Thorwarts group seminar: [Presentation 1D Anyons with Arbitrary Statistical Phase](<Presentation%201D%20Anyons%20with%20Arbitrary%20Statistical%20Phase.pdf>)

---

## Flashcards
*Spaced repetition: add `flashcards` to the note's tags in frontmatter to activate the plugin, then write cards as `Question::Answer` (or multi-line with `?` on its own line).*

---

## References
- [Statistically induced phase transitions and anyons in 1D optical lattices](../keilmannstatisticallyinducedphase2011/)
- [Realization of 1D Anyons with Arbitrary Statistical Phase](../kwanrealization1danyons2023/)
