import Mathlib

set_option linter.style.header false

/-!
# The L = 5 stable 4D GCB candidate: exact IR admissibility

Context: `research/12`, `research/13`. Operator family of Aslanbeigi–Saravani–Sorkin
(arXiv:1403.1622), `D = 4`, `L = 5`, free coefficients `b₄ = 86`, `b₅ = -30`.

**What Lean checks:** the candidate's coefficients, in exact closed form in `ℚ(√6)`, satisfy the
IR equations `even1` (k = 0, 1, 2), `even3` and `even2` exactly, after the reduction below.

**Assumed, not proved in Lean (standard identities):** the paper's IR equations, whose entries are
`Γ((2n+k+1)/2)/n!`, `Γ(n+3/2) ψ(n+3/2)/n!` and `ψ(n+1)`, reduce to the rational rows used here via
* `Γ(n+½) = √π · c n`, with `c n = C(2n,n)/4ⁿ · n!` (so `Γ(n+½)/n! = √π · c n`);
* `ψ(n+3/2) = -γ - 2 log 2 + 2 Σ_{j=1}^{n+1} 1/(2j-1)`; the `-γ - 2 log 2` part drops out because
  it multiplies the (zero) `k = 2` row;
* `ψ(n+1) = H n - γ`; the `γ` part drops out because `Σ bₙ = 0` (the `k = 1` row);
* the `even3` right-hand side `-64 C^{3/2}/π` with `C = π/24` equals `√π · (-4/3)/√6`.
The certified zero count (Arb, `computations/kaggle/arb-certify/`) is a numerical certificate and is
**not** part of this Lean file.
-/

namespace QuantumGravity.GCBCandidate

/-- `c n = C(2n,n)/4ⁿ`, so `Γ(n+½)/n! = √π · c n`. -/
def c : ℕ → ℚ
  | 0 => 1 | 1 => 1/2 | 2 => 3/8 | 3 => 5/16 | 4 => 35/128 | 5 => 63/256 | _ => 0

/-- `2 c n (n+½) Σ_{j=1}^{n+1} 1/(2j-1)`: the `√π`-reduced `even3` row. -/
def e3 : ℕ → ℚ
  | 0 => 1 | 1 => 2 | 2 => 23/8 | 3 => 11/3 | 4 => 563/128 | 5 => 1627/320 | _ => 0

/-- Harmonic numbers `H n`. -/
def H : ℕ → ℚ
  | 0 => 0 | 1 => 1 | 2 => 3/2 | 3 => 11/6 | 4 => 25/12 | 5 => 137/60 | _ => 0

lemma c_eq (n : ℕ) (hn : n ≤ 5) : c n = (Nat.choose (2*n) n : ℚ) / 4^n := by
  interval_cases n <;> simp [c, Nat.choose] <;> norm_num

lemma H_eq (n : ℕ) (hn : n ≤ 5) : H n = ∑ j ∈ Finset.Icc 1 n, (1 : ℚ) / j := by
  interval_cases n <;> simp [H, Finset.sum_Icc_succ_top] <;> norm_num

lemma e3_eq (n : ℕ) (hn : n ≤ 5) :
    e3 n = 2 * c n * (n + 1/2) * ∑ j ∈ Finset.Icc 1 (n+1), (1 : ℚ) / (2*j - 1) := by
  interval_cases n <;> simp [e3, c, Finset.sum_Icc_succ_top] <;> norm_num

variable (s : ℝ)  -- stands for `1/√6`; the identities below are linear in `s`, valid for every `s`

/-- Candidate coefficients `b₀..b₅` (`s = 1/√6`). -/
noncomputable def b : ℕ → ℝ
  | 0 => -3/64 + 4*s | 1 => -253/64 - 36*s | 2 => 137/4 + 64*s | 3 => -345/4 - 32*s
  | 4 => 86 | 5 => -30 | _ => 0

/-- Candidate `a = -3 Σ bₙ Hₙ` (from `even2` with `C = π/24`). -/
noncomputable def a : ℝ := 7/64 - 4*s

theorem even1_k0 : ∑ n ∈ Finset.range 6, (c n : ℝ) * b s n = 0 := by
  simp [Finset.sum_range_succ, c, b]; ring

theorem even1_k1 : ∑ n ∈ Finset.range 6, b s n = 0 := by
  simp [Finset.sum_range_succ, b]; ring

theorem even1_k2 : ∑ n ∈ Finset.range 6, (c n : ℝ) * (n + 1/2) * b s n = 0 := by
  simp [Finset.sum_range_succ, c, b]; ring

theorem even3 : ∑ n ∈ Finset.range 6, (e3 n : ℝ) * b s n = -4/3 * s := by
  simp [Finset.sum_range_succ, e3, b]; ring

theorem even2 : a s = -3 * ∑ n ∈ Finset.range 6, (H n : ℝ) * b s n := by
  simp [Finset.sum_range_succ, H, b, a]; ring

/-- The original minimal operator (`L = 3`), times `√6`: `b = (4,-36,64,-32)`. -/
def bmin : ℕ → ℚ
  | 0 => 4 | 1 => -36 | 2 => 64 | 3 => -32 | _ => 0

/-- Sanity check: the original minimal operator (`L = 3`, `b = bmin/√6`, `a = -4/√6`)
satisfies the same reduced equations (here `s = 1/√6`). -/
theorem minimal_operator_admissible :
    (∑ n ∈ Finset.range 4, (c n : ℝ) * (bmin n * s) = 0) ∧
    (∑ n ∈ Finset.range 4, (bmin n : ℝ) * s = 0) ∧
    (∑ n ∈ Finset.range 4, (c n : ℝ) * (n + 1/2) * (bmin n * s) = 0) ∧
    (∑ n ∈ Finset.range 4, (e3 n : ℝ) * (bmin n * s) = -4/3 * s) ∧
    (-4 * s = -3 * ∑ n ∈ Finset.range 4, (H n : ℝ) * (bmin n * s)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> simp [Finset.sum_range_succ, c, e3, H, bmin] <;> ring

end QuantumGravity.GCBCandidate
