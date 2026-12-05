import Mathlib

set_option linter.style.header false

/-!
# Sanity checks: small, fully proved facts about the Schwarzschild metric

These verify that Lean + Mathlib work end to end. They are not new physics.
`rs` is the Schwarzschild radius 2GM/c², `r` the areal radius.
-/

namespace QuantumGravity

/-- The time-time metric factor `1 - rs/r` of the Schwarzschild metric. -/
noncomputable def schwarzschildFactor (rs r : ℝ) : ℝ := 1 - rs / r

/-- The metric factor vanishes exactly at the horizon `r = rs`. -/
theorem schwarzschildFactor_eq_zero_iff {rs r : ℝ} (hr : r ≠ 0) :
    schwarzschildFactor rs r = 0 ↔ r = rs := by
  unfold schwarzschildFactor
  rw [sub_eq_zero, eq_comm, div_eq_one_iff_eq hr, eq_comm]

/-- Outside the horizon the factor is positive (time-like Killing vector). -/
theorem schwarzschildFactor_pos {rs r : ℝ} (hrs : 0 < rs) (h : rs < r) :
    0 < schwarzschildFactor rs r := by
  unfold schwarzschildFactor
  have hr : 0 < r := hrs.trans h
  rw [sub_pos, div_lt_one hr]
  exact h

/-- Closed-form Kretschmann scalar `12 rs² / r⁶` of the Schwarzschild metric. It is derived from the
metric on the exterior `r > rs` in `Kretschmann.lean` (`kretschmann_eq_basic`). -/
noncomputable def kretschmann (rs r : ℝ) : ℝ := 12 * rs ^ 2 / r ^ 6

/-- The curvature invariant is finite and positive at the horizon: `r = rs` is not
a curvature singularity. -/
theorem kretschmann_at_horizon {rs : ℝ} (hrs : 0 < rs) :
    kretschmann rs rs = 12 / rs ^ 4 := by
  unfold kretschmann
  field_simp

/-- The curvature invariant is unbounded as `r → 0⁺`: a genuine singularity. -/
theorem kretschmann_unbounded {rs : ℝ} (hrs : 0 < rs) :
    Filter.Tendsto (kretschmann rs) (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop := by
  unfold kretschmann
  have hc : 0 < 12 * rs ^ 2 := by positivity
  have h6 : Filter.Tendsto (fun r : ℝ => r ^ 6) (nhdsWithin 0 (Set.Ioi 0))
      (nhdsWithin 0 (Set.Ioi 0)) := by
    apply tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within
    · have := ((continuous_pow 6).tendsto (0:ℝ))
      simpa using tendsto_nhdsWithin_of_tendsto_nhds this
    · filter_upwards [self_mem_nhdsWithin] with r hr
      exact pow_pos (Set.mem_Ioi.mp hr) 6
  simpa [div_eq_mul_inv] using
    (tendsto_inv_nhdsGT_zero.comp h6).const_mul_atTop hc

end QuantumGravity
