# 03 — Why quantum mechanics and general relativity don't fit together

Both theories work perfectly in their own domains. Problems appear only where **both** matter at once: inside black holes, at the Big Bang, and at the **Planck scale**. Here are the specific, technical reasons they clash.

---

## 0. The Planck scale — where both matter

Combining ħ, G and c gives unique units of length, time and mass:

```
ℓ_P = √(ħG/c³) ≈ 1.6 × 10⁻³⁵ m
t_P = √(ħG/c⁵) ≈ 5.4 × 10⁻⁴⁴ s
m_P = √(ħc/G)  ≈ 2.2 × 10⁻⁸ kg  ≈ 1.2 × 10¹⁹ GeV/c²
```

Physical meaning: try to localize a particle within a region the size of its own Compton wavelength, ħ/(mc), at the scale where that region is also its Schwarzschild radius, 2Gm/c². The two meet at m ≈ m_P. At that point "measuring a position" would create a black hole.

---

## 1. Problem 1 — Gravity is non-renormalizable (the technical core)

Treat gravity like the other forces: write g_μν = η_μν + κ h_μν, with κ = √(32πG), and quantize the **graviton** h_μν (spin 2, massless).

- The coupling κ has mass dimension −1. By power counting, each loop order needs **new, infinitely many** counterterms (R², R_μν R^μν, R³, ...). Each one has a free coefficient to measure, so the theory loses all predictive power at high energy.
- **1974, 't Hooft & Veltman:** pure gravity is finite at one loop (on-shell), but **gravity + matter diverges at one loop.** → `papers/1974-thooft-veltman-one-loop-divergences/`
- **1985–86, Goroff & Sagnotti:** **pure gravity diverges at two loops**, with counterterm
  ```
  Γ_div = (209 / 2880(4π)⁴) · (1/ε) ∫ √−g  R^{αβ}_{γδ} R^{γδ}_{ρσ} R^{ρσ}_{αβ}
  ```
  This settled the question: perturbative quantum GR is not a fundamental theory. → `papers/TO_DOWNLOAD.md`

**What still works: effective field theory.** Donoghue (1994) showed that at energies E ≪ m_P, quantum GR makes **finite, unambiguous predictions**. Example: the quantum correction to Newton's potential,
```
V(r) = −(G m₁ m₂ / r) [ 1 + 3 G(m₁+m₂)/(r c²) + (41/10π) G ħ / (r² c³) + … ]
```
(These are the corrected coefficients from Bjerrum-Bohr, Donoghue & Holstein 2003, `papers/2003-bjerrum-bohr-donoghue-holstein-newton-correction/`. Donoghue's 1994 paper had different numbers. The 41/10π term is the genuine quantum (ħ) correction.)
So "GR and QM are incompatible" is too strong. **They are compatible at low energy. The problem is the UV completion: what happens near the Planck scale.** → `papers/1994-donoghue-gr-as-eft/`

---

## 2. Problem 2 — Background dependence

- QFT needs a **fixed spacetime stage**: you need a notion of time to define states, causality to define commutators [φ(x), φ(y)] = 0 for spacelike-separated points, and a vacuum.
- In GR, **spacetime is the dynamical field itself**. If it is quantum, it is in superposition, and "spacelike separated" stops being well-defined.
- GR is **diffeomorphism invariant**: points have no identity independent of the fields. So local observables at "point x" do not exist in quantum gravity.

---

## 3. Problem 3 — The problem of time

- In QM, time t is an external parameter: iħ ∂ψ/∂t = Ĥψ.
- In GR, time is one coordinate among four and can be relabelled freely.
- Canonical quantization of GR (see `02-general-relativity.md` §6) gives the **Wheeler–DeWitt equation**:
  ```
  Ĥ Ψ[h_ij] = 0,   with   Ĥ = −(16πGħ²) G_{ijkl} δ²/(δh_ij δh_kl) − (√h / 16πG)(³R − 2Λ)
  ```
  This is a "wavefunction of the universe" **with no time dependence**. How does change emerge? → Isham's review, `papers/1992-isham-problem-of-time/`; DeWitt 1967 in `TO_DOWNLOAD.md`.

---

## 4. Problem 4 — The black hole information paradox (Hawking 1976)

1. A black hole forms from matter in a **pure** quantum state.
2. It evaporates by Hawking radiation, which (at leading order) is exactly **thermal**: a **mixed** state.
3. Pure → mixed **violates unitarity**, a basic rule of QM. Information appears to be destroyed.

**Page curve (1993):** if evaporation is unitary, the entanglement entropy of the radiation must rise and then fall back to zero. Hawking's calculation gives only the rising part.

**Firewall paradox (AMPS 2012):** unitarity, the equivalence principle (a smooth horizon) and local QFT cannot all hold. → `papers/2012-amps-firewalls/`

**2019 breakthrough — "islands":** Penington and Almheiri–Engelhardt–Marolf–Maxfield computed the **Page curve** in semiclassical gravity, using the quantum extremal surface formula
```
S(R) = min ext_I [ Area(∂I)/(4Għ) + S_matter(R ∪ I) ]
```
This strongly suggests information **is** preserved. The exact microscopic mechanism is still debated. → `papers/2019-penington-entanglement-wedge/`, `papers/2019-aemm-entropy-evaporating-bh/`, `papers/2020-almheiri-et-al-entropy-hawking-radiation/`. Hawking himself changed his mind: `papers/2005-hawking-information-loss/`.

---

## 5. Problem 5 — Singularities

GR's singularity theorems (Penrose 1965, Hawking–Penrose 1970) say curvature → ∞ in black holes and at the Big Bang. A quantum theory of gravity is expected to replace these. Examples: the "bounce" in loop quantum cosmology, and fuzzballs in string theory.

---

## 6. Problem 6 — What sources gravity? (semiclassical gravity)

The simplest hybrid keeps gravity classical and quantizes matter (Møller 1962, Rosenfeld 1963):
```
G_μν = (8πG/c⁴) ⟨ψ| T̂_μν |ψ⟩
```
Problems: (a) with superpositions, the "mean field" gives predictions that contradict experiment (Page & Geilker 1981); (b) it is non-linear in ψ, and with collapse it allows faster-than-light signalling. Most physicists conclude gravity must be quantized. **Oppenheim (2018–23) disputes this**, with a consistent classical-quantum theory that has stochastic spacetime → `papers/2018-oppenheim-postquantum-classical-gravity/`.

**Experiments now in reach:** two masses, each in a spatial superposition, that become entangled *only* through gravity would show gravity is quantum (Bose et al. 2017; Marletto & Vedral 2017). → `papers/2017-bose-et-al-spin-entanglement-witness/`, `papers/2017-marletto-vedral-gravity-entanglement/`

---

## 7. Problem 7 — The cosmological constant

QFT estimates the vacuum energy density at ~m_P⁴. The observed value is about **10⁻¹²⁰** times that, "the worst prediction in physics." Gravity couples to all energy, including vacuum energy, so this problem sits exactly where QFT and GR meet.

---

## Summary table

| Clash | QM says | GR says |
|---|---|---|
| Spacetime | Fixed background | Dynamical field |
| Time | External parameter | Coordinate; no preferred time |
| Information | Always conserved (unitarity) | Black holes swallow it |
| Short distances | Renormalizable forces | Non-renormalizable; infinitely many parameters |
| Singularities | Wavefunctions spread out | Curvature → ∞ |
| Superposition | Allowed for everything | Of geometry? Unclear what it means |

**What a solution must do:** (1) be UV-complete (finite and predictive at all energies); (2) reduce to GR at large distances and to QFT on flat space when gravity is weak; (3) reproduce S_BH = A/4 by counting microstates; (4) preserve unitarity, or explain why not; (5) make at least one testable prediction. No candidate satisfies all five yet.
