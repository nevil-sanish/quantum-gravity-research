# 15 — Step 17: an analytic stability criterion for 4D GCB coefficients (D2)

Started 2026-12-06. Status: **attack begun; nothing proved.**

## Choice and path check
- Candidates: (A) AS ghost poles/unitarity; (C) LQG volume-spectrum growth; (D1) stable 4D GCB family for all L >= 5; (D2) analytic stability criterion (asked for in arXiv:1403.1622).
- 1. Toward goal? D2 advances R1/R3 for causal sets: it explains *why* the L=5 candidate (research/13) is stable and can select low-|b| stable choices (smaller discrete fluctuations, the open caveat of research/13–14).
- 2. Deviating? D1 is polishing (more L adds nothing; larger |b| worsens fluctuations). A is crowded in 2026 (Knorr, Glaviano, Assant–Litim–Reichert). C is partly solved with weak leverage. Caveat logged: causal sets stay far from the R6/R8 bottlenecks.
- 3. Expected result: a sufficient condition on (b_n) giving zero unstable zeros, checkable in Lean; or a min-|b| stable point.
- 4. Path: on path, conditional on the fluctuation MC (step 16, other agent) not killing the candidate.

## Second opinion (fresh Sonnet, read-only)
Recommended: finish the smeared-fluctuation MC first, then D2 in narrow form (sufficient condition; minimize |b| subject to stability). Rejected D1 as polishing, A as a crowded detour, C as weak leverage.
**Agreement**, with one difference: the MC is already running in another session (not touched here), so D2 starts in parallel. Its results are only used once the MC verdict is in.

## Gate 1 (literature, 2026-12-06)
Web search ("generalized causal set d'Alembertian stability criterion coefficients 4D") finds only 1403.1622 (numerical stability test, no criterion), Glaser 2014 closed form, Yeats 2025 combinatorial coefficients (not about stability), Boguñá–Krioukov 2025 (local operator). No analytic criterion found → **treated as open** (a shallow check; to deepen before any claim).

## Attack plan
1. Use the exact cut formula N = Θ/π − 1 (research/12): stability ⇔ the total phase change Θ of g̃ along the cut equals π.
2. Write g̃ as linear in (b_n): g̃ = g̃_0 + Σ b_n g̃_n. A sufficient condition: Re g̃ < 0 (or a fixed-sign half-plane) along the whole cut ⇒ Θ = π. That is a *linear* inequality family in b, so the stable set contains a convex region computable by LP over a certified grid plus tail bounds.
3. Minimize ||b|| over that convex region (L = 5, 6); compare with (86, −30).
4. If the half-plane condition holds at the candidate, state it as a lemma and formalize the reduction (half-plane ⇒ zero winding) in Lean.

## Results (2026-12-06 ~04:10) — all UNVERIFIED
1. **Real half-plane condition fails.** A path from arg π (g ≈ a < 0) to arg 0 (g ≈ −Z > 0) can only sit in a half-plane bounded by the real axis. LP (`computations/causal-set-stability/lp_halfplane.py`, HiGHS) on the 6000-point cut grid: **infeasible** for L = 5 and 6, both signs, even at margin 0. Im g̃ must change sign on the cut for every admissible b. So no "Im g̃ of fixed sign" criterion exists at L ≤ 6.
2. **Slit (quadrant) condition works.** Sufficient condition: on the upper cut edge, g̃(x+i0) never lies in the closed first quadrant, i.e. pointwise Re g̃ < 0 or Im g̃ < 0. Then the continuous arg stays in one slit branch ⇒ Θ = no-winding value ⇒ N = 0. **The certified L = 5 candidate (86, −30) satisfies it on the whole grid**: it is a geometric reason for its stability.
3. **LP descent inside the quadrant cell** (`lp_slit.py`, per-point choice Re<0 / Im<0 fixed from the current curve, minimize max|b_n|, iterate). Every output re-counted with `cut_count.theta_count/refine_count`:
   - L = 5: b = (1.553, −17.745, 55.762, −90.235, 78.234, −27.569), max|b| 90.2 (candidate: 99.3), a = −1.520, N = 0, Θ/π = 1.000, status ok.
   - L = 6 (start: candidate with b6 = 0): max|b| 89.8, b6 = −0.120, a = −1.516, N = 0, status ok.
   - Only a ~10% reduction in max|b|; the LP cell is local (per-point assignment), so this is a local optimum, not a global min-|b|. The optima sit on the cell boundary (margin 0), so they need an Arb certificate before counting as stable.
4. **Lean:** `lean/QuantumGravity/QuantumGravity/SlitCriterion.lean`. `arg_not_mem`: (Re g < 0 ∨ Im g < 0) ⇒ arg g ∉ [0, π/2]. `lake build` OK, no sorry; axioms propext, Classical.choice, Quot.sound. ASSUMED (not in Lean): the cut formula N = Θ/π − 1, and the path-lifting step (a path avoiding the sector has the branch-difference phase change).

Not new physics yet: the criterion is a sufficient condition checked on a grid, and the smaller-|b| points are grid-checked only. Next: Arb-certify the L = 5 LP point with a margin; global MILP over the Re/Im assignment; check whether the quadrant condition is also *necessary* across the L = 5 stable strip (64 points, research/12).

## Global min-|b| MILP (2026-12-06 ~04:40) — UNVERIFIED
`computations/kaggle/gcb-minb-milp/milp.py` (scipy.milp/HiGHS; quadrant criterion on a 900-point subgrid via one binary per point, a < 0, |b| ≤ 300). It is light: it ran locally in under 60 s, so Kaggle was not needed.
- L = 5: optimum max|b| = 90.20 (b4 = 78.76, b5 = −27.87). This equals the LP-descent value, so the LP optimum is global within the criterion.
- **L = 6: max|b| = 32.44**, b = (1.298, −12.959, 32.444, −32.444, −2.970, 32.444, −17.813), a = −1.4325. That is about 3× smaller than the L = 5 candidate (99.3). Smaller |b_n| should mean smaller discrete fluctuations; to be checked.
- Full-grid check by cut_count.py: both points give **N = 0**, Θ/π = 1.000000, status ok. The quadrant condition fails between subgrid points, so the criterion did not certify them; cut_count does.
- Arb certificates pushed to Kaggle: `gcb-arb-certify-lp` (LP5, LP6, L3 control) and `gcb-arb-certify-milp6` (MILP6).
- **Arb result (Kaggle, gcb-arb-certify-lp): ALL_PASS.** LP5 winding 0 (certified, 78.5 s), LP6 winding 0 (certified, 90.3 s), L3 control winding 2. **MILP6 (L = 6, max|b| = 32.44): winding 0, certified (gcb-arb-certify-milp6, ALL_PASS, 90.8 s).** This is an Arb-certified stable 4D GCB with coefficients about 3× smaller than the L = 5 candidate. Novelty check and fluctuation test still pending; until then treat it as a certified candidate, not a claimed solution.

## L = 7, 8 MILP and fluctuation proxy (2026-12-06 ~05:00) — UNVERIFIED
- `cut_basis8.npz` built locally (`precompute8.py`, n ≤ 8, same 6000-point grid, min(dps − loss) = 54.7 digits, 21 s). `milp_L.py 6 7 8` (900-point subgrid; checked on the full grid with cut_count):
  - L = 6: reproduces MILP6 (max|b| 32.44).
  - L = 7: max|b| = **17.53**, a = −1.352, N = 0, Θ/π = 1.000, ok.
  - L = 8: max|b| = **10.27**, a = −1.318, N = 0, Θ/π = 1.000, ok. b = (0.988, −7.530, 10.275, 2.567, −10.275, −5.498, 10.275, 9.473, −10.275).
  - For comparison, the minimal (unstable) L = 3 operator has max|b| = 64/√6 ≈ 26.1. So stable operators with *smaller* coefficients than the minimal one exist at L ≥ 7.
- Fluctuation proxy (`fluct_milp.py`, fluct.py setup: 100 sprinklings, σ = 2, N = 500/1500/3000). Std relative to minimal:

  | Operator | std / minimal std |
  |---|---|
  | L5 candidate | 3.35 / 3.68 / 3.95 |
  | MILP6 | 1.50 / 1.49 / 1.58 |
  | MILP7 | 0.82 / 0.88 / 0.91 |
  | MILP8 | **0.51 / 0.64 / 0.60** |

  Proxy only: one point, one field, no smearing, no N → ∞ trend.
- **Arb (Kaggle gcb-arb-certify-milp78): ALL_PASS.** MILP7 winding 0 (107.8 s), MILP8 winding 0 (122.1 s). Both are certified stable. Novelty check and a real (smeared, large-N) fluctuation test are still pending.
