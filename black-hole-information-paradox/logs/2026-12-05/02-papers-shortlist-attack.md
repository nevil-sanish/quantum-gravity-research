# 02 — Papers, shortlist, small-corrections attack

- ~23:38 IST: Haiku fetched 20 arXiv papers into `papers/` (16 core + 4 reviews 2024–2026: 2412.07807 Calmet, 2505.17220 Bergamaschi, 2602.06543 Geng, 2610.28185 Corbeel). All titles matched API titles. Hayden–Preskill 0708.4025 `.md` is `pdftotext` output (possibly garbled).
- Wrote `research/02-equations.md` (line-cited), `research/03-settled-vs-open.md`, `research/09-precise-statement.md`.
- Haiku harvest of open-problem lines (~30 hits). Verified by hand: HHM 2011 :502/:507, AHMST :840, Geng 2026 :2202.
- Independent fresh Opus shortlist (blind). Top pick: exact/optimal form of Mathur 2009 small-corrections bound (~25%). Other candidates: Hayden–Preskill with U(1), quantum-corrected MMI for QES, hypergraph entropy cone, non-isometric codes, greybody QES. Opus agreed with own preference, so proceeded.
- Gate-1 Haiku check: Avery 2011 (1109.2911) gives a finite-ε, non-optimal bound. No tightness result found; nothing found for 2015–2026.
- Attack: wrote `lean/BHInfo/BHInfo/SmallCorrections.lean`. Theorems: `entropy_increases` (ΔS>0 if ‖Λ²‖²<1/2), `entropy_nondecreasing` (ΔS≥0 for any b in Mathur's 2-state pair model), sharpness example. `lake build` → "Build completed successfully (4594 jobs)". No `sorry`. `#print axioms` → [propext, Classical.choice, Quot.sound]. QI facts (pair/c entropies, SSA) are explicit hypotheses.
- Numerics: `computations/small-corrections/exact_bound.py` (exact bound at ε=0.5: +0.131 vs Mathur −0.307). `pinching_check.py` (3000 random states): restricted pair min ΔS=+0.030; general 4-dim pair min ΔS=−0.227.
- Novelty check (Haiku): Mathur 1108.0302 restricts the pair to a 2-dim span. Avery Sec. IV shows a decrease at ε≈0.02 in 4-dim. The "any size" statement was not found in the literature.
- Independent Opus review: PASS-with-caveats on correctness. NOT NEW: an elementary classical-quantum-state fact (c′ is a classical copy of b′). Toy-model artifact with no bearing on the general theorem. Candidate CLOSED. Nothing open was solved.
- Course: next target is the optimal ε-bound in the general 4-dim pair model (Avery Sec. IV). First reconcile Avery's ε≈0.02 decrease with Mathur's ln2−2ε.
- Machine/token rules re-read from `../CLAUDE.md` (thread limits, nice, Kaggle offload, tight token budget).

- Correction (~00:05, verified in Avery's text, lines 941–944): Avery's "decrease at ε≈0.02" means his bound k_ε stops excluding a decrease. It is not a constructed decreasing state, and nothing needs reconciling with Mathur. The next step will be chosen by a path check: preferred is a gate-1 check of shortlist #2 and #3; the 4-dim ε-bound is not stated as open anywhere.
