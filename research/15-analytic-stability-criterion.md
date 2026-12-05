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

## Steps 18–21 (2026-12-06 ~05:30)
**Novelty check (Haiku, web, abstracts/excerpts only): NOT FOUND.** No paper gives explicit stable 4D GCB coefficients or an optimization/LP search for them. Checked: 1403.1622, 2506.18745 (Boguñá–Krioukov), 2412.14036 (Yeats), 1305.2588, 1311.1701, 2505.22217. Not checked: INSPIRE forward citations, Google Scholar. Arxiv IDs come from the Haiku report and are not re-verified here.

**MILP for L = 9, 10** (`cut_basis10.npz`, n ≤ 10, min(dps − loss) = 58.8; `milp_L910.log`). cut_count gives N = 0, ok for both.

| L | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|
| min max\|b\| | 90.20 | 32.44 | 17.53 | 10.27 | 6.67 | 4.85 |
| a | −1.514 | −1.432 | −1.352 | −1.318 | −1.269 | −1.202 |

Successive ratios: 2.78, 1.85, 1.71, 1.54, 1.38. The values are still falling, but the ratio is shrinking, so the decay is slowing. No limit can be inferred from six points. The optima are "equioscillating": several |b_n| equal max|b| (a Chebyshev-like structure). **Arb for L = 9, 10: ALL_PASS** (Kaggle `gcb-arb-certify-milp910`; winding 0 certified, 146 s and 164 s).

**Lean `GCBMilp8.lean`** (rounded MILP8r: b₄..b₈ = −411/40, −2749/500, 411/40, 9473/1000, −411/40; b₀..b₃, a ∈ ℚ(√6)). It proves even1 (k = 0, 1, 2), even3 and even2 exactly, plus `coeff_bound`: |b_n| ≤ 10.3 for s ∈ [0.4082, 0.4083]. `lake build` OK, no sorry. MILP8r also gives N = 0 by cut_count. **Arb: MILP8r ALL_PASS** (winding 0 certified, 124 s), so the Lean-checked exact point is the certified one.

**Smeared fluctuation proxy (local; `fluct_smeared_local.py`, same estimator as kaggle/smeared-fluct but V = 100, 60 sprinklings).** Std as N grows (ε = V/N), with the ratio to minimal in brackets:

| N (ε) | minimal | L5cand | MILP8r |
|---|---|---|---|
| 500 (0.2) | 3.41 | 2.90 (0.85) | 1.90 (0.56) |
| 1000 (0.1) | 2.03 | 1.72 (0.85) | 1.20 (0.59) |
| 2000 (0.05) | 1.01 | 0.86 (0.85) | 0.59 (0.58) |
| 4000 (0.025) | 0.76 | 0.59 (0.77) | 0.44 (0.57) |

All three operators' fluctuations **fall with N** at fixed ρ̃ in this range, and MILP8r stays about 0.57× minimal. This is a small-V proxy, not a proof of damping; the large-V GPU run is the other agent's job.

## Steps 22–24 (2026-12-06 ~06:00)
**MILP L = 11–14** (`cut_basis14.npz`, n ≤ 14, min(dps − loss) = 68.7; `milp_L11_14.log`). All N = 0 by cut_count, ok. Min max|b| = 3.875, 3.166, 2.542, 2.148, with a = −1.146, −1.113, −1.081, −1.052. Arb for L = 12, 14 (Kaggle `gcb-arb-certify-milp1214`): the first run (R = 400) certified winding 0 but FAILED the exterior bound (|g−a| ≤ 66 and 3.4e4 vs |a| ≈ 1.1; the large-n residue terms grow with n). **The rerun with R = 2000 gives ALL_PASS**: exterior bounds 6.8e-6 and 5.6e-6, winding 0 certified (257 s, 305 s). For L ≥ 12 the exterior radius must grow with L.

**Decay fit, L = 5..14** (max|b| = 90.2, 32.4, 17.5, 10.27, 6.67, 4.85, 3.87, 3.17, 2.54, 2.15):
- Local exponents −dlog/dlog L: 5.6, 4.0, 4.0, 3.7, 3.0, 2.35, 2.32, 2.74, 2.27.
- Pure power law: exponent −2.96 (fit L ≥ 7), −2.53 (fit L ≥ 9).
- A L^−q + c: c = 1.61 ± 0.14 (L ≥ 7) but c = 0.77 ± 0.35 (L ≥ 9). The limit estimate is unstable and drifts down as small L are dropped.
- **Verdict: inconclusive.** The data fit a decay to 0 roughly like L^−2.3…−2.7 at least as well as a positive limit. Caveats: the MILP enforces the quadrant criterion only on a 900-point subgrid, and the "min" is the minimum *within the quadrant criterion*, not over all stable b.
- **Structure:** the optima are bang-bang (Chebyshev-like). Almost all of b₁..b_L equal ±max|b|, with 1–3 interior values, and the sign pattern drifts smoothly with L (e.g. L = 14: −,−,+,+,·,−,−,·,+,+,+,·,−,−). This is consistent with L∞-minimization under 4 linear IR constraints plus the quadrant cone.

**Closed-form family attempt (step 23): negative.** Candidate: ε-smear the certified MILP8 base (b̃_n = ε(1−ε)ⁿ Σ C(n,m) b_m (ε/(1−ε))ᵐ, whose mean spectrum is the base's rescaled, research/14), truncate at L, project back onto the IR-admissible space (`smeared_family.py`). For L = 10, 12, 14 and ε = 0.3, 0.5, 0.7, the repair is O(0.5–1.9) and **N = 2 (unstable)** in every case. The truncation tail (1−ε)^L·poly(L) is far from small at L ≤ 14, and the IR normalization (Z-coefficient −1) likely does not commute with the ε-rescaling. The L = 14, ε = 0.7 run hit a cut_count basis-size bug in refine_count (R_at uses NMAX = 6); not rerun.
- **Proof idea kept (unproved):** take a stable infinite-layer operator whose IR-admissible truncations converge, with |g̃_L − g̃_∞| ≤ δ_L → 0 uniformly on the cut. Rouché against the certified margin min|g̃_∞| on the keyhole contour then gives N = 0 for all L ≥ L₀. Needed: a correctly normalized infinite family (open), and the uniform tail bound.

**Deeper novelty check (Haiku, INSPIRE refersto:recid:1284971 = 70 citers, plus a web search): NOT FOUND.** No explicit stable 4D GCB coefficient set and no search for one. Closest: 1510.04665 (an infinite family of discrete operators meeting the flat-space requirements; **to be read** to rule out overlap), 1510.04656, 1411.2614, 2412.14036, 2506.18745. An unreviewed web page claims a "universality of the 4D discrete d'Alembertian instability"; it is unverified and conflicts with our Arb certificates, so the source must be checked. IDs come from the Haiku report and are not re-verified.

## Step 25: do any sources claim that every 4D GCB is unstable? (2026-12-06 ~06:40)
**arXiv:1510.04665 = Belenchia, "Universal behaviour of generalized Causal set d'Alembertians in curved spacetime"** (fetched to `papers/2015-1510.04665-causal-set-dalembertian/` via `computations/fetch_arxiv.py`, copied from the BH project). "Universal" refers to the **−R/2 curvature term** in the local limit, which is the same for every GCB (md lines 83–85, 224, 413, 514). grep for stab/zero/instab: no stability or spectrum-zero statement. So there is **no overlap** with our result. It is the curved-space continuum limit, not a stable coefficient choice.

**The "Universality of the 4D Discrete d'Alembertian Instability" source** is https://fromcadence.com/hypergraph-bbd-instability. It is an unreviewed web essay ("cadenceai"), not a paper. Its claim concerns the **minimal four-layer BDS/BBD operator** applied to a deterministic Wolfram hypergraph rule ("R323"): the rule's shell coefficients fail the moment conditions. It says the obstruction "matches" the ASS 2014 sprinkling instability, and so the instability of *that* operator is "universal across substrates". It explicitly conjectures that the ASS generalized family **sidesteps** the obstruction. **No source claims that every 4D GCB is unstable.** ASS 2014 itself (1403.1622 abstract) only gives strong evidence that the *original/minimal* 4D operator is unstable.

**Why our certified points don't contradict anything:** the operator class is different. Ours are non-minimal GCBs (L = 5–14, free b_n beyond the 4 IR constraints), not the minimal L = 3 BDS operator. Our criterion (no zeros of g̃ off Z = 0, via the cut formula and an Arb keyhole certificate) is the same spectral criterion that 1403.1622 uses, and it reproduces their verdicts: the minimal 4D operator has winding 2 and is certified unstable (our L3 control), and minimal 2D is stable. No flaw was found on either side.
