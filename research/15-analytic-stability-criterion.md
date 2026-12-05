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
