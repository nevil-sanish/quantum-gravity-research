# 04 — Attack: an exact form of Mathur's small-corrections theorem

**Status: CLOSED. Correct, but NOT a new result.** An independent Opus review (2026-12-05 ~00:00) passed the maths and the Lean with caveats. Its verdict: an exact restatement of Mathur's two-state toy model, where ΔS ≥ 0 is an elementary classical-quantum (cq) state fact (c′ is a classical copy of b′, so S(b′|{b}) ≥ 0). This comes from the model's restricted pair space and has no bearing on the general theorem. Mathur himself calls the two-vector span a simplification. **Nothing open was solved.**

## Set-up (Mathur 2009, `papers/2009-mathur-information-paradox-pedagogical/…md`)
- The new pair state lies in span{S¹, S²}, with S^{1,2} = (|00⟩ ± |11⟩)/√2 (`:627`).
- The full state is Ψ = Λ¹S¹ + Λ²S², with ‖Λ¹‖² + ‖Λ²‖² = 1 (`:694–704`).
- "Small corrections" means ‖Λ²‖ < ε ≪ 1 (`:712`).
- Lemma L1 (`:761–800`) is proved only perturbatively: S(p) < ε "for ε ≪ 1".
- Result: S({b}, b_{n+1}) > S({b}) + ln 2 − 2ε (`:861`). This is positive only for ε < (ln 2)/2 ≈ 0.347.

## Exact reduction (this work)
Let b = ‖Λ²‖² and z = ⟨Λ¹|Λ²⟩, so |z|² ≤ b(1−b).
- **Pair state:** ρ_p is the 2×2 Gram matrix with eigenvalue λ₋ = (1 − √((1−2b)² + 4|z|²))/2, so S(p) = h(λ₋).
- **Interior quantum:** ρ_c = I/2 + Re z·σ_z, so S(c) = h(½ + Re z).
- **Strong subadditivity (SSA):** S(B b′) + S(b′c′) ≥ S(B) + S(c′), which gives ΔS ≡ S(B b′) − S(B) ≥ S(c) − S(p).

## Results (Lean-verified real-analysis core; the QI facts above are explicit hypotheses)
File: `lean/BHInfo/BHInfo/SmallCorrections.lean`.
1. **`entropy_nondecreasing`:** ΔS ≥ 0 for **every** b ∈ [0,1] and every z. No smallness is needed. The reason is that c′ is a z-basis copy of b′, so ρ_c is the pinching of ρ_p and S(c) ≥ S(p).
2. **`entropy_increases`:** ΔS > 0 whenever b < ½. The key step is λ₋ < ½ − |z| ⟺ (1−2b)² > 0.
3. **Sharpness example:** at b = ½ and Λ¹ = Λ², the pair is the product |00⟩, and the bound is 0.
4. **Build check:** `lake build` succeeds with 4594 jobs and no `sorry`. `#print axioms` lists only propext, Classical.choice and Quot.sound.

**Numerical check** (`computations/small-corrections/pinching_check.py`, 3000 random states):
- Restricted pair space: min ΔS = +0.030.
- A general 4-dim pair, with |01⟩ and |10⟩ allowed: min ΔS = −0.227.

Within the two-state toy model only, a decrease is impossible for any ε. In the 4-dim model a small ε also forbids a decrease (Mathur's theorem). The 4-dim random states above were not constrained in ε.

`computations/small-corrections/exact_bound.py` gives the exact minimum of S(c) − S(p) over z. For example, at ε = 0.5 it is +0.131, while Mathur's bound gives −0.307.

## Interpretation (candidate claim)
- In Mathur's two-state pair model, the radiation entropy *cannot decrease at any step*, whatever the size of the "correction". This is a property of the toy model only, and an elementary one (see the CLOSED status).
- A Page-curve turnover requires pair states with |01⟩ and |10⟩ components. Those are exactly the states that break the perfect b′–c′ z-correlation.
- The 4-dim case is where a genuine quantitative bound in ε is still needed. **Avery 2011 (arXiv:1109.2911)** treats a general qubit model with a non-optimal finite-ε bound, ΔS ≳ ln 2 + 9ε ln ε.
  - An optimal ε-bound for the general 4-dim pair model is the natural next open target. Avery: "bounds could possibly be strengthened"; the literature check found no tightness result.

## Gate status
1. **Open per a 2024+ source:** partial. No paper from 2015–2026 found that addresses tightness or an exact form (Haiku arXiv search). Avery 2011 gives a non-optimal finite-ε bound.
2. **Complete derivation:** done (above, and in the Lean docstrings).
3. **Sanity and anti-cheat checks:**
   - Random-state numerics agree.
   - The 4-dim counterexample shows the restriction matters.
   - The hypotheses are explicit in Lean.
4. **Independent Opus review:** PASS-with-caveats. The hypotheses are right and the Lean is faithful and not vacuous. Strict increase actually holds for every b ≠ ½, and at b = ½ it fails only when z is real.
5. **Novelty:** FAIL in substance. It is a standard cq-state fact, not new.

## Novelty check (Haiku, 2026-12-05 ~23:58)
Titles were taken from the PDF first pages, because the API lookup failed in that run.
- **Mathur 1108.0302:** restricts the pair to "a 2-dimensional subspace, spanned by S(1) and S(2)". No "cannot decrease for any size" statement was found.
- **Avery 1109.2911, Sec. IV:** in a 4-dim pair space his bound ΔS ≥ ln 2 − k_ε (eq. 4.29) *stops excluding* a decrease once k_ε > ln 2, at ε ≈ 0.02 (verified: lit2/1109.2911.txt:941–944). He does NOT construct a state whose entropy decreases, and Mathur's ln 2 − 2ε still forbids a decrease there. So Avery's bound is just weaker, and nothing needs reconciling. Avery does not state the 2-dim no-decrease result.
- **Giddings 1108.2015:** not relevant.
- **Result:** the "any correction size" form in the 2-dim model was not found in these papers. A wider search was not done.

## Possible follow-up (NOT an established open problem; fails filter (a))
**Optimal ε-bound for the general 4-dim pair model.** No paper states this as open; Avery's "could possibly be strengthened" is only a hedge. Its value to R7 is as modest as the closed candidate's. The pair state is Ψ = Σ_{i=1..4} Λ^i S^i, with S¹ the Bell state and ‖Λ¹‖² ≥ 1 − ε².
- Find min ΔS as a function of ε, and a matching construction.
- Avery 2011 (Sec. IV): "bounds could possibly be strengthened". His bound stops excluding a decrease at ε ≈ 0.02. That is a limitation of his bound, not a counterexample.
- A Lean core is possible: a 4×4 Gram-matrix eigenvalue bound plus Fano-type maximum entropy, with SSA assumed.
