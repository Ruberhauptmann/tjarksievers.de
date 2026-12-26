+++
title = "Many-Body Quantum Theory in Condensed Matter Physics: An Introduction"
url = "/notes/bruusmanybodyquantumtheory2004/"
categories = ["Textbooks"]
date = 2026-12-26
lastmod = 2026-12-26
+++

**Status legend for textbooks:** `unread` → `reading` → `reference`

URL:
Zotero Link: [Many-body quantum theory in condensed matt - Henrik Bruus.pdf](zotero://select/library/items/3ZW9UAGA)

## Summary and high-level thoughts
*What kind of book is this, and what is it good for?*

My go-to many-body theory book: the working record for the Green's functions chapters lives here; [Greens Functions](../greens-functions/) is the synthesized topic note drawing on this book (and later others).

## Highlights

## Chapters and notes
*Per-chapter notes, worked sections, and highlights; the distilled versions live in [Greens Functions](../greens-functions/).*

### Chapter 6: Linear response theory
Kubo formalism, one level above the single-particle Green's functions. Needed for [Superfluid stiffness, superfluid weight](../superfluid-stiffness-superfluid-weight/) (current-current response). Not yet worked.

### Chapter 8: Green's functions

#### Non-interacting Green's function (Bruus 8.2)
From the definition, show for a free fermion:
$$G_0^R(\mathbf{k}, t) = -i\theta(t) \left[ (1 - n_{\mathbf{k}}) e^{-i\epsilon_{\mathbf{k}} t} - n_{\mathbf{k}} e^{+i\epsilon_{\mathbf{k}} t} \right]$$
*ToDo: actually do this, including the anticommutator bookkeeping (Bruus 8.2).* The two terms are the two time orderings of the $\theta$-function: amplitude to add a particle into an empty state and to remove one from an occupied state. Fourier transform gives the pole form $G_0^R(\mathbf{k},\omega) = [\omega - \epsilon_{\mathbf{k}} + \mu + i\eta]^{-1}$. **Takeaway:** a free particle is a single pole; interactions smear and move poles via $\Sigma$.

#### Spectral function
*ToDo: derive $i(G^R - G^A) = A$ from the definitions and show the sum rule from the anticommutator.* Then derive the fluctuation-dissipation connection:
$$G^<(\mathbf{k},\omega) = i A(\mathbf{k},\omega) f(\omega), \qquad G^>(\mathbf{k},\omega) = -i A(\mathbf{k},\omega) [1 - f(\omega)]$$
**Takeaway:** $A$ is the whole physical content; all four real-time GFs are just $A$ with different weight functions, and Matsubara functions sample $A$ at $i\omega_n$.

#### Problems
- [ ] Problem 8.3
- [ ] Problem 8.4

### Chapter 9: Equation of motion theory
*ToDo: from the equation of motion of the interacting $G$, collect everything beyond $G_0$ into $\Sigma$.* Quasiparticle picture: if $\Sigma^R$ is smooth, the pole condition $\omega - \epsilon_{\mathbf{k}} + \mu - \mathrm{Re}\,\Sigma^R(\omega) = 0$ defines quasiparticle energies, and $-2\,\mathrm{Im}\,\Sigma^R$ is their inverse lifetime. **Takeaway:** "approximation scheme" always means "choice of $\Sigma$": mean field $\Sigma = $ Hartree constant, FLEX $\Sigma = $ RPA-style bubble/ladder series, DMFT $\Sigma = $ local impurity self-energy (→ [DMFT](../dmft/)).

### Chapter 11: Imaginary-time Green's functions
*ToDo: work through why $e^{-\tau H}$ for $\tau \in [0,\beta]$ is the natural finite-temperature propagator (density operator as evolution operator) and why anti-periodicity quantizes $\omega_n$.* **Takeaway:** imaginary time trades oscillations for exponential decay, so $\mathcal{G}(i\omega_n)$ is what numerics (QMC, DMFT) produce; the price is the ill-posed analytic continuation $\mathcal{G}(i\omega_n) \to G^R(\omega + i0^+)$. This is exactly the problem SparseIR compresses (→ [sparse-ir: Optimal compression and sparse sampling of many-body propagators](../wallerbergersparseiroptimalcompression2023/)).

### Chapter 12: Feynman diagrams
*ToDo: derive first-order self-energy via EOM by hand (Ch. 9), then check against the diagrammatic result (Ch. 12).* EOM is systematic but the bookkeeping explodes combinatorially; diagrams make the combinatorics visual and resummable (Dyson, GW, FLEX). **Takeaway:** same physics, two accounting systems; diagrams win once you resum infinite series.

### Chapter 15: Superconductivity
Matsubara treatment of BCS, Nambu / Gor'kov formalism, anomalous Green's functions: the $F$ and $F^\dagger$ functions that appear once there is an anomalous expectation value $\langle c c \rangle$. Needed for [d-wave superconductivity](../d-wave-superconductivity/) and [Superfluid stiffness, superfluid weight](../superfluid-stiffness-superfluid-weight/).
- [ ] Nambu / Gor'kov formalism, not yet worked through

## Chapters still to read
*What is missing: chapters not started, sections left as stubs, TODOs.*

- [ ] Chapter 8: derivation ToDos above, and problems 8.3, 8.4
- [ ] Chapter 9: self-energy via EOM (ToDo above)
- [ ] Chapter 11: why imaginary time, anti-periodicity (ToDo above)
- [ ] Chapter 12: EOM vs. diagrammatic first-order self-energy (ToDo above)
- [ ] Chapter 15: Nambu / Gor'kov formalism
- [ ] Chapter 6: linear response / Kubo formalism, needed for [Superfluid stiffness, superfluid weight](../superfluid-stiffness-superfluid-weight/)

## Questions

## Why I use this book
*Which topic notes build on it, which chapters matter for them.*

- [Greens Functions](../greens-functions/): the topic synthesis note; the working record for Ch. 8, 9, 11, 12, 15 lives here in the chapter sections
- [DMFT](../dmft/): impurity Green's functions, Matsubara functions, self-consistency
- [d-wave superconductivity](../d-wave-superconductivity/): complementary treatment to the Coleman chapter

## Related topics
- [Greens Functions](../greens-functions/)
- [DMFT](../dmft/)
- [Superfluid stiffness, superfluid weight](../superfluid-stiffness-superfluid-weight/)
- [d-wave superconductivity](../d-wave-superconductivity/)

## Flashcards
*Spaced repetition: add `flashcards` to the note's tags in frontmatter to activate the plugin, then write cards as `Question::Answer` (or multi-line with `?` on its own line).*

## References
-
