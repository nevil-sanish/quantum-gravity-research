# 07 — Lean target 1: Schwarzschild solves Einstein's vacuum equations

## The claim

The Schwarzschild metric (signature +,−,−,−; coordinates t, r, θ, φ; r_s = 2GM/c²)

```
ds² = (1 − r_s/r) dt² − (1 − r_s/r)⁻¹ dr² − r² dθ² − r² sin²θ dφ²
```

has **vanishing Ricci tensor**, R_μν = 0, everywhere outside the horizon (r > r_s, 0 < θ < π). In other words, it solves Einstein's field equations in vacuum. Schwarzschild found this in 1916 (`papers/1916-schwarzschild-mass-point/`).

## Why this target

- **Correction (2026-12-05): this is NOT a gap. It was already proved in Lean.** A later prior-art search found existing derived proofs:
  - `richardsondx/lean-geometry-pde`, file `lean-phase1/PseudoRiemannian/Einstein.lean`, theorem `schwarzschild_ricci_eq_zero`: Christoffels via the Koszul formula, coordinate-based, Lean 4.36, MIT licence.
  - `x-oai/ProjectAinos`, theorem `ricci_eq_zero` in `SchwarzschildVacuum.lean` (manifold-based).
  - Physlib's unmerged `gravity` branch, vendored in `BishopWolf/physics` as `SchwarzschildCurvature.lean`.
  
  Our proof is an independent re-derivation in Physlib's conventions, not a first. Physlib's merged `PhyslibAlpha` file is the one that says the field equations are not verified there.
- **It is the "reduces to GR" check.** Any new unification proposal must reproduce GR at large distances (`03-the-conflict.md`, "What a solution must do"). The machinery built here is what that check needs: from a metric to Christoffel symbols, then Riemann, then Ricci.
- **Honest scope:** this verifies a 1916 result. It adds no new physics. Its value is that it is machine-checked from the definitions, with no formula taken on trust.

## Conventions (copied from Physlib `PhyslibAlpha/Relativity/General/CoordinateMetric`)

- Γ^k_ij = ½ Σ_l g^{kl} (∂_i g_jl + ∂_j g_il − ∂_l g_ij)
- R^ρ_σμν = ∂_μ Γ^ρ_νσ − ∂_ν Γ^ρ_μσ + Σ_l (Γ^ρ_μl Γ^l_νσ − Γ^ρ_νl Γ^l_μσ)
- R_σν = Σ_ρ R^ρ_σρν
- Signature (+,−,−,−), so g_tt = 1 − r_s/r. Note that `02-general-relativity.md` uses (−,+,+,+); the physics is the same.
- Partial derivative ∂_i f at x is the ordinary 1-D derivative of `s ↦ f(x with coordinate i set to s)`.

## Milestones

| | Milestone | Status |
|---|---|---|
| M1 | Definitions; closed-form Christoffel symbols; derivative of Christoffels on the open domain | **Done**: `christoffel_eq_Γc`, `pd_christoffel`, `riemann_eq_Rc` |
| M2 | **Theorem `ricci_eq_zero`**: all 16 components R_σν = 0 for r > r_s, 0 < θ < π | **Done** |
| M3 | **Non-vacuity check**: R^r_{trt} = −r_s(r − r_s)/r⁴ ≠ 0. This proves the derivative machinery is not silently returning 0, which would make "Ricci = 0" trivially true. | **Done**: `riemann_r_trt`, `riemann_r_trt_ne_zero` |

## Result (2026-12-05)

All code is in `lean/QuantumGravity/QuantumGravity/Schwarzschild.lean`. `lake build` gives **Build completed successfully (18256 jobs)**, with no `sorry`. `#print axioms` shows that all three main theorems depend only on Lean's standard axioms (`propext`, `Classical.choice`, `Quot.sound`).

```lean
theorem ricci_eq_zero {x : Pt} (hx : Exterior rs x) (σ ν : Fin 4) : ricci rs x σ ν = 0
theorem riemann_r_trt {x : Pt} (hx : Exterior rs x) :
    riemann rs x 1 0 1 0 = -(rs * (x 1 - rs)) / (x 1) ^ 4
```

`Exterior rs x` means 0 < r_s < r and 0 < θ < π.

**What is assumed (the trusted base):**
1. The metric components (`gd`).
2. The textbook formulas for Christoffel symbols, Riemann and Ricci, copied from Physlib.
3. The definition of a coordinate partial derivative as a 1-D `deriv` along a coordinate line.

Everything after that is derived by Lean, including every derivative. The derivative tables (`gdr`, `gdrr`, …) are not assumptions: each one is proved with a `HasDerivAt` lemma.

**What it does not cover:**
- The horizon r = r_s and the interior r < r_s; these coordinates break down there.
- The poles θ = 0, π.
- Coordinate independence: there is no manifold or tensor structure, only components in one chart.

## Possible follow-ups

- ~~Derive the Kretschmann scalar from the metric.~~ **Done**: `Kretschmann.lean`, theorem `kretschmann_eq` (K = 12 r_s²/r⁶ on the exterior). The value is textbook; GitHub code search found no earlier Lean derivation from the metric (BishopWolf/physics uses an assumed tidal ansatz).
- Port to Physlib's `CoordinateMetric` and contribute upstream. Before swapping in Physlib's `∂_`, prove it agrees with our `pd` (a 1-D derivative along a coordinate line) on differentiable functions; this has not been checked.
- Do the same for Kerr (rotating) and FLRW (cosmology).
