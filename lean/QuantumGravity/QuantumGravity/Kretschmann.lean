import QuantumGravity.Basic
import QuantumGravity.Schwarzschild

set_option linter.style.header false
set_option linter.style.longLine false

/-!
# The Kretschmann scalar of Schwarzschild, derived from the metric

`K = R_{ρσμν} R^{ρσμν}` is defined as the full index contraction of the Riemann tensor
computed in `Schwarzschild.lean` (from the metric, via Christoffel symbols and their
derivatives). We prove `K = 12 rs² / r⁶` on the exterior region `r > rs`, `0 < θ < π`.

The value is the standard textbook result (`48 M² / r⁶` with `rs = 2M`). It is not new physics.
What is new here, as far as a GitHub code search found, is deriving it in Lean from the metric
rather than from an assumed curvature ansatz.
-/

open Real

namespace QuantumGravity.Schwarzschild

variable {rs : ℝ}

/-! ## Definition: full contraction, one index at a time -/

variable (rs) in
/-- Fully covariant Riemann tensor `R_{ρσμν} = g_{ρα} R^α_{σμν}`. -/
noncomputable def riemannLow (x : Pt) (ρ σ μ ν : Fin 4) : ℝ :=
  ∑ α, gm rs ρ α (x 1) (x 2) * riemann rs x α σ μ ν

variable (rs) in
/-- `R^ρ{}^σ{}_{μν} = g^{σβ} R^ρ_{βμν}`. -/
noncomputable def riemannUp1 (x : Pt) (ρ σ μ ν : Fin 4) : ℝ :=
  ∑ β, gim rs σ β (x 1) (x 2) * riemann rs x ρ β μ ν

variable (rs) in
/-- `R^{ρσμ}{}_ν = g^{μγ} R^{ρσ}{}_{γν}`. -/
noncomputable def riemannUp2 (x : Pt) (ρ σ μ ν : Fin 4) : ℝ :=
  ∑ γ, gim rs μ γ (x 1) (x 2) * riemannUp1 rs x ρ σ γ ν

variable (rs) in
/-- Fully contravariant Riemann tensor `R^{ρσμν} = g^{νδ} R^{ρσμ}{}_δ`. -/
noncomputable def riemannUp (x : Pt) (ρ σ μ ν : Fin 4) : ℝ :=
  ∑ δ, gim rs ν δ (x 1) (x 2) * riemannUp2 rs x ρ σ μ δ

variable (rs) in
/-- **Kretschmann scalar** `K = R_{ρσμν} R^{ρσμν}`. -/
noncomputable def kretschmann (x : Pt) : ℝ :=
  ∑ ρ, ∑ σ, ∑ μ, ∑ ν, riemannLow rs x ρ σ μ ν * riemannUp rs x ρ σ μ ν

/-! ## Closed-form Riemann table -/

variable (rs) in
/-- Sectional-curvature coefficient: `-rs/r³` on the `(t,r)` and `(θ,φ)` planes,
`rs/(2r³)` on the other four coordinate planes. -/
noncomputable def kc (ρ σ : Fin 4) (r : ℝ) : ℝ :=
  if (ρ = 0 ∧ σ = 1) ∨ (ρ = 1 ∧ σ = 0) ∨ (ρ = 2 ∧ σ = 3) ∨ (ρ = 3 ∧ σ = 2) then -(rs / r ^ 3)
  else rs / (2 * r ^ 3)

variable (rs) in
/-- `R^ρ_{σμν}`: nonzero only when `ρ ≠ σ` and `{μ, ν} = {ρ, σ}`. -/
noncomputable def Rt (ρ σ μ ν : Fin 4) (r θ : ℝ) : ℝ :=
  if ρ ≠ σ ∧ μ = ρ ∧ ν = σ then gd rs r θ σ * kc rs ρ σ r
  else if ρ ≠ σ ∧ μ = σ ∧ ν = ρ then -(gd rs r θ σ * kc rs ρ σ r)
  else 0

set_option maxHeartbeats 4000000 in
lemma Rc_eq_Rt {r θ : ℝ} (h0 : r ≠ 0) (h1 : r - rs ≠ 0) (hs : sin θ ≠ 0) (ρ σ μ ν : Fin 4) :
    Rc rs ρ σ μ ν r θ = Rt rs ρ σ μ ν r θ := by
  fin_cases ρ <;> fin_cases σ <;> fin_cases μ <;> fin_cases ν <;>
    simp [Rt, kc, Rc, pdΓ, Γc_r, Γc_θ, Γc, Dg, DgR, DgT, dgd, ddr, ddθ, gd, gdr, gdθ, gdrr, gdrθ,
      gdθθ, Fin.sum_univ_four] <;>
    field_simp <;>
    ring1

lemma riemann_eq_Rt {x : Pt} (hx : Exterior rs x) (ρ σ μ ν : Fin 4) :
    riemann rs x ρ σ μ ν = Rt rs ρ σ μ ν (x 1) (x 2) := by
  rw [riemann_eq_Rc hx, Rc_eq_Rt hx.r_ne hx.r_sub_ne hx.sin_ne]

/-! ## Assembly -/

/-- The metric is diagonal, so the full contraction collapses to
`Σ g_ρρ g^σσ g^μμ g^νν (R^ρ_{σμν})²`. -/
lemma kretschmann_diag (x : Pt) :
    kretschmann rs x = ∑ ρ, ∑ σ, ∑ μ, ∑ ν,
      gd rs (x 1) (x 2) ρ * riemann rs x ρ σ μ ν *
        ((gd rs (x 1) (x 2) ν)⁻¹ * ((gd rs (x 1) (x 2) μ)⁻¹ *
          ((gd rs (x 1) (x 2) σ)⁻¹ * riemann rs x ρ σ μ ν))) := by
  simp only [kretschmann, riemannLow, riemannUp, riemannUp2, riemannUp1, gm, gim, ite_mul,
    zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true]

/-- **Kretschmann scalar of Schwarzschild**, derived from the metric:
`R_{ρσμν} R^{ρσμν} = 12 rs² / r⁶` on the exterior region. -/
theorem kretschmann_eq {x : Pt} (hx : Exterior rs x) :
    kretschmann rs x = 12 * rs ^ 2 / (x 1) ^ 6 := by
  rw [kretschmann_diag]
  simp only [riemann_eq_Rt hx]
  have h0 := hx.r_ne
  have h1 := hx.r_sub_ne
  have hs := hx.sin_ne
  generalize x 1 = r at h0 h1
  generalize x 2 = θ at hs
  simp [Rt, kc, gd, Fin.sum_univ_four]
  field_simp
  ring

/-- The derived scalar agrees with the closed-form formula used in `Basic.lean`, so the facts
proved there (finite at `r = rs`, divergent as `r → 0⁺`) are facts about this formula. The
derivation itself covers only the exterior `r > rs`. -/
theorem kretschmann_eq_basic {x : Pt} (hx : Exterior rs x) :
    kretschmann rs x = _root_.QuantumGravity.kretschmann rs (x 1) := by
  rw [kretschmann_eq hx, _root_.QuantumGravity.kretschmann]

end QuantumGravity.Schwarzschild
