import Mathlib

/-!
# Slit-plane stability criterion for 4D GCB operators (step 17, research/15)

Pointwise part of the criterion. On the upper cut edge, if every value `g` of the spectrum
satisfies `g.re < 0 ∨ g.im < 0`, then `arg g` never lies in `[0, π/2]`. Hence the continuous
argument along the cut stays inside one branch of `ℂ` slit along the closed first quadrant,
and the total phase change `Θ` equals the no-winding value (so `N = Θ/π − 1 = 0`).

ASSUMED, not proved here: (i) the cut formula `N = Θ/π − 1` (research/12); (ii) the topological
step "a path avoiding a closed sector has a continuous-arg change equal to the difference of
its endpoint args on that branch". Only the pointwise sector-avoidance below is proved.
-/

namespace QuantumGravity.SlitCriterion

open Complex Real

/-- The quadrant condition excludes the closed first quadrant. -/
theorem not_first_quadrant {g : ℂ} (h : g.re < 0 ∨ g.im < 0) : ¬ (0 ≤ g.re ∧ 0 ≤ g.im) := by
  rintro ⟨hr, hi⟩
  rcases h with h | h <;> linarith

/-- Under the quadrant condition, `arg g ∉ [0, π/2]`. -/
theorem arg_not_mem (g : ℂ) (h : g.re < 0 ∨ g.im < 0) : ¬ (0 ≤ arg g ∧ arg g ≤ π / 2) := by
  rintro ⟨h0, h1⟩
  rw [Complex.arg_nonneg_iff] at h0
  rw [Complex.arg_le_pi_div_two_iff] at h1
  rcases h1 with h1 | h1
  · exact not_first_quadrant h ⟨h1, h0⟩
  · linarith

end QuantumGravity.SlitCriterion
