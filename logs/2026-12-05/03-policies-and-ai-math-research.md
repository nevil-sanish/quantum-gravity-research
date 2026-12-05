# 03: Model-role policy, research rules, and AI-math research

## Model-role policy

Added to `CLAUDE.md` and memory:

- Opus: thinking only. Never writes code.
- Sonnet: all code and all documents.
- Haiku: web browsing, downloads, reading, moving and copying files, and writing this log.
- Main session runs on Sonnet with `/advisor opus`.

## Research rules added

- Before proving anything, check whether it is already proven, and reuse the existing result.
- Report immediately, labeled, if any currently unsolved problem is solved, either theoretically or in Lean.
- Path check at the start of every step: does it advance the goal, is it a detour, what is the expected result, and should the work switch if it is off-path. Logged in `research/10`.

## research/08: how AI solved math problems

Source: `research/08-how-ai-solved-math-problems.md`.

- Riemann Hypothesis Lean proof by Levent Alpöge with Claude, released 2026-11-20 (about 17 million lines).
- Certified 2026-11-21 by the Lean FRO and the Mathlib Initiative under four criteria:
  1. Mathlib's statement is used.
  2. Independent compiles.
  3. Comparator or con-leche statement match.
  4. Multiple kernel checkers.
- Shorter editions by Luke Sernau, 2026-11-25 (300k and 76k lines).
- The README says no mathematician has read the proof through.

Repositories listed in the note:

- `github.com/leanprover-community/riemann-hypothesis`
- `github.com/lsernau/grh-lean`
- `teorth/equational_theories`
- `math-inc/strongpnt`
- `google-deepmind/formal-conjectures`
- `ImperialCollegeLondon/FLT`

Other example: Erdős #728 (GPT-5.2 Pro with Harmonic Aristotle, arXiv 2601.07421).

Common workflow recorded in the note:

literature, then exact statement, then informal proof, then blueprint, then formalization, then statement check, then proof check, then human review.

## Result of this step

Research notes and rules were recorded. No new mathematical result was produced.
