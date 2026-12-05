import Mathlib

set_option linter.style.header false
set_option linter.style.longLine false

/-!
# The Schwarzschild metric is a vacuum solution of Einstein's equations

We prove, from the metric alone, that every component of the Ricci tensor of the exterior
Schwarzschild metric vanishes for `r > rs`, `0 < θ < π`.

Conventions follow Physlib (`PhyslibAlpha/Relativity/General/CoordinateMetric`):
* `Γ^k_ij = ½ Σ_l g^{kl} (∂_i g_jl + ∂_j g_il − ∂_l g_ij)`
* `R^ρ_σμν = ∂_μ Γ^ρ_νσ − ∂_ν Γ^ρ_μσ + Σ_l (Γ^ρ_μl Γ^l_νσ − Γ^ρ_νl Γ^l_μσ)`
* `R_σν = Σ_ρ R^ρ_σρν`
* signature `(+,−,−,−)`, coordinates `(t, r, θ, φ)` = indices `0, 1, 2, 3`.

`g_rr` is written `-(r / (r - rs))`, which equals `-(1 - rs/r)⁻¹` for `r ≠ 0`.

As a non-vacuity check (the partial derivatives are not silently zero) we also prove
`R^r_{trt} = -rs (r - rs) / r⁴ ≠ 0`.
-/

open Real Filter Topology

namespace QuantumGravity.Schwarzschild

/-- A spacetime point in Schwarzschild coordinates `(t, r, θ, φ)`. -/
abbrev Pt := Fin 4 → ℝ

/-- Coordinate partial derivative `∂_i f` at `x`. -/
noncomputable def pd (i : Fin 4) (f : Pt → ℝ) (x : Pt) : ℝ :=
  deriv (fun s => f (Function.update x i s)) (x i)

/-- A function of `(r, θ)` only has `t`- and `φ`-derivatives zero. -/
lemma pd_rθ (F : ℝ → ℝ → ℝ) (i : Fin 4) (x : Pt) :
    pd i (fun y => F (y 1) (y 2)) x =
      if i = 1 then deriv (fun r => F r (x 2)) (x 1)
      else if i = 2 then deriv (fun θ => F (x 1) θ) (x 2) else 0 := by
  unfold pd
  fin_cases i <;> simp

variable (rs : ℝ)

/-! ## Metric and derivative tables -/

/-- Diagonal metric components `g_μμ`. -/
noncomputable def gd (r θ : ℝ) : Fin 4 → ℝ :=
  ![1 - rs / r, -(r / (r - rs)), -r ^ 2, -(r ^ 2 * sin θ ^ 2)]

/-- `∂_r g_μμ`. -/
noncomputable def gdr (r θ : ℝ) : Fin 4 → ℝ :=
  ![rs / r ^ 2, rs / (r - rs) ^ 2, -(2 * r), -(2 * r * sin θ ^ 2)]

/-- `∂_θ g_μμ`. -/
noncomputable def gdθ (r θ : ℝ) : Fin 4 → ℝ :=
  ![0, 0, 0, -(2 * r ^ 2 * sin θ * cos θ)]

/-- `∂_r ∂_r g_μμ`. -/
noncomputable def gdrr (r θ : ℝ) : Fin 4 → ℝ :=
  ![-(2 * rs / r ^ 3), -(2 * rs / (r - rs) ^ 3), -2, -(2 * sin θ ^ 2)]

/-- `∂_r ∂_θ g_μμ`. -/
noncomputable def gdrθ (r θ : ℝ) : Fin 4 → ℝ :=
  ![0, 0, 0, -(4 * r * sin θ * cos θ)]

/-- `∂_θ ∂_θ g_μμ`. -/
noncomputable def gdθθ (r θ : ℝ) : Fin 4 → ℝ :=
  ![0, 0, 0, -(2 * r ^ 2 * (cos θ ^ 2 - sin θ ^ 2))]

variable {rs}

/-- Closing tactic for the `convert`-generated side goals of the derivative tables. -/
macro "close_deriv" : tactic =>
  `(tactic| first
    | rfl
    | (funext y; ring1)
    | (funext y; simp only [id, Pi.neg_apply, Pi.mul_apply, Pi.pow_apply, Pi.sub_apply]; ring1)
    | (funext y; simp [div_eq_mul_inv]; done)
    | ring1
    | (simp only [id, Pi.pow_apply, Pi.sub_apply]; field_simp; done)
    | (simp only [id, Pi.pow_apply, Pi.sub_apply]; field_simp; ring1)
    | (field_simp; ring1)
    | (simp; done))

lemma hasDerivAt_gd_r (θ : ℝ) {r : ℝ} (h0 : r ≠ 0) (h1 : r - rs ≠ 0) (μ : Fin 4) :
    HasDerivAt (fun r => gd rs r θ μ) (gdr rs r θ μ) r := by
  fin_cases μ <;> simp only [gd, gdr, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Fin.isValue,
    Matrix.cons_val]
  · convert ((hasDerivAt_id' r).inv h0).const_mul rs |>.const_sub 1 using 1 <;> close_deriv
  · convert ((hasDerivAt_id' r).div ((hasDerivAt_id' r).sub_const rs) h1).neg using 1 <;>
      close_deriv
  · convert ((hasDerivAt_pow 2 r).neg) using 1 <;> close_deriv
  · convert ((hasDerivAt_pow 2 r).mul_const (sin θ ^ 2)).neg using 1 <;> close_deriv

lemma hasDerivAt_gd_θ (r θ : ℝ) (μ : Fin 4) :
    HasDerivAt (fun θ => gd rs r θ μ) (gdθ r θ μ) θ := by
  fin_cases μ <;> simp only [gd, gdθ, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Fin.isValue,
    Matrix.cons_val]
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_const _ _
  · convert (((hasDerivAt_sin θ).pow 2).const_mul (r ^ 2)).neg using 1 <;> close_deriv

lemma hasDerivAt_gdr_r (θ : ℝ) {r : ℝ} (h0 : r ≠ 0) (h1 : r - rs ≠ 0) (μ : Fin 4) :
    HasDerivAt (fun r => gdr rs r θ μ) (gdrr rs r θ μ) r := by
  fin_cases μ <;> simp only [gdr, gdrr, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Fin.isValue,
    Matrix.cons_val]
  · convert ((hasDerivAt_pow 2 r).inv (pow_ne_zero 2 h0)).const_mul rs using 1 <;> close_deriv
  · convert (((hasDerivAt_id' r).sub_const rs).pow 2 |>.inv (pow_ne_zero 2 h1)).const_mul rs
      using 1 <;> close_deriv
  · convert ((hasDerivAt_id' r).const_mul 2).neg using 1 <;> close_deriv
  · convert ((hasDerivAt_id' r).const_mul 2 |>.mul_const (sin θ ^ 2)).neg using 1 <;> close_deriv

lemma hasDerivAt_gdθ_r (θ r : ℝ) (μ : Fin 4) :
    HasDerivAt (fun r => gdθ r θ μ) (gdrθ r θ μ) r := by
  fin_cases μ <;> simp only [gdθ, gdrθ, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Fin.isValue,
    Matrix.cons_val]
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_const _ _
  · convert ((((hasDerivAt_pow 2 r).const_mul 2).mul_const (sin θ)).mul_const (cos θ)).neg
      using 1 <;> close_deriv

lemma hasDerivAt_gdr_θ (r θ : ℝ) (μ : Fin 4) :
    HasDerivAt (fun θ => gdr rs r θ μ) (gdrθ r θ μ) θ := by
  fin_cases μ <;> simp only [gdr, gdrθ, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Fin.isValue,
    Matrix.cons_val]
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_const _ _
  · convert (((hasDerivAt_sin θ).pow 2).const_mul (2 * r)).neg using 1 <;> close_deriv

lemma hasDerivAt_gdθ_θ (r θ : ℝ) (μ : Fin 4) :
    HasDerivAt (fun θ => gdθ r θ μ) (gdθθ r θ μ) θ := by
  fin_cases μ <;> simp only [gdθ, gdθθ, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Fin.isValue,
    Matrix.cons_val]
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_const _ _
  · convert (((hasDerivAt_sin θ).mul (hasDerivAt_cos θ)).const_mul (2 * r ^ 2)).neg using 1 <;>
      close_deriv

/-! ## Metric, inverse metric and Christoffel symbols -/

variable (rs) in
/-- Covariant metric components `g_μν(r, θ)` (diagonal). -/
noncomputable def gm (μ ν : Fin 4) (r θ : ℝ) : ℝ := if μ = ν then gd rs r θ μ else 0

variable (rs) in
/-- Inverse metric components `g^μν(r, θ)` (diagonal). -/
noncomputable def gim (μ ν : Fin 4) (r θ : ℝ) : ℝ := if μ = ν then (gd rs r θ μ)⁻¹ else 0

variable (rs) in
/-- Levi-Civita Christoffel symbols `Γ^k_ij` at a spacetime point (Physlib's formula). -/
noncomputable def christoffel (x : Pt) (k i j : Fin 4) : ℝ :=
  1 / 2 * ∑ l, gim rs k l (x 1) (x 2) *
    (pd i (fun y => gm rs j l (y 1) (y 2)) x + pd j (fun y => gm rs i l (y 1) (y 2)) x
      - pd l (fun y => gm rs i j (y 1) (y 2)) x)

variable (rs) in
/-- `∂_i g_jl` as a function of `(r, θ)`, with derivatives still unevaluated. -/
noncomputable def Dd (i j l : Fin 4) (r θ : ℝ) : ℝ :=
  if i = 1 then deriv (fun r' => gm rs j l r' θ) r
  else if i = 2 then deriv (fun θ' => gm rs j l r θ') θ else 0

variable (rs) in
/-- Christoffel symbols as a function of `(r, θ)`. -/
noncomputable def Γf (k i j : Fin 4) (r θ : ℝ) : ℝ :=
  1 / 2 * ∑ l, gim rs k l r θ * (Dd rs i j l r θ + Dd rs j i l r θ - Dd rs l i j r θ)

lemma christoffel_eq_Γf (x : Pt) (k i j : Fin 4) :
    christoffel rs x k i j = Γf rs k i j (x 1) (x 2) := by
  simp only [christoffel, Γf, Dd]
  congr 1
  refine Finset.sum_congr rfl fun l _ => ?_
  rw [pd_rθ (fun r θ => gm rs j l r θ), pd_rθ (fun r θ => gm rs i l r θ),
    pd_rθ (fun r θ => gm rs i j r θ)]

variable (rs) in
/-- `∂_i g_μμ` from the tables. -/
noncomputable def dgd (i μ : Fin 4) (r θ : ℝ) : ℝ :=
  if i = 1 then gdr rs r θ μ else if i = 2 then gdθ r θ μ else 0

variable (rs) in
/-- `∂_i g_jl` from the tables. -/
noncomputable def Dg (i j l : Fin 4) (r θ : ℝ) : ℝ := if j = l then dgd rs i j r θ else 0

variable (rs) in
/-- Closed-form Christoffel symbols for a diagonal metric. -/
noncomputable def Γc (k i j : Fin 4) (r θ : ℝ) : ℝ :=
  1 / 2 * (gd rs r θ k)⁻¹ * (Dg rs i j k r θ + Dg rs j i k r θ - Dg rs k i j r θ)

lemma Dd_eq_Dg {r : ℝ} (θ : ℝ) (h0 : r ≠ 0) (h1 : r - rs ≠ 0) (i j l : Fin 4) :
    Dd rs i j l r θ = Dg rs i j l r θ := by
  unfold Dd Dg dgd gm
  by_cases hjl : j = l
  · subst hjl
    simp only [ite_true]
    split_ifs
    · exact (hasDerivAt_gd_r θ h0 h1 j).deriv
    · exact (hasDerivAt_gd_θ r θ j).deriv
    · rfl
  · simp [hjl]

lemma Γf_eq_Γc {r : ℝ} (θ : ℝ) (h0 : r ≠ 0) (h1 : r - rs ≠ 0) (k i j : Fin 4) :
    Γf rs k i j r θ = Γc rs k i j r θ := by
  simp only [Γf, Γc, Dd_eq_Dg θ h0 h1, gim, ite_mul, zero_mul, Finset.sum_ite_eq,
    Finset.mem_univ, ite_true]
  ring

/-! ## Derivatives of the closed-form Christoffel symbols -/

variable (rs) in
/-- `∂_r ∂_i g_μμ`. -/
noncomputable def ddr (i μ : Fin 4) (r θ : ℝ) : ℝ :=
  if i = 1 then gdrr rs r θ μ else if i = 2 then gdrθ r θ μ else 0

/-- `∂_θ ∂_i g_μμ`. -/
noncomputable def ddθ (i μ : Fin 4) (r θ : ℝ) : ℝ :=
  if i = 1 then gdrθ r θ μ else if i = 2 then gdθθ r θ μ else 0

variable (rs) in
noncomputable def DgR (i j l : Fin 4) (r θ : ℝ) : ℝ := if j = l then ddr rs i j r θ else 0

noncomputable def DgT (i j l : Fin 4) (r θ : ℝ) : ℝ := if j = l then ddθ i j r θ else 0

variable (rs) in
/-- `∂_r Γ^k_ij` (closed form). -/
noncomputable def Γc_r (k i j : Fin 4) (r θ : ℝ) : ℝ :=
  1 / 2 * (-(gdr rs r θ k) / (gd rs r θ k) ^ 2) *
      (Dg rs i j k r θ + Dg rs j i k r θ - Dg rs k i j r θ)
    + 1 / 2 * (gd rs r θ k)⁻¹ * (DgR rs i j k r θ + DgR rs j i k r θ - DgR rs k i j r θ)

variable (rs) in
/-- `∂_θ Γ^k_ij` (closed form). -/
noncomputable def Γc_θ (k i j : Fin 4) (r θ : ℝ) : ℝ :=
  1 / 2 * (-(gdθ r θ k) / (gd rs r θ k) ^ 2) *
      (Dg rs i j k r θ + Dg rs j i k r θ - Dg rs k i j r θ)
    + 1 / 2 * (gd rs r θ k)⁻¹ * (DgT i j k r θ + DgT j i k r θ - DgT k i j r θ)

lemma gd_ne_zero {r θ : ℝ} (h0 : r ≠ 0) (h1 : r - rs ≠ 0) (hs : sin θ ≠ 0) (k : Fin 4) :
    gd rs r θ k ≠ 0 := by
  fin_cases k <;> simp only [gd, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Fin.isValue,
    Matrix.cons_val]
  · intro h
    apply h1
    field_simp at h
    linarith
  · simp [h0, h1]
  · simp [h0]
  · simp [h0, hs]

lemma hasDerivAt_Dg_r (θ : ℝ) {r : ℝ} (h0 : r ≠ 0) (h1 : r - rs ≠ 0) (i j l : Fin 4) :
    HasDerivAt (fun r => Dg rs i j l r θ) (DgR rs i j l r θ) r := by
  unfold Dg DgR dgd ddr
  split_ifs
  · exact hasDerivAt_gdr_r θ h0 h1 j
  · exact hasDerivAt_gdθ_r θ r j
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_const _ _

lemma hasDerivAt_Dg_θ (r θ : ℝ) (i j l : Fin 4) :
    HasDerivAt (fun θ => Dg rs i j l r θ) (DgT i j l r θ) θ := by
  unfold Dg DgT dgd ddθ
  split_ifs
  · exact hasDerivAt_gdr_θ r θ j
  · exact hasDerivAt_gdθ_θ r θ j
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_const _ _

lemma hasDerivAt_Γc_r {r θ : ℝ} (h0 : r ≠ 0) (h1 : r - rs ≠ 0) (hs : sin θ ≠ 0)
    (k i j : Fin 4) :
    HasDerivAt (fun r => Γc rs k i j r θ) (Γc_r rs k i j r θ) r := by
  have hS := ((hasDerivAt_Dg_r θ h0 h1 i j k).add (hasDerivAt_Dg_r θ h0 h1 j i k)).sub
    (hasDerivAt_Dg_r θ h0 h1 k i j)
  have hI := ((hasDerivAt_gd_r θ h0 h1 k).inv (gd_ne_zero h0 h1 hs k)).const_mul (1 / 2)
  exact hI.mul hS

lemma hasDerivAt_Γc_θ {r θ : ℝ} (h0 : r ≠ 0) (h1 : r - rs ≠ 0) (hs : sin θ ≠ 0)
    (k i j : Fin 4) :
    HasDerivAt (fun θ => Γc rs k i j r θ) (Γc_θ rs k i j r θ) θ := by
  have hS := ((hasDerivAt_Dg_θ (rs := rs) r θ i j k).add (hasDerivAt_Dg_θ (rs := rs) r θ j i k)).sub
    (hasDerivAt_Dg_θ (rs := rs) r θ k i j)
  have hI := ((hasDerivAt_gd_θ (rs := rs) r θ k).inv (gd_ne_zero h0 h1 hs k)).const_mul (1 / 2)
  exact hI.mul hS

/-! ## Curvature -/

variable (rs) in
/-- Mixed Riemann tensor `R^ρ_σμν` (Physlib's `riemannComp`). -/
noncomputable def riemann (x : Pt) (ρ σ μ ν : Fin 4) : ℝ :=
  pd μ (fun y => christoffel rs y ρ ν σ) x - pd ν (fun y => christoffel rs y ρ μ σ) x
    + ∑ l, (christoffel rs x ρ μ l * christoffel rs x l ν σ
      - christoffel rs x ρ ν l * christoffel rs x l μ σ)

variable (rs) in
/-- Ricci tensor `R_σν = R^ρ_σρν`. -/
noncomputable def ricci (x : Pt) (σ ν : Fin 4) : ℝ := ∑ ρ, riemann rs x ρ σ ρ ν

variable (rs) in
/-- `∂_i Γ^k_ab` in closed form. -/
noncomputable def pdΓ (i k a b : Fin 4) (r θ : ℝ) : ℝ :=
  if i = 1 then Γc_r rs k a b r θ else if i = 2 then Γc_θ rs k a b r θ else 0

/-- The exterior region `r > rs`, `0 < θ < π`. -/
structure Exterior (rs : ℝ) (x : Pt) : Prop where
  rs_pos : 0 < rs
  r_gt : rs < x 1
  θ_pos : 0 < x 2
  θ_lt : x 2 < π

lemma Exterior.r_ne {x : Pt} (hx : Exterior rs x) : x 1 ≠ 0 := by
  exact (hx.rs_pos.trans hx.r_gt).ne'

lemma Exterior.r_sub_ne {x : Pt} (hx : Exterior rs x) : x 1 - rs ≠ 0 :=
  sub_ne_zero.mpr hx.r_gt.ne'

lemma Exterior.sin_ne {x : Pt} (hx : Exterior rs x) : sin (x 2) ≠ 0 :=
  (sin_pos_of_pos_of_lt_pi hx.θ_pos hx.θ_lt).ne'

lemma christoffel_eq_Γc {x : Pt} (hx : Exterior rs x) (k i j : Fin 4) :
    christoffel rs x k i j = Γc rs k i j (x 1) (x 2) := by
  rw [christoffel_eq_Γf, Γf_eq_Γc _ hx.r_ne hx.r_sub_ne]

lemma pd_christoffel {x : Pt} (hx : Exterior rs x) (i k a b : Fin 4) :
    pd i (fun y => christoffel rs y k a b) x = pdΓ rs i k a b (x 1) (x 2) := by
  have hf : (fun y => christoffel rs y k a b) = fun y => Γf rs k a b (y 1) (y 2) :=
    funext fun y => christoffel_eq_Γf y k a b
  rw [hf, pd_rθ (fun r θ => Γf rs k a b r θ)]
  unfold pdΓ
  split_ifs
  · have hev : (fun r => Γf rs k a b r (x 2)) =ᶠ[𝓝 (x 1)] fun r => Γc rs k a b r (x 2) := by
      filter_upwards [eventually_ne_nhds hx.r_ne, eventually_ne_nhds hx.r_gt.ne'] with r h0 h1
      exact Γf_eq_Γc _ h0 (sub_ne_zero.mpr h1) k a b
    rw [hev.deriv_eq]
    exact (hasDerivAt_Γc_r hx.r_ne hx.r_sub_ne hx.sin_ne k a b).deriv
  · have hf2 : (fun θ => Γf rs k a b (x 1) θ) = fun θ => Γc rs k a b (x 1) θ :=
      funext fun θ => Γf_eq_Γc θ hx.r_ne hx.r_sub_ne k a b
    rw [hf2]
    exact (hasDerivAt_Γc_θ hx.r_ne hx.r_sub_ne hx.sin_ne k a b).deriv
  · rfl

variable (rs) in
/-- Riemann tensor in closed form as a function of `(r, θ)`. -/
noncomputable def Rc (ρ σ μ ν : Fin 4) (r θ : ℝ) : ℝ :=
  pdΓ rs μ ρ ν σ r θ - pdΓ rs ν ρ μ σ r θ
    + ∑ l, (Γc rs ρ μ l r θ * Γc rs l ν σ r θ - Γc rs ρ ν l r θ * Γc rs l μ σ r θ)

lemma riemann_eq_Rc {x : Pt} (hx : Exterior rs x) (ρ σ μ ν : Fin 4) :
    riemann rs x ρ σ μ ν = Rc rs ρ σ μ ν (x 1) (x 2) := by
  simp only [riemann, Rc, pd_christoffel hx, christoffel_eq_Γc hx]

/-! ## Main results -/

/-- **Non-vacuity check.** `R^r_{trt} = -rs (r - rs) / r⁴`, which is nonzero outside the
horizon: the partial derivatives in this file are not silently zero. -/
theorem riemann_r_trt {x : Pt} (hx : Exterior rs x) :
    riemann rs x 1 0 1 0 = -(rs * (x 1 - rs)) / (x 1) ^ 4 := by
  rw [riemann_eq_Rc hx]
  have h0 := hx.r_ne
  have h1 := hx.r_sub_ne
  simp [Rc, pdΓ, Γc_r, Γc_θ, Γc, Dg, DgR, DgT, dgd, ddr, ddθ, gd, gdr, gdθ, gdrr, gdrθ, gdθθ,
    Fin.sum_univ_four]
  field_simp
  ring

theorem riemann_r_trt_ne_zero {x : Pt} (hx : Exterior rs x) : riemann rs x 1 0 1 0 ≠ 0 := by
  rw [riemann_r_trt hx]
  have := hx.rs_pos
  have : 0 < x 1 - rs := sub_pos.mpr hx.r_gt
  have : 0 < x 1 := hx.rs_pos.trans hx.r_gt
  apply div_ne_zero _ (by positivity)
  apply neg_ne_zero.mpr
  positivity

/-- **Schwarzschild is a vacuum solution.** Every component of the Ricci tensor vanishes in the
exterior region `r > rs > 0`, `0 < θ < π`. -/
theorem ricci_eq_zero {x : Pt} (hx : Exterior rs x) (σ ν : Fin 4) : ricci rs x σ ν = 0 := by
  simp only [ricci, riemann_eq_Rc hx]
  have h0 := hx.r_ne
  have h1 := hx.r_sub_ne
  have hs := hx.sin_ne
  generalize x 1 = r at h0 h1
  generalize x 2 = θ at hs
  fin_cases σ <;> fin_cases ν <;>
    simp [Rc, pdΓ, Γc_r, Γc_θ, Γc, Dg, DgR, DgT, dgd, ddr, ddθ, gd, gdr, gdθ, gdrr, gdrθ,
      gdθθ, Fin.sum_univ_four] <;>
    field_simp <;>
    ring1

/-- The exterior hypothesis is satisfiable (`rs = 1`, `r = 2`, `θ = 1`), so `ricci_eq_zero` is
not vacuous. -/
example : Exterior 1 ![0, 2, 1, 0] where
  rs_pos := by norm_num
  r_gt := by norm_num
  θ_pos := by norm_num
  θ_lt := by norm_num; linarith [Real.pi_gt_three]

end QuantumGravity.Schwarzschild
