+++
title = "Statistically induced phase transitions and anyons in 1D optical lattices"
url = "/notes/keilmannstatisticallyinducedphase2011/"
categories = ["References"]
_build = {list = "never", render = "always"}
link = "https://doi.org/10.1038/ncomms1353"
tags = ["anyons"]
date = 2026-12-20
lastmod = 2026-12-20
+++

URL: https://www.nature.com/articles/ncomms1353
Zotero Link: [Keilmann et al_2011_Statistically induced phase transitions and anyons in 1D optical lattices.pdf](zotero://select/library/items/A5H8WMF8)
## Summary and high-level thoughts

Proposal of an experimental setup to create anyons in one-dimensional lattices with fully tuneable exchange statistics.

Ingredient that create anyons: bosons with occupation-dependent hopping amplitudes.
Statistical angle can thus be controlled in situ by modifying the relative phase of external driving fields: able to smoothly transmute bosons via anyons into fermions

Striking: can induce a phase transition by the mere control of the particle statistics as a free parameter

Experimental realisation in 2023 (not quite in the way proposed here): [Realization of 1D Anyons with Arbitrary Statistical Phase](../kwanrealization1danyons2023/)

See more notes and presentation [1D Anyons with Arbitrary Statistical Phase](../1d-anyons-with-arbitrary-statistical-phase/)

## Highlights

- Remarkable simple connection between Hubbard model for bosons and Hubbard model for anyons
$$H^a = -J \sum_j^L (a_j^{\dagger} a_{j+1} + h.c.) + \frac{U}{2} \sum_j^L n_j (n_j - 1)$$
$$H^b = -J \sum_j^L (b_j^{\dagger} b_{j+1} e^{i \theta n_j} + h.c.) + \frac{U}{2} \sum_j^L n_j (n_j - 1)$$
	(This describes a bosons with an occupation dependent hopping for hopping from right to left, $j+1 \to j$)
- Phase transition by the mere control of the particle statistics as a free parameter

## Details

Definition of anyons in 1D: $$a_j a_k^{\dagger} - e^{-i \theta sgn(j-k)} a_k^{\dagger} a_j = \delta_{jk},\; a_j a_k = e^{i \theta sgn(j-k)} a_k a_j$$ With sign function $sgn(j-k)=0$ for $j=k$, so particles on the same site behave as bosons. For $\theta = \pi$, the anyons behave as pseudofermions: bosons on-site and fermions off-site.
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


### Proposed experimental realisation

Assisted Raman tunneling scheme (proposed by Jaksch and Zoller): have an excited state (easiest picture: in a second lattice that vibrates), couple the occupational states via 4 independent external driving fields, this results in an effective coupling between lattice sites

### Phase diagram & statistically induced phase transition

Phase diagrams for Bosons and anyons similar to Bose-Hubbard model: insulating phase (Mott) and superfluid phase. Characterised by seeing what energy is required to add/remove a particle. If there is a gap between those energies -> insulating phase, no gap -> superfluid phase.

This gap expands wider into the parameter regime with increasing statistical angle. This gives a possibility to induce a phase transition by changing the particle statistics.
Proposed: N/L = 1, J/U = 1, mu=0.

(draw into phase diagram: parameters proposed by the paper and how tuning the statistical angle gives a phase transition)


## Why I read this

- 2024/05/14: Write down my detailed notes and link other relevant papers
- 2024/05/13: Did a talk about the paper last winter term in Prof. Thorwarts group