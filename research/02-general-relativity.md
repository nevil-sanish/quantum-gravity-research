# 02 — General Relativity: the equations and how they were found

General relativity (GR) is Einstein's theory of gravity, completed in November 1915. Gravity is not a force. It is the **curvature of spacetime**, and matter and energy cause that curvature. In Wheeler's summary: *"Spacetime tells matter how to move; matter tells spacetime how to curve."*

Notation: indices μ, ν = 0,1,2,3; repeated indices are summed; signature (−,+,+,+); G = Newton's constant.

---

## 1. Road to GR

| Year | Step |
|---|---|
| 1905 | **Special relativity**: Minkowski spacetime ds² = −c²dt² + dx² + dy² + dz²; E = mc² |
| 1907 | **Equivalence principle**: gravity cannot be locally distinguished from acceleration ("happiest thought of my life") |
| 1912 | Einstein, with Marcel Grossmann, realizes gravity must be described by a curved metric g_μν, using Riemannian geometry |
| 1913 | *Entwurf* theory: almost right, but its field equations were not generally covariant |
| Nov 1915 | Four papers to the Prussian Academy; the final one, 25 Nov 1915, gives the correct field equations. Hilbert derives them from an action at about the same time. |
| 1916 | Full review paper: *Die Grundlage der allgemeinen Relativitätstheorie*, *Ann. Phys.* 354, 769 |

---

## 2. The mathematical objects

- **Metric** g_μν(x): measures distances and times. ds² = g_μν dx^μ dx^ν.
- **Christoffel symbols** (connection):
  ```
  Γ^λ_{μν} = ½ g^{λσ} (∂_μ g_{σν} + ∂_ν g_{σμ} − ∂_σ g_{μν})
  ```
- **Riemann curvature tensor:**
  ```
  R^ρ_{σμν} = ∂_μ Γ^ρ_{νσ} − ∂_ν Γ^ρ_{μσ} + Γ^ρ_{μλ} Γ^λ_{νσ} − Γ^ρ_{νλ} Γ^λ_{μσ}
  ```
- **Ricci tensor** R_μν = R^λ_{μλν}, and **Ricci scalar** R = g^{μν} R_μν.
- **Einstein tensor** G_μν = R_μν − ½ R g_μν. The Bianchi identity makes it divergence-free: ∇^μ G_μν = 0.

---

## 3. The Einstein field equations (EFE)

```
R_μν − ½ R g_μν + Λ g_μν = (8πG / c⁴) T_μν
```

- Left side: geometry (curvature). Right side: matter, through the **stress–energy tensor** T_μν.
- Λ is the **cosmological constant**. Einstein added it in 1917 and later regretted it. It is now measured as dark energy, Λ ≈ 1.1 × 10⁻⁵² m⁻².
- These are 10 coupled, non-linear partial differential equations for g_μν.
- Consistency: ∇^μ T_μν = 0 (local energy–momentum conservation) follows automatically.

**Action form** (Einstein–Hilbert, 1915):

```
S = (c⁴ / 16πG) ∫ (R − 2Λ) √(−g) d⁴x  +  S_matter
```

Varying S with respect to g^{μν} gives the EFE. **This action is the starting point for almost every quantum gravity attempt.**

**Newtonian limit:** for weak fields and slow motion, g_00 ≈ −(1 + 2Φ/c²) and the EFE reduce to Poisson's equation ∇²Φ = 4πGρ.

---

## 4. How matter moves — the geodesic equation

Free particles follow the "straightest possible" paths in curved spacetime:

```
d²x^λ/dτ² + Γ^λ_{μν} (dx^μ/dτ)(dx^ν/dτ) = 0
```

---

## 5. Exact solutions

### Schwarzschild (1916) — non-rotating black hole or star

```
ds² = −(1 − r_s/r) c²dt² + (1 − r_s/r)⁻¹ dr² + r² dΩ²,     r_s = 2GM/c²
```

Karl Schwarzschild found this while serving on the WWI eastern front, weeks after Einstein's paper. It contains two special radii:
- r = r_s: the **event horizon**. It is only a coordinate artefact; spacetime is smooth there.
- r = 0: a true **curvature singularity**. The Kretschmann scalar R_{μνρσ}R^{μνρσ} = 12 r_s² / r⁶ → ∞.

Paper (English translation): `papers/1916-schwarzschild-mass-point/`.

### Kerr (1963) — rotating black hole

Has mass M and angular momentum J = Ma. It is the end-state of realistic collapse. Paper: Kerr, *PRL* 11, 237 (1963), DOI 10.1103/PhysRevLett.11.237.

### FLRW (1922–1935) — the expanding universe

```
ds² = −c²dt² + a(t)² [ dr²/(1 − kr²) + r² dΩ² ]
```

This gives the **Friedmann equation**: (ȧ/a)² = (8πG/3)ρ − kc²/a² + Λc²/3. Followed backwards in time, it leads to a = 0: the **Big Bang singularity**.

### Gravitational waves (1916, detected 2015)

Linearize g_μν = η_μν + h_μν. In vacuum, □h̄_μν = 0: waves moving at speed c. LIGO first detected them on 14 Sep 2015, from merging black holes.

---

## 6. Hamiltonian (canonical) form — ADM (1959–62)

Arnowitt, Deser and Misner split spacetime into space plus time:

```
ds² = −N² dt² + h_ij (dx^i + N^i dt)(dx^j + N^j dt)
```

- h_ij = spatial metric. N = lapse, N^i = shift. These are not dynamical: they are Lagrange multipliers.
- The dynamics come with **constraints**:
  - Hamiltonian constraint: ℋ ≈ 0
  - Momentum (diffeomorphism) constraints: ℋ_i ≈ 0
- **The total Hamiltonian is a sum of constraints, so it vanishes.** Quantize this naively and you get the **Wheeler–DeWitt equation** Ĥ Ψ = 0, which has no time in it. This is the **problem of time** (see `03-the-conflict.md`).

Paper: `papers/1962-adm-dynamics-of-gr/`, the 2004 republication of the 1962 review.

---

## 7. Singularity theorems — Penrose (1965), Hawking (1966–70)

Under reasonable energy conditions (e.g. R_μν k^μ k^ν ≥ 0 for null k), once a **trapped surface** forms (as in gravitational collapse), spacetime is **geodesically incomplete**: some light rays end after finite affine length.

Consequence: **GR predicts its own breakdown** at black-hole centres and at the Big Bang. Everyone expects quantum gravity to resolve these singularities.

- Penrose, *PRL* 14, 57 (1965), DOI 10.1103/PhysRevLett.14.57. Nobel Prize 2020.
- Hawking & Penrose, *Proc. R. Soc. A* 314, 529 (1970).

---

## 8. Black hole thermodynamics (1972–75)

| Law | Black hole version |
|---|---|
| 0th | Surface gravity κ is constant on the horizon |
| 1st | dM = (κ/8πG) dA + Ω dJ + Φ dQ |
| 2nd | Horizon area never decreases (Hawking area theorem) |

Bekenstein (1973) argued that a black hole has real entropy proportional to its area. Hawking (1975) proved it radiates, and fixed the coefficient:

```
S_BH = k_B c³ A / (4 G ħ) = k_B A / (4 ℓ_P²)
```

**This formula contains G (gravity), ħ (quantum) and k_B (thermodynamics) together.** It is the best-known "datum" any quantum gravity theory must reproduce by counting microstates.

---

## 9. Experimental status (as of 2026)

GR has passed every test: Mercury's perihelion (1915), light bending (1919), gravitational redshift (Pound–Rebka 1959), Shapiro delay, binary-pulsar orbital decay (Hulse–Taylor, Nobel 1993), LIGO/Virgo waves (2015–), and black-hole images from the Event Horizon Telescope (M87* 2019, Sgr A* 2022). GPS works only because it applies GR corrections (about 38 μs/day).

**No experiment so far has seen a quantum gravity effect.** Planck-scale energies (about 10¹⁹ GeV) are 15 orders of magnitude above the LHC.

---

## Key references

| Paper | Where |
|---|---|
| Einstein 1915 (field equations) | `papers/1915-einstein-field-equations/` |
| Einstein 1916 (foundations, English translation) | `papers/1916-einstein-foundation-of-gr/` |
| Schwarzschild 1916 (English translation) | `papers/1916-schwarzschild-mass-point/` |
| ADM 1962 | `papers/1962-adm-dynamics-of-gr/` |
| Penrose 1965, Kerr 1963, Bekenstein 1973, Hawking 1975 | `papers/TO_DOWNLOAD.md` |

Recommended textbooks: Carroll, *Spacetime and Geometry* (free lecture-notes version: `papers/1997-carroll-gr-lecture-notes/`); Misner–Thorne–Wheeler, *Gravitation*; Wald, *General Relativity*; Hawking & Ellis, *The Large Scale Structure of Space-Time*.
