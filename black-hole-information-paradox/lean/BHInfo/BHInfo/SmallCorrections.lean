import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-!
# Exact (all-ε) form of Mathur's small-corrections step bound

Setting: Mathur, arXiv:0909.1038, section around eqs. (cond1)–(lemma1). The new pair is
`Ψ = Λ¹ ⊗ S¹ + Λ² ⊗ S²` with `S¹, S² = (|00⟩ ± |11⟩)/√2` and `‖Λ¹‖² + ‖Λ²‖² = 1`.
Write `b = ‖Λ²‖²` and `z = ⟨Λ¹|Λ²⟩`, so `|z|² ≤ b(1-b)` by Cauchy–Schwarz.

These quantum-information facts are NOT proved here. They are the stated hypotheses:
* `S(p) = binEntropy (lamMinus b |z|)`: the pair's reduced state is the 2×2 Gram matrix of the
  `Λⁱ`, with trace 1 and determinant `b(1-b) - |z|²`.
* `S(c) = binEntropy (1/2 + Re z)`: tracing out `b_{n+1}` gives `I/2 + Re z · σ_z`.
* Strong subadditivity in the form `S(B b') + S(b' c') ≥ S(B) + S(c')`.

Proved here, as pure real analysis: the step entropy increase is strictly positive whenever
`b < 1/2`. Mathur's bound `ln 2 - 2ε` is only positive for `ε < ln 2 / 2`.
-/

open Real

namespace BHInfo

/-- Smaller eigenvalue of a 2×2 density matrix with determinant `b(1-b) - r²`. -/
noncomputable def lamMinus (b r : ℝ) : ℝ := (1 - √(1 - 4 * (b * (1 - b) - r ^ 2))) / 2

lemma one_sub_four_det (b r : ℝ) :
    1 - 4 * (b * (1 - b) - r ^ 2) = (1 - 2 * b) ^ 2 + (2 * r) ^ 2 := by ring

lemma lamMinus_nonneg {b r : ℝ} (hr : r ^ 2 ≤ b * (1 - b)) : 0 ≤ lamMinus b r := by
  unfold lamMinus
  have h1 : 1 - 4 * (b * (1 - b) - r ^ 2) ≤ 1 := by nlinarith
  have : √(1 - 4 * (b * (1 - b) - r ^ 2)) ≤ 1 := by
    rw [Real.sqrt_le_one]; exact h1
  linarith

lemma r_le_half {b r : ℝ} (hr0 : 0 ≤ r) (hr : r ^ 2 ≤ b * (1 - b)) : r ≤ 1 / 2 := by
  nlinarith [sq_nonneg (b - 1 / 2)]

/-- Key inequality: `λ₋ < 1/2 - r` exactly when `b ≠ 1/2`. -/
lemma lamMinus_lt {b r : ℝ} (hb : b ≠ 1 / 2) (hr0 : 0 ≤ r) :
    lamMinus b r < 1 / 2 - r := by
  unfold lamMinus
  rw [one_sub_four_det]
  have hpos : 0 < (1 - 2 * b) ^ 2 := by
    have : 1 - 2 * b ≠ 0 := by intro h; apply hb; linarith
    positivity
  have : 2 * r < √((1 - 2 * b) ^ 2 + (2 * r) ^ 2) := by
    rw [Real.lt_sqrt (by linarith)]
    linarith
  linarith

/-- Pair entropy is strictly below the `c`-entropy lower bound when `b < 1/2`. -/
theorem pair_entropy_lt {b r : ℝ} (hb : b < 1 / 2) (hr0 : 0 ≤ r)
    (hr : r ^ 2 ≤ b * (1 - b)) :
    binEntropy (lamMinus b r) < binEntropy (1 / 2 + r) := by
  have hhalf : r ≤ 1 / 2 := r_le_half hr0 hr
  have e : binEntropy (1 / 2 + r) = binEntropy (1 / 2 - r) := by
    rw [← binEntropy_one_sub]; ring_nf
  rw [e]
  apply binEntropy_strictMonoOn
  · exact ⟨lamMinus_nonneg hr, by linarith [lamMinus_lt (ne_of_lt hb) hr0]⟩
  · have h2 : (2:ℝ)⁻¹ = 1 / 2 := by norm_num
    exact ⟨by linarith, by rw [h2]; linarith⟩
  · exact lamMinus_lt (ne_of_lt hb) hr0

/-- `h(1/2 + x) ≥ h(1/2 + r)` when `|x| ≤ r ≤ 1/2`. -/
lemma binEntropy_half_add_ge {x r : ℝ} (hx : |x| ≤ r) (hr : r ≤ 1 / 2) :
    binEntropy (1 / 2 + r) ≤ binEntropy (1 / 2 + x) := by
  have sym : ∀ y : ℝ, binEntropy (1 / 2 + y) = binEntropy (1 / 2 - |y|) := by
    intro y
    rcases abs_cases y with ⟨h, -⟩ | ⟨h, -⟩
    · rw [h, ← binEntropy_one_sub]; ring_nf
    · rw [h]; ring_nf
  rw [sym x, sym r, abs_of_nonneg ((abs_nonneg x).trans hx)]
  apply binEntropy_strictMonoOn.monotoneOn
  · have h2 : (2:ℝ)⁻¹ = 1 / 2 := by norm_num
    exact ⟨by linarith, by rw [h2]; linarith [abs_nonneg x]⟩
  · have h2 : (2:ℝ)⁻¹ = 1 / 2 := by norm_num
    exact ⟨by linarith [abs_nonneg x], by rw [h2]; linarith [abs_nonneg x]⟩
  · linarith

/-- **Exact small-corrections step theorem.**
Hypotheses (QI facts, assumed): `Sp`, `Sc` are given by the formulas above for some `b`, a `z`
with `|z| = r` and `Re z = x`, `|x| ≤ r`, `r² ≤ b(1-b)`. Strong subadditivity:
`Snew + Sp ≥ Sold + Sc`, where `Snew = S({b}, b_{n+1})` and `Sold = S({b})`.
Conclusion: the radiation entropy strictly increases, `Snew > Sold`, whenever `‖Λ²‖² = b < 1/2`. -/
theorem entropy_increases {b r x Sp Sc Sold Snew : ℝ}
    (hb : b < 1 / 2) (hr0 : 0 ≤ r) (hr : r ^ 2 ≤ b * (1 - b)) (hx : |x| ≤ r)
    (hSp : Sp = binEntropy (lamMinus b r)) (hSc : Sc = binEntropy (1 / 2 + x))
    (ssa : Sold + Sc ≤ Snew + Sp) :
    Sold < Snew := by
  have h1 := pair_entropy_lt hb hr0 hr
  have h2 := binEntropy_half_add_ge hx (r_le_half hr0 hr)
  linarith

/-- Sharpness of the threshold: at `b = 1/2`, `z = 1/2` (that is, `Λ¹ = Λ²`), the pair is the
product state `|00⟩`, so `S(c) = S(p) = 0` and the step bound gives no increase. -/
example : lamMinus (1 / 2) (1 / 2) = 0 ∧ binEntropy (1 / 2 + 1 / 2) = 0 := by
  constructor
  · unfold lamMinus; norm_num
  · norm_num


/-! ## No smallness needed: Mathur's restricted pair model never lets the entropy decrease

In Mathur's set-up the new pair lives in `span{|00⟩, |11⟩}`, so `c_{n+1}` is a z-basis copy of
`b_{n+1}`. Then `ρ_c` is the pinching of `ρ_p`, which gives `S(c) ≥ S(p)`. Strong subadditivity then
gives `ΔS ≥ 0` for *every* `b = ‖Λ²‖² ∈ [0,1]`, with no ε assumption at all. The real-analysis core
is below. -/

lemma lamMinus_le (b r : ℝ) (hr0 : 0 ≤ r) : lamMinus b r ≤ 1 / 2 - r := by
  unfold lamMinus
  rw [one_sub_four_det]
  have : 2 * r ≤ √((1 - 2 * b) ^ 2 + (2 * r) ^ 2) := by
    rw [Real.le_sqrt (by linarith) (by positivity)]
    nlinarith [sq_nonneg (1 - 2 * b)]
  linarith

theorem pair_entropy_le {b r : ℝ} (hr0 : 0 ≤ r) (hr : r ^ 2 ≤ b * (1 - b)) :
    binEntropy (lamMinus b r) ≤ binEntropy (1 / 2 + r) := by
  have hhalf : r ≤ 1 / 2 := r_le_half hr0 hr
  have e : binEntropy (1 / 2 + r) = binEntropy (1 / 2 - r) := by
    rw [← binEntropy_one_sub]; ring_nf
  rw [e]
  have h2 : (2:ℝ)⁻¹ = 1 / 2 := by norm_num
  apply binEntropy_strictMonoOn.monotoneOn
  · exact ⟨lamMinus_nonneg hr, by rw [h2]; linarith [lamMinus_le b r hr0]⟩
  · exact ⟨by linarith, by rw [h2]; linarith⟩
  · exact lamMinus_le b r hr0

/-- **Entropy never decreases in Mathur's two-state pair model**, for any size of correction.
Same QI hypotheses as `entropy_increases`, but with no condition on `b`. -/
theorem entropy_nondecreasing {b r x Sp Sc Sold Snew : ℝ}
    (hr0 : 0 ≤ r) (hr : r ^ 2 ≤ b * (1 - b)) (hx : |x| ≤ r)
    (hSp : Sp = binEntropy (lamMinus b r)) (hSc : Sc = binEntropy (1 / 2 + x))
    (ssa : Sold + Sc ≤ Snew + Sp) :
    Sold ≤ Snew := by
  have h1 := pair_entropy_le hr0 hr
  have h2 := binEntropy_half_add_ge hx (r_le_half hr0 hr)
  linarith

end BHInfo
