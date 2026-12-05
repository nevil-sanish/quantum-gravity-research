# 04 — Approaches to quantum gravity: what has been tried, and where each is stuck

**Nobody has solved this.** There are about ten serious research programmes. Each solves some problems from `03-the-conflict.md` and fails at others. None has an experimentally confirmed prediction. Below, each approach gets its core idea, key equations, achievements, open problems, and the papers in this folder.

Two strategies run through all of them:
- **"Quantize gravity"**: start from GR and apply quantum rules (canonical / LQG, asymptotic safety, CDT).
- **"Gravity emerges"**: start from something quantum that is not geometry, and get spacetime out (strings / holography, entropic gravity, causal sets partly).

---

## 1. String theory / M-theory

**Idea.** Fundamental objects are 1-dimensional strings of length ~ℓ_s, not point particles. Different vibration modes are different particles, and **one mode is always a massless spin-2 particle: the graviton**. Gravity is not added; it is forced on you.

**Core equations.**
- Polyakov worldsheet action: S = −(1/4πα′) ∫ d²σ √−γ γ^{ab} ∂_a X^μ ∂_b X^ν g_μν(X)
- Quantum consistency (conformal invariance on the worldsheet) requires the **beta function to vanish**:
  ```
  β_μν = α′ R_μν + O(α′²) = 0
  ```
  **That is Einstein's vacuum equation.** GR comes out as the low-energy limit of string consistency.
- Consistency needs 10 spacetime dimensions (superstring), or 11 for M-theory. The extra 6 are curled up (compactified), e.g. on Calabi–Yau manifolds.

**Achievements.**
- Perturbatively finite (UV-finite) graviton scattering, order by order.
- **Strominger & Vafa 1996**: counted black-hole microstates and got exactly S = A/4 for certain extremal black holes. → `papers/1996-strominger-vafa-bh-entropy/`
- 1995 "second superstring revolution": the five string theories are limits of one M-theory. → `papers/1995-witten-string-dynamics/`

**Open problems.** No unique prediction for our universe: the "landscape" has ~10⁵⁰⁰ or more vacua. Supersymmetry is required but has not been seen at the LHC. A non-perturbative definition exists only via AdS/CFT. Constructing de Sitter space (our expanding universe with Λ > 0) is controversial.

Intro: `papers/1994-polchinski-what-is-string-theory/`.

---

## 2. Holography and AdS/CFT

**Idea.** A quantum gravity theory in a (d+1)-dimensional **anti-de Sitter** spacetime is *exactly equivalent* to an ordinary quantum field theory, with no gravity, living on its d-dimensional boundary. Gravity emerges from a non-gravitational quantum system.

**Background.** 't Hooft 1993 and Susskind 1994 proposed the **holographic principle**: the number of degrees of freedom in a region scales with its boundary *area*, not its volume, just like S_BH = A/4. → `papers/1993-thooft-dimensional-reduction/`, `papers/1994-susskind-world-as-hologram/`, `papers/2002-bousso-holographic-principle/`

**Maldacena 1997**: Type IIB string theory on AdS₅ × S⁵ is the same theory as N=4 super-Yang–Mills in 4D. This is the most-cited paper in high-energy physics. → `papers/1997-maldacena-ads-cft/`. Dictionary (GKPW/Witten 1998):
```
Z_gravity[φ → φ₀ on boundary] = ⟨ exp( ∫ φ₀ 𝒪 ) ⟩_CFT
```
→ `papers/1998-witten-ads-holography/`

**Entanglement builds geometry.**
- **Ryu–Takayanagi 2006**: entanglement entropy of a boundary region = area of a minimal bulk surface / 4G:
  ```
  S_A = Area(γ_A) / (4 G_N)
  ```
  → `papers/2006-ryu-takayanagi/`
- Van Raamsdonk 2010: removing entanglement tears spacetime apart. → `papers/2010-van-raamsdonk-entanglement-spacetime/`
- Maldacena 2001: eternal black holes are entangled pairs of CFTs. → `papers/2001-maldacena-eternal-black-holes/`
- Page-curve / island results of 2019–20 (see `03-the-conflict.md` §4).

**Open problems.** Our universe is (approximately) de Sitter, not anti-de Sitter. Holography for flat or de Sitter space ("celestial holography", "dS/CFT") is unfinished. It is also unclear how a local bulk observer is described.

---

## 3. Loop quantum gravity (LQG)

**Idea.** Quantize GR directly, without a background. Space itself is made of discrete quanta.

**Key steps.**
- **Ashtekar 1986**: rewrote GR in terms of an SU(2) connection A^i_a and a densitized triad E^a_i, so GR looks like a gauge theory. → `TO_DOWNLOAD.md`
- Basic variables: **holonomies** (Wilson loops) h_e[A] = 𝒫 exp ∫_e A, and fluxes of E.
- **Spin networks** (Rovelli–Smolin 1995): graphs labelled by SU(2) spins j. They form an orthonormal basis of the quantum states of geometry. → `papers/1995-rovelli-smolin-spin-networks/`
- **Area is quantized:**
  ```
  Â(S) |ψ⟩ = 8π γ ℓ_P² Σ_p √( j_p (j_p + 1) ) |ψ⟩
  ```
  γ = Barbero–Immirzi parameter. Volume is also quantized.
- **Spin foams**: a path-integral (covariant) version. The EPRL model is the main one.
- **Loop quantum cosmology**: the Big Bang is replaced by a **Big Bounce**.

**Achievements.** A rigorous kinematical Hilbert space (the LOST uniqueness theorem). Discrete geometry. Black-hole entropy ∝ area (with γ fixed to match A/4).

**Open problems.** It has not been shown that smooth GR emerges as the classical limit. The Hamiltonian-constraint dynamics are ambiguous. γ has to be tuned. Matter is not unified.

Reviews: `papers/1997-rovelli-loop-quantum-gravity-review/`, `papers/2004-ashtekar-lewandowski-lqg-status/`.

---

## 4. Canonical quantum gravity / Wheeler–DeWitt (1967)

Apply canonical quantization to ADM gravity: Ĥ Ψ[h] = 0 (see `03-the-conflict.md` §3). It is the conceptual parent of LQG and of quantum cosmology (Hartle–Hawking "no-boundary" wavefunction, 1983). It has not been made mathematically rigorous in the metric variables. DeWitt 1967 is in `TO_DOWNLOAD.md`; Isham's review is in `papers/1992-isham-problem-of-time/`.

---

## 5. Asymptotic safety (Weinberg 1979; Reuter 1996)

**Idea.** Perhaps GR is non-renormalizable only *perturbatively*. If the running couplings approach a **non-Gaussian fixed point** at high energy, with only finitely many relevant directions, the theory is predictive and UV-complete. No new ingredients are needed.

**Core equation (Wetterich–Reuter functional renormalization group):**
```
k ∂_k Γ_k = ½ STr[ (Γ_k^{(2)} + R_k)⁻¹ k ∂_k R_k ]
```
Dimensionless Newton coupling g(k) = G(k) k²: g → g* ≠ 0 as k → ∞.

**Achievements.** A fixed point is found in every truncation studied (Einstein–Hilbert, R², f(R) up to high order, matter couplings). A prediction of the Higgs mass near 126 GeV (Shaposhnikov–Wetterich 2009) came before its discovery. → `papers/2009-shaposhnikov-wetterich-higgs-mass/`

**Open problems.** Results come from *truncations*: is the fixed point real? Lorentzian versus Euclidean signature. Unitarity with higher-derivative terms.

→ `papers/1996-reuter-asymptotic-safety/`, `papers/2012-reuter-saueressig-quantum-einstein-gravity/`, `papers/2026-eichhorn-asymptotic-safety-review/` (2026 review, very current).

---

## 6. Causal dynamical triangulations (CDT)

**Idea.** Define the gravitational path integral ∫𝒟g e^{iS} *numerically*, as a sum over spacetimes glued from flat 4-simplices with a fixed causal (time) structure. Rotate to Euclidean signature and run Monte-Carlo simulations.

**Achievements.** A phase emerges whose large-scale shape is a **4-dimensional de Sitter universe**. Dimensional reduction: the spectral dimension drops from 4 to about 2 at short scales. Several approaches see this, which hints at something universal.

**Open problems.** A continuum limit (a second-order phase transition) has not been firmly established. It is hard to add matter and to define observables.

→ `papers/2001-ambjorn-jurkiewicz-loll-cdt/`, `papers/2012-ambjorn-et-al-cdt-review/`

---

## 7. Causal set theory (Bombelli, Lee, Meyer, Sorkin 1987)

**Idea.** Spacetime is fundamentally a **discrete set of events ordered by causality**: "Order + Number = Geometry". A partial order (causal order) fixes the metric up to a conformal factor, and counting elements fixes the volume.

**Achievements.** Lorentz invariance is preserved despite discreteness (random sprinkling). It **predicted** a fluctuating cosmological constant of the observed order of magnitude, Λ ~ 1/√V (Sorkin, ~1987, before the 1998 discovery).

**Open problems.** Dynamics (how causal sets "grow") and recovery of manifold-like sets.

→ `papers/2019-surya-causal-sets/`; original 1987 PRL in `TO_DOWNLOAD.md`.

---

## 8. Emergent / thermodynamic gravity

- **Jacobson 1995**: assume δQ = T dS for every local Rindler horizon, with S ∝ area. The Einstein equations then follow as an **equation of state**. Gravity might be like hydrodynamics: you should not quantize it, any more than you quantize sound waves. → `papers/1995-jacobson-thermodynamics-of-spacetime/`
- **Verlinde 2010**: gravity as an entropic force; F = ma and Newton's law from holographic screens. → `papers/2010-verlinde-entropic-gravity/`

Open problem: what are the microscopic degrees of freedom?

---

## 9. Gravity-induced collapse (Diósi 1987; Penrose 1996)

**Idea.** Superposing two different spacetime geometries is unstable. It collapses on a timescale τ ≈ ħ / E_G, where E_G is the gravitational self-energy of the *difference* between the two mass distributions. This would also solve the measurement problem.

Testable with large superpositions. Diósi–Penrose parameter-free versions were constrained by an underground radiation experiment (Donadi et al., *Nature Physics* 2020). Paper: Penrose 1996, *Gen. Rel. Grav.* 28, 581 → `TO_DOWNLOAD.md`.

---

## 10. Classical gravity coupled to quantum matter (Oppenheim 2018–23)

Gravity stays fundamentally **classical** but **stochastic**. Consistency requires a trade-off: decoherence of matter versus diffusion of the metric. This **is testable**: precision mass measurements bound the diffusion from one side and decoherence experiments from the other. → `papers/2018-oppenheim-postquantum-classical-gravity/`

---

## 11. Other directions (not covered in depth)

- **Non-commutative geometry** (Connes): [x^μ, x^ν] = iθ^{μν}. The spectral action reproduces the Standard Model + GR.
- **Group field theory**, **tensor models**.
- **Hořava–Lifshitz gravity** (2009): gives up Lorentz invariance at high energy to gain renormalizability.
- **Twistor theory** (Penrose).
- **Higher-derivative gravity** (Stelle 1977): R + R² is renormalizable, but has a ghost (a unitarity problem).
- **Shape dynamics**, **E8 theory** (Lisi; widely considered unsuccessful).

---

## Comparison table

| Approach | UV-complete? | Gets GR at low energy? | BH entropy A/4? | Background-independent? | Test? |
|---|---|---|---|---|---|
| String / M | Perturbatively yes | Yes | Yes (special BHs) | Only via AdS/CFT | None yet |
| AdS/CFT | Yes (in AdS) | Yes | Yes | Partly | — |
| LQG | Claimed | Unproven | With tuned γ | Yes | LQC imprints? |
| Asymptotic safety | If fixed point is real | Yes | Unclear | Partly | Higgs mass, matter couplings |
| CDT | If continuum limit exists | dS shape emerges | Unclear | Yes | — |
| Causal sets | Discrete | Partly | Partly | Yes | Λ fluctuations |
| Emergent | n/a | Yes (by construction) | Input | — | — |
| Oppenheim CQ | n/a | Yes | — | — | Yes (table-top) |

**Overall honest status (2026):** the information paradox has made the most progress (islands / Page curve, via holography). Experiment is moving fastest in table-top tests of whether gravity can entangle masses (BMV-type experiments). Nobody has an accepted, complete theory.

### Broad reviews in this folder
- Carlip, *Quantum gravity: a progress report* (2001) → `papers/2001-carlip-quantum-gravity-progress/`
- Kiefer, *Quantum gravity: general introduction* (2005) → `papers/2005-kiefer-quantum-gravity-intro/`
- Kiefer, *Gravity and the quantum* (2004) → `papers/2004-kiefer-gravity-and-the-quantum/`
