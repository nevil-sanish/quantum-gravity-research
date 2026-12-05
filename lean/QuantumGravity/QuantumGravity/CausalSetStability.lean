import Mathlib

set_option linter.style.header false

/-!
# Lemma A: GCB operators with `a > 0` are unstable

Context: `research/12-causal-set-stability-problem.md`. For a generalized causal-set d'Alembertian
(Aslanbeigi–Saravani–Sorkin, arXiv:1403.1622), the spectrum restricted to spacelike momenta is a real
function `g : ℝ → ℝ` on `Z > 0`. By the paper's own criterion, any zero `Z ≠ 0` is an unstable mode.

**What Lean checks here:** the logical step. It is *not* a derivation of the hypotheses.
The hypotheses are facts stated in arXiv:1403.1622, assumed here and not proved in Lean:
* `g` is continuous on `(0, ∞)`, being real-valued for spacelike `Z`;
* `g Z / (-Z) → 1` as `Z → 0⁺` (IR condition `IR_2`);
* `g Z → a` as `Z → ∞` (UV limit).

**Conclusion:** if `a > 0`, then `g` has a zero at some `Z > 0` (a real spacelike unstable mode).
Elementary; not found in the literature we checked; it does not solve the open problem.
-/

open Filter Topology Set

namespace QuantumGravity.CausalSetStability

theorem exists_spacelike_zero_of_pos (g : ℝ → ℝ) (a : ℝ) (ha : 0 < a)
    (hcont : ContinuousOn g (Ioi 0))
    (hIR : Tendsto (fun Z => g Z / (-Z)) (𝓝[>] 0) (𝓝 1))
    (hUV : Tendsto g atTop (𝓝 a)) :
    ∃ Z, 0 < Z ∧ g Z = 0 := by
  -- near 0⁺, g Z / (-Z) > 1/2, hence g Z < 0
  obtain ⟨z₁, hz₁pos, hz₁⟩ : ∃ z, 0 < z ∧ g z < 0 := by
    have hev : ∀ᶠ Z in 𝓝[>] (0 : ℝ), (1 : ℝ) / 2 < g Z / (-Z) ∧ 0 < Z :=
      (hIR.eventually (lt_mem_nhds (by norm_num))).and self_mem_nhdsWithin
    obtain ⟨Z, hZ, hZpos⟩ := hev.exists
    refine ⟨Z, hZpos, ?_⟩
    have hnegZ : -Z < 0 := neg_neg_of_pos hZpos
    have : 0 < g Z / (-Z) := lt_trans (by norm_num) hZ
    exact (div_pos_iff.mp this).elim (fun h => absurd h.2 (not_lt.mpr hnegZ.le)) (fun h => h.1)
  -- near ∞, g Z > a/2 > 0
  obtain ⟨z₂, hz₂big, hz₂⟩ : ∃ z, z₁ < z ∧ 0 < g z := by
    have hev : ∀ᶠ Z in atTop, a / 2 < g Z ∧ z₁ < Z :=
      (hUV.eventually (lt_mem_nhds (by linarith))).and (eventually_gt_atTop z₁)
    obtain ⟨Z, hZ, hZbig⟩ := hev.exists
    exact ⟨Z, hZbig, by linarith⟩
  -- intermediate value theorem on [z₁, z₂] ⊆ (0, ∞)
  have hsub : Icc z₁ z₂ ⊆ Ioi 0 := fun x hx => lt_of_lt_of_le hz₁pos hx.1
  obtain ⟨c, hc, hgc⟩ :=
    intermediate_value_Icc hz₂big.le (hcont.mono hsub) ⟨hz₁.le, hz₂.le⟩
  exact ⟨c, hsub hc, hgc⟩

end QuantumGravity.CausalSetStability
