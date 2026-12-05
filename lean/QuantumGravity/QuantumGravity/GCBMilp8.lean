import Mathlib

set_option linter.style.header false

/-!
# The L = 8 low-coefficient stable 4D GCB point (MILP8r): exact IR admissibility

Context: `research/15`. Free coefficients (exact decimals) `b₄ = -411/40`, `b₅ = -2749/500`,
`b₆ = 411/40`, `b₇ = 9473/1000`, `b₈ = -411/40`; `b₀..b₃` and `a` lie in `ℚ(√6)` (`s = 1/√6`).
This is the MILP optimum (research/15) rounded to 3 decimals.

**What Lean checks:** the reduced IR equations `even1` (k = 0, 1, 2), `even3` and `even2`, exactly.
**Assumed, not proved here:** the same reductions as `GCBCandidate.lean` (Γ, ψ identities and
`C = π/24`). The zero count is an Arb numerical certificate (`computations/kaggle/arb-certify-milp8r/`)
and is not part of this file.
-/

namespace QuantumGravity.GCBMilp8

/-- `c n = C(2n,n)/4ⁿ`. -/
def c : ℕ → ℚ
  | 0 => 1 | 1 => 1/2 | 2 => 3/8 | 3 => 5/16 | 4 => 35/128 | 5 => 63/256 | 6 => 231/1024
  | 7 => 429/2048 | 8 => 6435/32768 | _ => 0

/-- `2 c n (n+½) Σ_{j=1}^{n+1} 1/(2j-1)`. -/
def e3 : ℕ → ℚ
  | 0 => 1 | 1 => 2 | 2 => 23/8 | 3 => 11/3 | 4 => 563/128 | 5 => 1627/320 | 6 => 88069/15360
  | 7 => 1423/224 | 8 => 1593269/229376 | _ => 0

/-- Harmonic numbers. -/
def H : ℕ → ℚ
  | 0 => 0 | 1 => 1 | 2 => 3/2 | 3 => 11/6 | 4 => 25/12 | 5 => 137/60 | 6 => 49/20
  | 7 => 363/140 | 8 => 761/280 | _ => 0

lemma c_eq (n : ℕ) (hn : n ≤ 8) : c n = (Nat.choose (2*n) n : ℚ) / 4^n := by
  interval_cases n <;> simp [c, Nat.choose] <;> norm_num

lemma H_eq (n : ℕ) (hn : n ≤ 8) : H n = ∑ j ∈ Finset.Icc 1 n, (1 : ℚ) / j := by
  interval_cases n <;> simp [H, Finset.sum_Icc_succ_top] <;> norm_num

lemma e3_eq (n : ℕ) (hn : n ≤ 8) :
    e3 n = 2 * c n * (n + 1/2) * ∑ j ∈ Finset.Icc 1 (n+1), (1 : ℚ) / (2*j - 1) := by
  interval_cases n <;> simp [e3, c, Finset.sum_Icc_succ_top] <;> norm_num

variable (s : ℝ)

noncomputable def b : ℕ → ℝ
  | 0 => -52848363/81920000 + 4*s | 1 => 587173887/81920000 - 36*s
  | 2 => -324727167/20480000 + 64*s | 3 => 160084893/10240000 - 32*s
  | 4 => -411/40 | 5 => -2749/500 | 6 => 411/40 | 7 => 9473/1000 | 8 => -411/40 | _ => 0

noncomputable def a : ℝ := 180906931/573440000 - 4*s

theorem even1_k0 : ∑ n ∈ Finset.range 9, (c n : ℝ) * b s n = 0 := by
  simp [Finset.sum_range_succ, c, b]; ring
theorem even1_k1 : ∑ n ∈ Finset.range 9, b s n = 0 := by
  simp [Finset.sum_range_succ, b]; ring
theorem even1_k2 : ∑ n ∈ Finset.range 9, (c n : ℝ) * (n + 1/2) * b s n = 0 := by
  simp [Finset.sum_range_succ, c, b]; ring
theorem even3 : ∑ n ∈ Finset.range 9, (e3 n : ℝ) * b s n = -4/3 * s := by
  simp [Finset.sum_range_succ, e3, b]; ring
theorem even2 : a s = -3 * ∑ n ∈ Finset.range 9, (H n : ℝ) * b s n := by
  simp [Finset.sum_range_succ, H, b, a]; ring

/-- Every coefficient has `|bₙ| ≤ 10.3` at `s = 1/√6` (bounds `0.4082 ≤ s ≤ 0.4083`). -/
theorem coeff_bound (hs0 : 0.4082 ≤ s) (hs1 : s ≤ 0.4083) (n : ℕ) (hn : n ≤ 8) : |b s n| ≤ 10.3 := by
  interval_cases n <;> simp only [b] <;> rw [abs_le] <;> constructor <;> norm_num <;> linarith

end QuantumGravity.GCBMilp8
