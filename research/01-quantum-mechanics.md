# 01 — Quantum Mechanics: the equations and how they were found

Quantum mechanics (QM) describes matter and light at small scales. Its modern form is **quantum field theory (QFT)**, and the best-tested QFT is the **Standard Model**. This file lists the core equations in the order they were discovered, what each one means, and which paper introduced it.

Notation: ħ = h/2π (reduced Planck constant), c = speed of light, i = √−1, ψ = wavefunction, Ĥ = Hamiltonian (energy operator).

---

## 1. Old quantum theory (1900–1924): the clues

| Year | Who | Result | Equation |
|---|---|---|---|
| 1900 | Planck | Black-body radiation needs energy in packets | E = hν |
| 1905 | Einstein | Photoelectric effect: light itself comes in quanta (photons) | E_kin = hν − W |
| 1913 | Bohr | Hydrogen atom: angular momentum is quantized | L = nħ, E_n = −13.6 eV / n² |
| 1924 | de Broglie | Matter is also a wave | λ = h / p |

These were rules bolted onto classical physics. They worked for hydrogen and failed for nearly everything else. That failure pushed physicists toward a real theory.

---

## 2. Matrix mechanics — Heisenberg (1925), Born & Jordan (1925)

Heisenberg dropped unobservable electron orbits and worked only with measurable transition frequencies and intensities. Born recognized the resulting arrays as **matrices**, which do not commute.

**Canonical commutation relation** (the core of QM):

```
[x̂, p̂] = x̂ p̂ − p̂ x̂ = iħ
```

**Heisenberg equation of motion** (operators evolve in time, states stay fixed):

```
dÂ/dt = (i/ħ) [Ĥ, Â] + ∂Â/∂t
```

- Paper: W. Heisenberg, *Z. Phys.* 33, 879 (1925), DOI 10.1007/BF01328377. See `papers/TO_DOWNLOAD.md`.

---

## 3. Wave mechanics — Schrödinger (1926)

Schrödinger wrote down a wave equation for de Broglie's matter waves.

**Time-dependent Schrödinger equation:**

```
iħ ∂ψ(x,t)/∂t = Ĥ ψ(x,t),     Ĥ = −(ħ²/2m)∇² + V(x)
```

**Time-independent (energy eigenvalue) form:**

```
Ĥ ψ = E ψ
```

He solved it for hydrogen and got Bohr's energy levels with no ad-hoc rules. He then proved that wave mechanics and matrix mechanics are mathematically equivalent.

- Papers: E. Schrödinger, "Quantisierung als Eigenwertproblem", *Ann. Phys.* 384, 361 (1926), DOI 10.1002/andp.19263840404; part II: 384, 489, DOI 10.1002/andp.19263840602.

---

## 4. Born rule — the probability interpretation (1926)

The wavefunction is not a physical wave. Its squared magnitude is a **probability density**:

```
P(x) = |ψ(x)|²,       ∫ |ψ|² dx = 1
```

For a measurement of observable Â with eigenstates |aₙ⟩: P(aₙ) = |⟨aₙ|ψ⟩|².

- Paper: M. Born, *Z. Phys.* 37, 863 (1926), DOI 10.1007/BF01397477.

---

## 5. Uncertainty principle — Heisenberg (1927), Kennard, Robertson

```
Δx · Δp ≥ ħ/2
```

General (Robertson) form, for any two observables:

```
ΔA · ΔB ≥ ½ |⟨[Â, B̂]⟩|
```

This is a **theorem** of the Hilbert-space formalism: it follows from the Cauchy–Schwarz inequality. That makes it a realistic first target for Lean (see `06-what-lean-can-verify.md`).

- Paper: W. Heisenberg, *Z. Phys.* 43, 172 (1927), DOI 10.1007/BF01397280.

---

## 6. The formal structure — Dirac (1930) and von Neumann (1932)

The **postulates of QM**, as now taught:

1. A state is a unit vector |ψ⟩ in a complex Hilbert space ℋ.
2. Observables are self-adjoint operators on ℋ.
3. Measurement outcomes are eigenvalues; probabilities follow the Born rule.
4. After measurement the state collapses to the eigenstate (projection postulate).
5. Between measurements the state evolves unitarily: |ψ(t)⟩ = U(t)|ψ(0)⟩, with U(t) = e^{−iĤt/ħ}.
6. Composite systems use the tensor product ℋ_A ⊗ ℋ_B. This is where **entanglement** comes from.

Postulates 4 and 5 conflict: this is the **measurement problem**. It matters for quantum gravity, because Penrose and others propose that gravity causes the collapse (see `04-approaches.md`).

Books: Dirac, *The Principles of Quantum Mechanics* (1930); von Neumann, *Mathematische Grundlagen der Quantenmechanik* (1932).

---

## 7. Relativistic quantum mechanics

### Klein–Gordon equation (1926) — spin-0 particles

Take E² = p²c² + m²c⁴ and substitute E → iħ∂ₜ and p → −iħ∇:

```
(1/c²) ∂²φ/∂t² − ∇²φ + (mc/ħ)² φ = 0      i.e.   (□ + m²c²/ħ²) φ = 0
```

Problem: it allows negative probability densities, so it cannot be a single-particle wave equation.

### Dirac equation (1928) — spin-½ particles (electrons)

Dirac wanted an equation that is first-order in time:

```
(iħ γ^μ ∂_μ − mc) ψ = 0,      {γ^μ, γ^ν} = 2η^{μν}
```

Spin came out automatically, along with the electron's magnetic moment (g = 2). It also predicted **antimatter**: the positron, found in 1932.

- Paper: P.A.M. Dirac, "The quantum theory of the electron", *Proc. R. Soc. A* 117, 610 (1928), DOI 10.1098/rspa.1928.0023.

---

## 8. Path integral — Feynman (1948)

Feynman's alternative formulation: the amplitude to go from a to b is a sum over **all paths**, each weighted by its classical action:

```
⟨b| e^{−iĤT/ħ} |a⟩ = ∫ 𝒟x(t) · e^{iS[x]/ħ},     S = ∫ L dt
```

This form matters most for quantum gravity. The obvious guess for quantum gravity is to sum over all spacetime geometries:

```
Z = ∫ 𝒟g_{μν} · e^{iS_EH[g]/ħ}
```

Making that expression well-defined is the open problem (see `03-the-conflict.md`).

- Paper: R.P. Feynman, *Rev. Mod. Phys.* 20, 367 (1948), DOI 10.1103/RevModPhys.20.367.

---

## 9. Quantum field theory (1927–1970s)

Particles are excitations of **fields** that fill space. Fields become operators, and particles can be created and destroyed.

**Quantum electrodynamics (QED)** Lagrangian:

```
ℒ_QED = ψ̄ (iγ^μ D_μ − m) ψ − ¼ F_{μν} F^{μν},     D_μ = ∂_μ + ieA_μ
```

**Renormalization.** Loop calculations give infinities. In a *renormalizable* theory, all of them can be absorbed into a **finite number** of measured constants (mass and charge). Tomonaga, Schwinger, Feynman and Dyson made QED renormalizable in the late 1940s. It predicts the electron's g−2 to about 1 part in 10¹².

**Rule of thumb (power counting):** if a coupling constant has negative mass dimension, the theory is non-renormalizable. Newton's constant G has dimension [mass]⁻² (in ħ = c = 1 units). **This is the technical root of the quantum gravity problem.**

---

## 10. The Standard Model (1961–1973)

Gauge group: SU(3)_colour × SU(2)_L × U(1)_Y.

```
ℒ_SM = −¼ F^a_{μν} F^{aμν}                     (gauge fields: gluons, W, Z, photon)
       + i ψ̄ γ^μ D_μ ψ                          (quarks and leptons)
       + |D_μ H|² − V(H),  V = −μ²|H|² + λ|H|⁴   (Higgs field)
       − (y_ij ψ̄_i H ψ_j + h.c.)                 (Yukawa couplings → masses)
```

- Glashow (1961), Weinberg (1967), Salam (1968): electroweak unification.
- 't Hooft & Veltman (1971–72): proved the theory is renormalizable.
- Gross, Wilczek, Politzer (1973): asymptotic freedom of QCD.
- Higgs boson discovered at CERN in 2012.

**What the Standard Model leaves out: gravity.** It is written on a fixed, flat spacetime background.

---

## 11. QFT in curved spacetime (1970s) — the halfway house

Quantum fields on a *classical*, curved spacetime. It gives real predictions:

- **Hawking radiation** (1974–75): black holes radiate at temperature
  ```
  T_H = ħ c³ / (8π G M k_B)
  ```
- **Unruh effect** (1976): an accelerated observer sees thermal radiation at T = ħa / (2π c k_B).

These are the main clues we have about quantum gravity. See `03-the-conflict.md`.

---

## Key references

| Paper | Where |
|---|---|
| Heisenberg 1925, Born 1926, Schrödinger 1926, Heisenberg 1927, Dirac 1928, Feynman 1948 | `papers/TO_DOWNLOAD.md` (paywalled; DOIs checked) |
| Hawking 1975, Unruh 1976 | `papers/TO_DOWNLOAD.md` |
| Kiefer, *Quantum Gravity: General Introduction* (2005) | `papers/2005-kiefer-quantum-gravity-intro/` |

Recommended textbooks: Sakurai & Napolitano, *Modern Quantum Mechanics*; Peskin & Schroeder, *An Introduction to QFT*; Weinberg, *The Quantum Theory of Fields*; Birrell & Davies, *Quantum Fields in Curved Space*.
