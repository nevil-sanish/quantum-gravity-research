# Project: black hole information paradox (sub-project)

This folder is a sub-project of `../` (quantum gravity). **All rules in `../CLAUDE.md` apply here unchanged.** That covers the model policy (Opus thinking only, Sonnet code and docs, Haiku web, files and logs), the path check at every step, the independent fresh-agent second opinion, the instruction to report immediately if anything open is solved (labelled theoretical or verified), putting every completed proof into Lean, autonomous mode, the 10-minute liveness check, kills by PID only, the work log, legal paper sources only, and never citing an ID from memory.

**After a context reset, read `STATE.md` here first.**

## Goal of this sub-project
The information paradox: does black-hole formation and evaporation preserve quantum information (unitarity), and how? This is requirement **R7** of `../research/09-precise-qg-statement.md`. As in the parent project, "solve the paradox" is too big to attack directly. The method is to find **precisely stated open sub-problems**, check that each is still open in 2024+ papers, have an independent Opus shortlist them, then attack one with derivation, computation and Lean.

## Layout (same as the parent project)
- `research/NN-topic.md`: notes, the precise statement, the scorecard, the path log (`research/10-roadmap-and-path-log.md`).
- `papers/<year>-<author>-<topic>/`: PDF plus a `.md` copy, using arXiv LaTeX source. **Reuse the papers already in `../papers/`** (Hawking 2005, AMPS 2012, Penington 2019, AEMM 2019, Almheiri et al. 2020, Maldacena 2001, Ryu–Takayanagi 2006, Van Raamsdonk 2010, Strominger–Vafa 1996, Susskind 1994, Bousso 2002). Refer to them by path; don't copy them.
- `lean/`: this sub-project's Lean 4 + Mathlib project. Create it with `lake new BHInfo math`, then `lake exe cache get`. elan is at `~/.elan/bin`.
- `computations/`: scripts. Python with mpmath, numpy and python-flint is available in `../computations/.venv`.
- `logs/YYYY-MM-DD/NN-topic.md`: this sub-project's work log, written by Haiku.
