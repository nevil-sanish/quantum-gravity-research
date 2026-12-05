# Log 05: causal-set stability night (2026-12-05, about 22:40 to 23:20 IST)

Times are IST and approximate.

## Papers downloaded (Haiku)

All six have LaTeX source converted to `.md`:

- Aslanbeigi, Saravani, Sorkin 2014, arXiv:1403.1622
- Sorkin 2007, gr-qc/0703099
- Benincasa and Dowker 2010, arXiv:1001.2725
- Dowker and Glaser 2013, arXiv:1305.2588
- Belenchia, Benincasa, Liberati 2015, arXiv:1411.6513
- Boguñá and Krioukov 2025, arXiv:2506.18745

## Problem statement

- Read the open problem precisely from arXiv:1403.1622: spectrum equation `geng`, IR equations `even1` to `even3`, and the stability criterion g~(Z) != 0 for Z != 0 off the cut.
- The authors write: "we have not been able to find any choice that would make the 4D operator stable".
- Written to `research/12-causal-set-stability-problem.md`.

## Novelty check (Haiku)

- Searched Semantic Scholar: 54 citing papers, checked titles and abstracts only.
- No paper reports a stable 4D choice.
- Boguñá and Krioukov 2025 does not address stability.
- Novelty not fully verified (abstracts only).

## Computation environment

- Created venv `computations/.venv` with mpmath 1.4.1, python-flint 0.9.0, numpy.
- Code in `computations/causal-set-stability/`: `gcb.py`, `gate.py`, `precompute.py`, `search.py`, `roots.py`.

## Events and corrections

- First gate run was too slow: mpmath quadrature took 47 s per evaluation. Stopped the run.
- A `pkill` pattern matched its own shell and exited with code 144. Rule added to `CLAUDE.md`: kill by PID, and run a 10-minute liveness check.
- Replaced quadrature with an exact fast series for g~ in 4D (K_1 expanded against moments of exp(-C s^4)). Matches quadrature, about 0.1 s per evaluation, stable to 1e-35 at |Z| = 400.

## Verification

- Reproduction gate PASSED 14/14: minimal 4D has exactly 2 unstable zeros, minimal 2D has 0 (matches the paper).
- L=4 scan (t = b_4 in [-200, 200]): zero counts 2 to 9. No stable point found.
- Apparent zero-count-0 points near a(t) -> 0 were artifacts: zeros lie beyond the contour radius R = 40.
- Confirmed by root-finding: t = -107 has a zero at Z of about 42.3; t = -102 has zeros at -2.32 +/- 51.2i.
- Recomputed with R = 400 contour.

## Independent review (Opus, fresh second opinion)

- Method judged sound.
- Exact 1D cut formula: N = Theta/pi - 1.
- Lemma: a > 0 implies unstable (a real spacelike zero exists), so only a < 0 can be stable.
- The far-zone check was incomplete (cut edges). The reviewer was right on this point.
- Precision warning for |Z| above about 1e4.
- Recorded in `research/12-causal-set-stability-problem.md` and `research/10-roadmap-and-path-log.md`.

## Workflow changes

- `CLAUDE.md` updated: independent second-opinion workflow, autonomous overnight mode, 10-minute liveness check, keep context small via sub-sessions and sub-agents.

## Agents

- Attempt to start a separate session from an automated turn was refused by the app.
- Instead launched a Sonnet sub-agent to implement the cut method and rescan L = 4, 5, 6. Status at end of log: in progress, no result recorded.

## Status at end of log

- Nothing solved. No stable 4D choice found.
- The lemma a > 0 implies unstable is a small theoretical observation. Its novelty is unchecked.
- Open: the cut-method rescan for L = 4, 5, 6 (in progress).
