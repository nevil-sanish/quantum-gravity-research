# Paths tried, background runs, and results (2026-12-05)

| # | Path / run | Tool | Result |
|---|---|---|---|
| 1 | Literature base: QM, GR, conflict, approaches (research/01–06); 61 paper folders | Sonnet + Haiku | Done |
| 2 | Lean: Schwarzschild Ricci-flat | Lean | Proved. A **detour**: it already existed in other repos |
| 3 | Lean: Kretschmann = 12 rs²/r⁶ derived from the metric | Lean | Proved; textbook value |
| 4 | Precise QG statement R1–R8, plus Lean predicates | Opus design, Sonnet | Done (draft spec) |
| 5 | Scorecard of 7 candidate theories against R1–R8 | Haiku | None passes; bottlenecks R6, R8 |
| 6 | Shortlist of open problems A/B/C; 2024+ literature gate | Opus + Haiku | B open; user chose B |
| 7 | B: reproduction gate (1403.1622) | Python/mpmath | PASSED 14/14 |
| 8 | B: L = 4 scan, 2D keyhole (R = 40) | local | Apparent N = 0 points were **artifacts** (zeros beyond R) |
| 9 | B: independent Opus review #1 | Opus | Exact cut formula N = Θ/π − 1; Lemma A (a > 0 ⇒ unstable) |
| 10 | Lemma A in Lean (`CausalSetStability.lean`) | Lean | Proved, with hypotheses from the paper; novelty unconfirmed |
| 11 | B: L = 4 cut scan, t ∈ [−500, 500] | local | min N = 2, no stable point |
| 12 | **B: L = 5 cut scan, ±500, step 2** | local | **64 points with N = 0, in one connected region** |
| 13 | L = 5 candidate (b₄ = 86, b₅ = −30): keyhole R = 40/400, high-dps recount, quadrature | local | **0 zeros by 2 independent methods** |
| 14 | Novelty check (100+ citing papers) | Haiku | No prior stable 4D choice found |
| 15 | Hostile independent Opus review #2 | Opus | **No flaw found**. Valid for the continuum-averaged operator only |
| 16 | L = 6 scan | local | Killed at 93% (CPU load). Not needed |
| 17 | roots.py on the candidate | local | Killed (token and CPU limits). Not completed |
| 18 | **Certified Arb proof of 0 zeros** | Kaggle | ⏳ Running |
| 19 | BH paradox sub-project: Mathur small-corrections theorem in Lean | Lean | Proved, but elementary and not new. Project paused |

Machine incident: 16 workers × 16 BLAS threads drove the load to 184. Fixed with 1 thread per worker, `nice`, and moving work to Kaggle.
Details: `research/10` (path log), `research/12` (attack B), `logs/2026-12-05/`, `STATE.md`.
