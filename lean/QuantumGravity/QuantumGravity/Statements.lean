import QuantumGravity.Schwarzschild

set_option linter.style.header false

/-!
# Necessary conditions for a quantum theory of gravity (test harness)

Lean predicates for the requirements in `research/09-precise-qg-statement.md` that can be
stated today:

* **R2** (vacuum case): the classical limit is Ricci-flat (`IsRicciFlatOn`).
* **R4**: the low-energy quantum correction to Newton's potential matches the effective field
  theory result (`MatchesEFTCorrection`).
* **R5**: black-hole entropy is exactly one quarter of the horizon area (`SatisfiesBHEntropy`).

Each predicate comes with **two-sided sanity checks**: a correct example passes and a wrong one
fails, so the predicates are not vacuous.

**This file does not state "quantum gravity is solved".** These are necessary conditions only.
Bundling them with free fields into one `Prop` would be trivially satisfiable (plug in the
known answers without building any quantum theory), so no such bundle is defined. Units:
`G = ħ = c = k_B = 1`.
-/

open Real Filter Topology

namespace QuantumGravity.Statements

open QuantumGravity.Schwarzschild (Pt Exterior)

/-! ## R2: classical limit satisfies the vacuum Einstein equations -/

/-- A Ricci tensor field (in coordinate components) vanishes on a region `U`. -/
def IsRicciFlatOn (Ric : Pt → Fin 4 → Fin 4 → ℝ) (U : Set Pt) : Prop :=
  ∀ x ∈ U, ∀ σ ν, Ric x σ ν = 0

/-- Passes: the Ricci tensor derived from the Schwarzschild metric is zero on the exterior. -/
theorem schwarzschild_isRicciFlatOn (rs : ℝ) :
    IsRicciFlatOn (Schwarzschild.ricci rs) {x | Exterior rs x} :=
  fun _ hx σ ν => Schwarzschild.ricci_eq_zero hx σ ν

/-- Fails: a Ricci tensor that is not zero is rejected on any nonempty region. -/
theorem not_isRicciFlatOn_const_one {U : Set Pt} (hU : U.Nonempty) :
    ¬ IsRicciFlatOn (fun _ _ _ => 1) U := by
  intro h
  obtain ⟨x, hx⟩ := hU
  exact one_ne_zero (h x hx 0 0)

/-! ## R4: universal low-energy quantum correction -/

/-- In `V(r) = -(G m₁ m₂ / r) [1 + a G(m₁+m₂)/r + b G ħ / r²]` (c = 1), the coefficients must be
`a = 3`, `b = 41/(10π)` (Bjerrum-Bohr, Donoghue & Holstein 2003). The potential depends on its
definition; the invariant content is the non-analytic part of the scattering amplitude. This
predicate checks the standard-convention coefficients only. -/
def MatchesEFTCorrection (a b : ℝ) : Prop :=
  a = 3 ∧ b = 41 / (10 * π)

/-- Passes: the corrected 2003 coefficients. -/
theorem bdh2003_matches : MatchesEFTCorrection 3 (41 / (10 * π)) := ⟨rfl, rfl⟩

/-- Fails: Donoghue's original 1994 coefficients `(-1, -127/(30π²))`, later corrected. -/
theorem donoghue1994_fails : ¬ MatchesEFTCorrection (-1) (-(127 / (30 * π ^ 2))) := by
  rintro ⟨h, -⟩
  norm_num at h

/-! ## R5: Bekenstein–Hawking entropy -/

/-- Horizon area of a Schwarzschild black hole of mass `M`: `A = 4π (2M)² = 16π M²`. -/
noncomputable def horizonArea (M : ℝ) : ℝ := 16 * π * M ^ 2

/-- A microstate count `S(M) = ln N(M)` satisfies `S(M) / (A(M)/4) → 1` as `M → ∞`. -/
def SatisfiesBHEntropy (S : ℝ → ℝ) : Prop :=
  Tendsto (fun M => S M / (horizonArea M / 4)) atTop (𝓝 1)

lemma horizonArea_pos {M : ℝ} (hM : 0 < M) : 0 < horizonArea M := by
  unfold horizonArea
  positivity

/-- Passes: `S = A/4`. -/
theorem entropy_quarter_area : SatisfiesBHEntropy (fun M => horizonArea M / 4) := by
  apply tendsto_const_nhds.congr'
  filter_upwards [eventually_gt_atTop 0] with M hM
  have : horizonArea M / 4 ≠ 0 := by have := horizonArea_pos hM; positivity
  exact (div_self this).symm

/-- Fails: `S = A/2` (the wrong coefficient). -/
theorem entropy_half_area_fails : ¬ SatisfiesBHEntropy (fun M => horizonArea M / 2) := by
  intro h
  have h2 : Tendsto (fun M => horizonArea M / 2 / (horizonArea M / 4)) atTop (𝓝 2) := by
    apply tendsto_const_nhds.congr'
    filter_upwards [eventually_gt_atTop 0] with M hM
    have := (horizonArea_pos hM).ne'
    field_simp
    norm_num
  have := tendsto_nhds_unique h h2
  norm_num at this

end QuantumGravity.Statements
