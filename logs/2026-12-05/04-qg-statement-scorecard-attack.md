# 04: Quantum-gravity statement, scorecard, and choice of attack

## Precise statement (research/09)

Source: `research/09-precise-qg-statement.md`. A unified theory is required to meet eight necessary conditions:

- R1: quantum consistency.
- R2: classical limit is GR.
- R3: G tends to 0 gives QFT.
- R4: EFT correction 41/(10π), from BDH 2003 LaTeX source.
- R5: black-hole entropy exactly A/4.
- R6: UV completeness with finitely many parameters.
- R7: Page curve.
- R8: a testable prediction.

The note includes an anti-cheat list of known non-solutions and a list of open questions.

## Lean predicates (QuantumGravity/Statements.lean)

Predicates for R2 (vacuum), R4, and R5, each with two-sided sanity checks:

- R5: A/4 passes, A/2 fails.
- R4: the 2003 coefficients pass. Donoghue 1994 (−1, −127/30π²) fails.
- R2: Schwarzschild passes the Ricci-flat test. The constant 1 fails.

Build: 18260 jobs succeeded. No `sorry`. Standard axioms.

These predicates are not a definition of "a solution". A definition of that kind would be trivially satisfiable.

## User framing and candidate equations (research/10)

The user's goal is one equation that predicts both QM and GR. Candidate single equations were recorded:

- Gravitational path integral, Z = ∫ Dg Dψ exp(iS/ħ), with Einstein–Hilbert plus the Standard Model.
- Wheeler–DeWitt, ĤΨ = 0.

Both are undefined or non-renormalizable at the Planck scale. The open problem is to find an equation that passes R1 to R8.

## Path log

- `research/10-roadmap-and-path-log.md` records the path.
- Opus graded the Schwarzschild and Kretschmann work (file 02) as a finished detour. Further GR formalization was stopped.

## Scorecard (research/11)

- Seven candidates were checked against R1 to R8. None passes.
- The true bottlenecks are R6 and R8.
- R4 was first treated as a bottleneck. That was an artifact of the corpus.
- The JT toy model was dropped as a detour.

## Open problems harvested

Opus shortlisted three:

- A: asymptotic safety, unitarity and ghosts.
- B: a stable 4D causal-set d'Alembertian subfamily.
- C: LQG volume spectrum growth.

## Literature gate check (2024–2026)

- A: partly addressed and very active. References: Knorr 2606.18343, Glaviano 2606.13098, Assant–Litim–Reichert 2606.19321. A dissent: Chishtie 2601.08886.
- B: open. References: Surya 1903.11544; Boguñá–Krioukov 2025 (2506.18745, "Local d'Alembertian for causal sets"); Hinrichsen–Kastrati 2604.24812 (1+1D only).
- C: partly solved. References: Brunnemann–Rideout 0706.0469, Bianchi–Haggard 1208.2228.

## Choice of attack

- About 22:38: the user chose B.
- Path-log step 13 was opened to attack B. Its purpose, as recorded, is to advance R3 and R1 for causal sets.
- A Haiku agent started downloading the core causal-set d'Alembertian papers: Aslanbeigi–Saravani–Sorkin 2014, Sorkin 2007, Benincasa–Dowker 2010, Dowker–Glaser 2013, Belenchia et al 2015, and Boguñá–Krioukov 2025. Completion is not confirmed in this log.
- Next steps: Opus states the precise stability problem. Sonnet then computes.

## Status

- No unsolved problem has been solved. Nothing has been claimed as solved.
- A work-log rule was added to `CLAUDE.md` at about 22:39.
