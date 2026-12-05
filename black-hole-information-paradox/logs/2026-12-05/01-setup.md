# 01 — Setup

- ~23:33 IST: Sub-project started by a parent session. Read `CLAUDE.md`, `../CLAUDE.md`, `../STATE.md`.
- Lean: `lake +leanprover/lean4:v4.36.0 new BHInfo math` run in `lean/` → Mathlib fetch failed ("curl exited with code 55", "Reservoir lookup failed").
- Lean workaround: `cp -a --reflink=always ../../../lean/QuantumGravity/.lake/packages .lake/` plus a copied `lake-manifest.json` (name changed to BHInfo).
- Lean build result: `lake build` → "Build completed successfully (6 jobs)".
- Lean build result after adding `import Mathlib.Analysis.SpecialFunctions.Log.Basic` in `BHInfo/Basic.lean` → "Build completed successfully (3984 jobs)".
- Rule: never run `lake update` or `lake exe cache get` in this project.
- No QuantumInfo Lean library is available locally, so Lean targets must reduce to real, LP or combinatorial statements.
- Wrote `computations/fetch_arxiv.py`: arXiv API title check, PDF download, e-print LaTeX → `.md`; `pdftotext` fallback is flagged as possibly garbled.
- Launched a Haiku agent to fetch about 16 core papers: Page 1993 (x2), Hayden–Preskill 2007, Mathur 2009, Papadodimas–Raju 2012, Engelhardt–Wall 2014, FLM 2013, AMMZ 2019, PSSY 2019, AHMST 2019, Harlow 2014, Raju 2020, AEHPV 2022, Hayden–Penington 2018, Marolf–Maxfield 2020, Hayden–Headrick–Maloney 2011. Also 3–5 reviews from 2023–2026. IDs to be verified by arXiv API title. Result: not yet recorded.
- Wrote `research/01-paradox-and-history.md`, `research/10-roadmap-and-path-log.md` (step 0 path check), and `STATE.md`.
- Advisor guidance recorded: gate-1 traps must not be counted as progress. These are the Page average entropy (proved in the 1990s), the Page curve in JT/islands (established), and Hayden–Preskill Haar decoding (known).
- Open: fetch results from the Haiku agent; verification of paper IDs.
