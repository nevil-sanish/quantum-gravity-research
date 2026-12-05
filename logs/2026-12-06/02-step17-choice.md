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
