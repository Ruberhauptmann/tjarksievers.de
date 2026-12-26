+++
title = "Greens Functions"
url = "/notes/greens-functions/"
categories = ["Science Topics"]
tags = ["flashcards"]
date = 2026-12-26
lastmod = 2026-12-26
+++

**Status legend:** `stub` (links only) → `collecting` (papers gathered) → `learning` (summary exists, gaps known) → `solid` (could teach it)

**In one sentence:** A Green's function is the probability amplitude for a particle added to the system at time $t'$ to still be there at time $t$ (or, in frequency space, how the system responds at one energy to a perturbation at another), and it is the central object of many-body theory because expectation values of one-body observables follow from it directly.

I always follow Many-Body Quantum Theory in Condensed Matter Physics: An Introduction (Ch. 8–12, 15).

### Self-test and recall questions
*Try to answer before reading further; the answer location is in parentheses.*
- [ ] Write down the definition of the retarded Green's function. Why the $\theta(t-t')$? (→ )
- [ ] What is the spectral function $A(\omega)$, and what is its sum rule? (→ )
- [ ] How do you get the density of states from $G^R(\omega)$? (→ )
- [ ] What does the self-energy $\Sigma$ encode, and how does it enter through the Dyson equation? (→ )
- [ ] What is the point of imaginary-time (Matsubara) Green's functions? Why is imaginary time natural at finite temperature? (→ )
- [ ] What are the pros and cons of the equation-of-motion method vs. Feynman diagrams? (→ )
- [ ] Where does the superfluid weight / stiffness come from as a Green's function object? (→ )

### Remaining to do / to understand
- Work through Bruus Ch. 8 problems (8.3, 8.4) to make the definitions stick.
- Where does SparseIR fit in? Relationship to TRIQS, see Niklas' talk `240618_Witt_Low-rank_GF.pdf` and [sparse-ir: Optimal compression and sparse sampling of many-body propagators](<https://doi.org/10.1016/j.softx.2022.101266>) (also in DMFT).
- Nambu / Gor'kov formalism: needed for superconductivity, is in Bruus Ch. 15 but I have not worked through it (connects to Superfluid stiffness, superfluid weight).
- Anomalous Green's functions: the $F$ and $F^\dagger$ functions that appear once there is an anomalous expectation value $\langle c c \rangle$.

---

## Summary and intuition

### The core idea
If you know the single-particle Green's function, you know essentially everything measurable about the single-particle world: the energy spectrum, the density of states, the occupation, the lifetime of excitations, and linear-response transport. The trick is that $G$ is a *two-time* object for a *one-particle* operator, so it survives interactions: instead of solving the full many-body problem, we track amplitude propagation and hide the rest in a self-energy.

### Why several Green's functions exist
- **Retarded / advanced** $G^R, G^A$: the physically measurable ones, tied to causal linear response (Kubo). Zero for $t < t'$ resp. $t > t'$.
- **Greater / lesser** $G^>, G^<$: carry the occupation information ($G^<$ is basically the occupied part of the spectrum, $i G^<(k,\omega) = A(k,\omega) f(\omega)$; $G^>$ the empty part).
- **Matsubara** $\mathcal{G}(i\omega_n)$: the same spectral information but sampled at discrete imaginary frequencies $i\omega_n$, where perturbation theory and numerics are well-behaved (no oscillating phases, no analytic continuation issues *until the end*).

All of them contain the same spectral function $A(k,\omega)$; they differ in how it is weighted. That is why in DMFT (see DMFT) one computes the Matsubara function and only analytically continues to get $A(\omega)$.

### The strategy of many-body theory in one line
Interactions enter through the **self-energy** $\Sigma$; $G$ and $G_0$ are related by the **Dyson equation**; every approximation scheme (mean field, FLEX, DMFT, GW) is a choice for $\Sigma$.

---

## Definitions and notation
*The formulas you keep looking up, in one place (Bruus conventions: $\hbar = 1$).*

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
*The working math. Each subsection should end with the result boxed and a one-line takeaway.*

### Real-time Green's functions
From the definition, show for a free fermion:
$$G_0^R(\mathbf{k}, t) = -i\theta(t) \left[ (1 - n_{\mathbf{k}}) e^{-i\epsilon_{\mathbf{k}} t} - n_{\mathbf{k}} e^{+i\epsilon_{\mathbf{k}} t} \right]$$
*ToDo: actually do this, including the anticommutator bookkeeping (Bruus 8.2).* The two terms are the two time orderings of the $\theta$-function: amplitude to add a particle into an empty state and to remove one from an occupied state. Fourier transform gives the pole form of $G_0^R$ in the table above. **Takeaway:** a free particle is a single pole; interactions smear and move poles via $\Sigma$.

### Spectral function
*ToDo: derive $i(G^R - G^A) = A$ from the definitions and show the sum rule from the anticommutator.* Then derive the fluctuation-dissipation connection:
$$G^<(\mathbf{k},\omega) = i A(\mathbf{k},\omega) f(\omega), \qquad G^>(\mathbf{k},\omega) = -i A(\mathbf{k},\omega) [1 - f(\omega)]$$
**Takeaway:** $A$ is the whole physical content; all four real-time GFs are just $A$ with different weight functions, and Matsubara functions sample $A$ at $i\omega_n$.

### Self-energy and Dyson equation
*ToDo: from the equation of motion of the interacting $G$, collect everything beyond $G_0$ into $\Sigma$ (Bruus Ch. 9).* Quasiparticle picture: if $\Sigma^R$ is smooth, the pole condition $\omega - \epsilon_{\mathbf{k}} + \mu - \mathrm{Re}\,\Sigma^R(\omega) = 0$ defines quasiparticle energies, and $-2\,\mathrm{Im}\,\Sigma^R$ is their inverse lifetime. **Takeaway:** "approximation scheme" always means "choice of $\Sigma$": mean field $\Sigma = $ Hartree constant, FLEX $\Sigma = $ RPA-style bubble/ladder series, DMFT $\Sigma = $ local impurity self-energy (→ DMFT).

### Imaginary-time Green's functions
*ToDo: work through why $e^{-\tau H}$ for $\tau \in [0,\beta]$ is the natural finite-temperature propagator (density operator as evolution operator) and why anti-periodicity quantizes $\omega_n$ (Bruus Ch. 11).* **Takeaway:** imaginary time trades oscillations for exponential decay, so $\mathcal{G}(i\omega_n)$ is what numerics (QMC, DMFT) produce; the price is the ill-posed analytic continuation $\mathcal{G}(i\omega_n) \to G^R(\omega + i0^+)$. This is exactly the problem SparseIR compresses (→ [sparse-ir: Optimal compression and sparse sampling of many-body propagators](<https://doi.org/10.1016/j.softx.2022.101266>)).

### Equation of motion vs. diagrammatics
*ToDo: derive first-order self-energy via EOM by hand (Bruus Ch. 9), then check against the diagrammatic result (Bruus Ch. 12).* EOM is systematic but the bookkeeping explodes combinatorially; diagrams make the combinatorics visual and resummable (Dyson, GW, FLEX). **Takeaway:** same physics, two accounting systems; diagrams win once you resum infinite series.

---

## Connections
*Related topics in the vault: what this note explains, and what it needs.*

- DMFT: the impurity Green's function is the central object; the self-consistency condition is $G_{\text{imp}} = G_{\text{local}}$, a Dyson-type relation. Cannot go deeper there without this note.
- Superfluid stiffness, superfluid weight: the superfluid weight is a current-current response function, i.e. a two-particle Green's function / Kubo object; my open question there needs the Kubo machinery that sits one level above this note (Bruus Ch. 6 linear response, then Ch. 15 for superconductivity).
- Mott Metal-Insulator Transition: a Mott transition is visible in $A(\omega)$, the gap opening mid-band while the LDA band is wide. Spectral function language is the right language for this.
- d-wave superconductivity and Cuprates: NMR relaxation (Hebel) and the pseudogap are statements about $A(\mathbf{k},\omega)$; anomalous ($F$) Green's functions carry the order parameter.
- 1D Anyons with Arbitrary Statistical Phase: the phase diagram characterization via adding/removing particles is single-particle Green's function reasoning (gap in the excitation spectrum).

---

## Flashcards
*Picked up by the Spaced Repetition plugin: this note is tagged `flashcards`, cards are `Question::Answer`. Review with the command "Review flashcards in this note".*

Define the retarded Green's function for fermions.::$G^R(\mathbf{k},t) = -i\theta(t)\langle \{ c_{\mathbf{k}}(t), c_{\mathbf{k}}^\dagger \} \rangle$. The $\theta(t)$ enforces causality: response only after the perturbation.

Define the advanced Green's function in terms of the retarded one.::$G^A = (G^R)^\dagger$, zero for $t > t'$.

Define the greater and lesser Green's functions.::$G^>(t) = -i\langle c(t) c^\dagger \rangle$ and $G^<(t) = +i\langle c^\dagger c(t) \rangle$: the empty and the occupied part of the spectrum.

What is the spectral function and what is its sum rule?::$A(\mathbf{k},\omega) = i [G^R - G^A] = -2\,\mathrm{Im}\,G^R(\mathbf{k},\omega)$, and $\int \frac{d\omega}{2\pi} A(\mathbf{k},\omega) = 1$.

How do you get the density of states from the retarded Green's function?::$\rho(\omega) = -\frac{1}{\pi} \sum_{\mathbf{k}} \mathrm{Im}\, G^R(\mathbf{k},\omega)$.

State the Dyson equation and say in words what the self-energy encodes.::$G^R(\mathbf{k},\omega) = [\omega - \epsilon_{\mathbf{k}} + \mu - \Sigma^R(\mathbf{k},\omega)]^{-1}$: $\Sigma$ collects all interaction corrections to the free propagator, and every approximation scheme is a choice for $\Sigma$.

How do $G^<$ and $G^>$ weight the spectral function?::$i G^<(\mathbf{k},\omega) = A(\mathbf{k},\omega) f(\omega)$ (occupied part), $-i G^>(\mathbf{k},\omega) = A(\mathbf{k},\omega)[1 - f(\omega)]$ (empty part).

In the quasiparticle picture, what sets the energy and what sets the lifetime?::Energy from the pole condition $\omega - \epsilon_{\mathbf{k}} + \mu - \mathrm{Re}\,\Sigma^R(\omega) = 0$, lifetime (inverse) from $-2\,\mathrm{Im}\,\Sigma^R$.

Why is imaginary time natural at finite temperature?::The density operator $e^{-\beta H}$ is evolution in imaginary time; anti-periodicity of the fermionic $\mathcal{G}(\tau)$ quantizes the Matsubara frequencies $\omega_n = (2n+1)\pi/\beta$.

How do you read off the particle number from a Matsubara Green's function?::$n = \langle c^\dagger c \rangle = \mathcal{G}(\tau = 0^-)$.

Why does DMFT compute Matsubara functions instead of $G^R$ directly?::Imaginary-time numerics (QMC) are stable: exponential damping instead of oscillations, discrete $i\omega_n$ instead of a continuum. Getting $G^R$ requires the ill-posed analytic continuation, which SparseIR makes cheap.

Equation of motion vs. Feynman diagrams: what does each buy you?::Same physics, two accounting systems: EOM is systematic but the bookkeeping explodes combinatorially; diagrams make the combinatorics visual and allow resumming infinite series (Dyson, GW, FLEX).

---

## References
- Many-Body Quantum Theory in Condensed Matter Physics: An Introduction: Ch. 8 (real-time GFs), Ch. 9 (EOM), Ch. 11 (Matsubara), Ch. 12 (Feynman diagrams), Ch. 15 (superconductivity, Nambu)
- Introduction to Many-Body Physics: gentler complementary exposition of the same material
- [Dynamical mean-field theory of strongly correlated fermion systems and the limit of infinite dimensions](<https://doi.org/10.1103/RevModPhys.68.13>): the reference where all of this becomes a method
- [sparse-ir: Optimal compression and sparse sampling of many-body propagators](<https://doi.org/10.1016/j.softx.2022.101266>): how the Matsubara GF is represented efficiently in modern codes
