# 02 — Step 17: next sub-problem (2026-12-06 ~03:40)
- Read STATE.md, research/10 (shortlist A/B/C), research/11.
- Fresh Sonnet read-only review: recommends finishing smeared-fluctuation MC (running in another session), then D2 narrow; A detour, C weak, D1 polishing.
- Decision: D2, analytic stability criterion for 4D GCB coefficients. Gate 1 web search: no existing criterion found (shallow).
- Files: research/15-analytic-stability-criterion.md (new), research/10 (row 17), STATE.md (Next item 6).
- Nothing proved yet.
## D2 attack (~04:10)
- Installed scipy into computations/.venv (uv). lp_halfplane.py: Im-sign LP infeasible L=5,6 both signs, margin 0 and 1e-3.
- lp_slit.py: candidate satisfies quadrant condition (Re<0 or Im<0); LP descent L=5 max|b| 99.31→90.23, a=-1.520, N=0 ok; L=6 max|b| 89.82, b6=-0.120, N=0 ok. Output lp_slit.json/.log. UNVERIFIED (grid-only, boundary points).
- Lean SlitCriterion.lean arg_not_mem: lake build "Build completed successfully (18266 jobs)", no sorry, axioms [propext, Classical.choice, Quot.sound].
## MILP + Arb (~04:40)
- milp.py local TL=60: L5 max|b| 90.198 (optimal); L6 max|b| 32.444 (optimal on 900-pt subgrid). cut_count full grid: N=0 ok both; quadrant fails between subgrid points.
- Kaggle pushed: anonymousguy011/gcb-arb-certify-lp (LP5, LP6, L3 control), anonymousguy011/gcb-arb-certify-milp6. Background wait loops running.
- Kaggle gcb-arb-certify-lp: ALL_PASS (LP5 W=0, LP6 W=0, L3 control W=2).
- Kaggle gcb-arb-certify-milp6: ALL_PASS (MILP6 L=6 max|b| 32.44, W=0 certified).
- milp_L 6 7 8: maxabs 32.44/17.53/10.27, N=0 all (cut_count). fluct proxy std/min: MILP6 ~1.5, MILP7 ~0.9, MILP8 ~0.6 (L5cand ~3.7). Kaggle gcb-arb-certify-milp78 pushed.
- Kaggle gcb-arb-certify-milp78: ALL_PASS (MILP7, MILP8 W=0 certified).
- Steps 18-21: Haiku novelty NOT FOUND; MILP L9 6.67, L10 4.85 (N=0); Lean GCBMilp8.lean build OK no sorry; smeared local proxy: std falls with N, MILP8r ~0.57x minimal. Kaggle pending: gcb-arb-certify-milp910, gcb-arb-certify-milp8r.
- Kaggle ALL_PASS: gcb-arb-certify-milp8r (W=0), gcb-arb-certify-milp910 (L9, L10 W=0).
- Steps 22-24: MILP L11-14 maxabs 3.875/3.166/2.542/2.148 N=0; decay fit inconclusive (power ~L^-2.5 vs limit c 0.8-1.6); smeared-truncation family N=2 (negative); INSPIRE 70 citers: not found, read 1510.04665 next; Kaggle gcb-arb-certify-milp1214 pending.
- gcb-arb-certify-milp1214: v1 R=400 exterior FAIL; v2 R=2000 ALL_PASS (L12, L14 W=0).
- Step 25: 1510.04665 fetched; universality = -R/2 factor, no stability content. 'Universal instability' = fromcadence.com essay on minimal BDS operator on Wolfram hypergraph; conjectures GCB family sidesteps it. No conflict.
## research/13 §8 + step 26 (~07:00)
- research/13: section 8 (certified family L=5-14, Lean, novelty, caveats) added.
- research/16 new: crude curvature shift g~ - r. r>0 (dS-like): N=0 for L5cand, MILP6-14; minimal N=2. r<0: +1 universal local mode. Script curved_shift.py, log curved_shift.log.
- Step 27: no dS GCB kernel found; Rouche tolerance T/r 0.10-0.14 at r=0.1 (inconclusive, near-cut mode); AdS zero = xi=1/2 continuum coupling, m^2=-6/L^2 below BF; universal. Files curved_tolerance.py/.log, research/16.
