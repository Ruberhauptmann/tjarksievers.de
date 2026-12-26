+++
title = "Greens Functions"
url = "/notes/greens-functions/"
categories = ["Science"]
tags = ["flashcards"]
summary = "A Green's function is the probability amplitude for a particle added to the system at time $t'$ to still be there at time $t$ (or, in frequency space, how the system responds at one energy to a perturbation at another), and it is the central object of many-body theory because expectation values of one-body observables follow from it directly."
date = 2026-12-26
lastmod = 2026-12-26
+++


A Green's function is the probability amplitude for a particle added to the system at time $t'$ to still be there at time $t$ (or, in frequency space, how the system responds at one energy to a perturbation at another), and it is the central object of many-body theory because expectation values of one-body observables follow from it directly.

I follow [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/) (Ch. 8–12, 14–16).

### Self-test and recall questions
- [ ] Write down the definition of the retarded Green's function. Why the $\theta(t-t')$? (→ [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/))
- [ ] What is the spectral function $A(\omega)$, and what is its sum rule? (→ [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/))
- [ ] How do you get the density of states from $G^R(\omega)$? (→ )
- [ ] What does the self-energy $\Sigma$ encode, and how does it enter through the Dyson equation? (→ [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/))
- [ ] What is the point of imaginary-time (Matsubara) Green's functions? Why is imaginary time natural at finite temperature? (→ [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/))
- [ ] What are the pros and cons of the equation-of-motion method vs. Feynman diagrams? (→ [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/))
- [ ] Where does the superfluid weight / stiffness come from as a Green's function object? (→ )

### Open questions
- Anomalous Green's functions ($F$, $F^\dagger$ from the expectation value $\langle c c \rangle$) and Nambu / Gor'kov formalism: to understand, working notes in [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/).

---

## Summary and intuition

### The core idea
If you know the single-particle Green's function, you know essentially everything measurable about the single-particle world: the energy spectrum, the density of states, the occupation, the lifetime of excitations, and linear-response transport. The trick is that $G$ is a *two-time* object for a *one-particle* operator, so it survives interactions: instead of solving the full many-body problem, we track amplitude propagation and hide the rest in a self-energy.

### Why several Green's functions exist
- **Retarded / advanced** $G^R, G^A$: the physically measurable ones, tied to causal linear response (Kubo). Zero for $t < t'$ resp. $t > t'$.
- **Greater / lesser** $G^>, G^<$: carry the occupation information ($G^<$ is basically the occupied part of the spectrum, $i G^<(k,\omega) = A(k,\omega) f(\omega)$; $G^>$ the empty part).
- **Matsubara** $\mathcal{G}(i\omega_n)$: the same spectral information but sampled at discrete imaginary frequencies $i\omega_n$, where perturbation theory and numerics are well-behaved (no oscillating phases, no analytic continuation issues *until the end*).

All of them contain the same spectral function $A(k,\omega)$; they differ in how it is weighted. That is why in DMFT one computes the Matsubara function and only analytically continues to get $A(\omega)$.

### The strategy of many-body theory in one line
Interactions enter through the **self-energy** $\Sigma$; $G$ and $G_0$ are related by the **Dyson equation**; every approximation scheme (mean field, FLEX, DMFT, GW) is a choice for $\Sigma$.

---

## Definitions and notation

| Symbol | Meaning | Formula |
| ------ | ------- | ------- |
| $G^R$ | retarded GF | $G^R(\mathbf{k},t) = -i \theta(t) \langle \{ c_{\mathbf{k}}(t), c_{\mathbf{k}}^\dagger \} \rangle$ |
| $G^A$ | advanced GF | $G^A = (G^R)^\dagger$ |
| $G^>$ | greater | $G^>(t) = -i \langle c(t) c^\dagger \rangle$ |
| $G^<$ | lesser | $G^<(t) = +i \langle c^\dagger c(t) \rangle$ |
| $A$ | spectral function | $A(\mathbf{k},\omega) = i [G^R - G^A] = -2\,\mathrm{Im}\, G^R(\mathbf{k},\omega)$ |
| Sum rule | particle number conservation | $\int \frac{d\omega}{2\pi} A(\mathbf{k},\omega) = 1$ |
| $\rho(\omega)$ | density of states | $\rho(\omega) = -\frac{1}{\pi} \sum_{\mathbf{k}} \mathrm{Im}\, G^R(\mathbf{k},\omega)$ |
| Dyson | dressed propagator | $G^R(\mathbf{k},\omega) = \left[ \omega - \epsilon_{\mathbf{k}} + \mu - \Sigma^R(\mathbf{k},\omega) \right]^{-1}$ |
| $G_0^R$ | non-interacting | $G_0^R(\mathbf{k},\omega) = \left[ \omega - \epsilon_{\mathbf{k}} + \mu + i\eta \right]^{-1}$ |
| $\mathcal{G}$ | Matsubara GF | $\mathcal{G}(\tau) = -\langle T_\tau c(\tau) c^\dagger(0) \rangle$, fermionic frequencies $\omega_n = (2n+1)\pi/\beta$ |
| Matsubara sum | occupation from GF | $n = \langle c^\dagger c \rangle = \mathcal{G}(\tau = 0^-)$ |

---
## Derivations

- [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/): non-interacting propagator, spectral function (plus problems 8.3, 8.4)
- [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/): self-energy via the equation of motion, quasiparticle picture
- [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/): Matsubara formalism, analytic continuation
- [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/): diagrammatics vs. equation of motion
- [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/): Nambu / Gor'kov formalism, anomalous Green's functions

When other sources join (Coleman, papers), their working notes live in their own notes; the distilled result always lands here.

---
## Connections

## References
- [Many-Body Quantum Theory in Condensed Matter Physics: An Introduction](../bruusmanybodyquantumtheory2004/): Ch. 8 (real-time GFs), Ch. 9 (EOM), Ch. 11 (Matsubara), Ch. 12 (Feynman diagrams), Ch. 14-15 (electron-phonon), Ch. 16 (superconductivity, Nambu)
- [Introduction to Many-Body Physics](../colemanintroductionmanybodyphysics2015/): gentler complementary exposition of the same material
