# STATE: black hole information paradox sub-project

**PAUSED (2026-12-06 ~00:10 IST).** The parent session relayed that the user wants all effort on the unified-theory track. Nothing is running.
**Resume point:** run a path check, then a gate-1 2024–2026 literature check on the two untested shortlist candidates (research/10, step 2):
1. Hayden–Preskill decoding with a U(1) conserved charge (symmetry-constrained decoupling).
2. Quantum-corrected monogamy of mutual information (MMI) for quantum extremal surfaces (QES) at finite N (HHM 2011 `:507`).

Then pick one through an independent review. The fallback, an optimal ε-bound in the 4-dim pair model, is not stated as open anywhere.

Last updated 2026-12-06 ~00:05 IST. **Nothing open has been solved.**

**Last attack (closed):** an exact form of Mathur's small-corrections theorem (`research/04`). It is in Lean with no `sorry`, and it is correct but NOT new: in the two-state toy model ΔS ≥ 0 is an elementary cq-state fact, per the independent Opus review. **Next:** start with a path check (research/10, step 3 outcome). Preferred: a gate-1 2024–2026 check on shortlist #2 (Hayden–Preskill + U(1)) and #3 (quantum-corrected MMI for QES). The alternative, an optimal ε-bound in the 4-dim pair model, is not stated as open anywhere. Avery's "decrease at ε≈0.02" is only where his bound becomes vacuous; it is not a counterexample.

## Where we are
- **Step:** 4, the next target, not yet started. Step 3's candidate is closed. Steps 1–2 are done: 20 papers, notes 01–04, 09 and 10, and the attack chosen with Opus agreement.
- **Lean:** `lean/BHInfo` (Lean 4.36.0 + Mathlib). Build with `export PATH=$HOME/.elan/bin:$PATH; cd lean/BHInfo; lake build`.
  - The packages were reflink-copied from the parent project because Reservoir was unreachable. **Never run `lake update` or `lake exe cache get`.**
  - No QuantumInfo Lean library is available, so Lean targets must reduce to real, LP or combinatorial statements.
- **Fetch script:** `computations/fetch_arxiv.py <id> <slug>` (run with `python3 -I`). It prints the API title, so the ID is verified against the title it returns.
- **Running:** nothing.

## Notes written
- `research/01-paradox-and-history.md`
- `research/10-roadmap-and-path-log.md`, with the step-0 path check.

## Machine limits (from ../CLAUDE.md, re-read 2026-12-05 23:37)
- Every Python job: `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 nice -n 19 python3 -u ...`.
- At most 12 workers across all sessions. Cut back if the `uptime` load is above about 20. It was 42.7 at 23:37 from other sessions; this session runs no heavy jobs.
- Heavy float or array jobs go to Kaggle (`computations/kaggle/<job>/`, private kernels; workflow is in ../CLAUDE.md). mpmath is CPU-only.
