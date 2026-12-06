# Project rules: quantum gravity research

**After any context reset, read `STATE.md` first.** It is the short resume file: current step, running jobs, honest status. Keep it updated whenever the state changes.

**Every completed proof goes into Lean** (`lean/QuantumGravity/`): theoretical results once the argument is complete. Be explicit about which hypotheses are assumed, rather than proved in Lean.

## Model policy (set by the user)

- **Main session:** Sonnet, with the advisor set to Opus. Start sessions with `/advisor opus`.
- **Keep Opus to a minimum (user, 2026-12-06).** If Sonnet can do it, including reviews and second opinions, use Sonnet. Use Opus only for genuinely hard reasoning that Sonnet has failed at.
- **Opus = thinking only. It never writes code or edits files.** Use Opus (the advisor, or an Opus agent told not to edit anything) for proof strategy, physics derivations, reviewing a result, and diagnosing when Sonnet is stuck, failing, or may be hallucinating. Opus returns its reasoning or plan; Sonnet then does the work.
- **Sonnet = all code and writing.** Lean code, scripts, and research MD notes.
- **Haiku = small and mechanical jobs.** Web browsing and search, fetching pages, downloading papers, reading or summarizing files, moving and copying files.
- Workflow for hard tasks: Opus thinks, then hands the plan to Sonnet, Sonnet implements it, then Opus reviews the result if needed.

## The goal and the path check (do this at the start of EVERY new step)

**Goal:** a unified quantum theory of gravity: one consistent framework that contains both quantum mechanics and general relativity. Its precise necessary conditions R1–R8 are in `research/09-precise-qg-statement.md`.

**(User, 2026-12-06: do this check only at a dead end or as a final check, not every step.)** Before starting any new step, answer these questions in `research/10-roadmap-and-path-log.md`:
1. **Does this step move us toward the goal?** Which requirement (R1–R8), or which open problem, does it advance?
2. **Are we deviating?** Is this a detour, such as infrastructure, re-deriving known results, or polishing? If so, is the detour needed, and what does it unlock?
3. **What result do we expect** if the step succeeds, and how does it change our chances?
4. **If we are off the path, switch to the correct path now** and record why.

Opus (thinking only) does this check for major steps; Sonnet records it.

## Independent second opinion (a different brain), required at every decision

Before committing to a path, a method, or a claimed result, get a review from a **fresh, independent** agent: an Opus agent (or a Sonnet agent) with no conversation history, told not to edit anything. Give it only the facts (files, data, the proposed step) and ask it to find the flaws: "Is this the right path? What is wrong with it?"
- Compare its answer with your own understanding.
- **If they agree, proceed.**
- **If they disagree, work out why.** Check the disputed fact in the source or with a test, then proceed on the better-supported option. Record the disagreement and how it was resolved in `research/10`.
- The advisor (which sees the full history) does not count as independent. The second opinion must come from a fresh agent.

## Autonomous mode (user's standing instruction, 2026-12-05)

When the user leaves the work running, for example overnight:
- do not ask the user for decisions; decide using the path check and the second-opinion review
- keep token use low: short messages, and run long jobs in the background
- keep going until the work is done or genuinely blocked
- log everything through Haiku
- **10-minute liveness check.** If a background job, agent or session has produced no result after about 10 minutes, check it:
  - Is the process still alive (`pgrep -a`)?
  - Is its output growing? Run Python with `-u` so output isn't buffered, and print progress.
  - Is it stuck or too slow? If so, kill it **by PID**, not by a `pkill -f` pattern that can match your own shell, then fix and rerun it.
  - Also re-check for failed jobs that need rerunning.
- **Don't overload the machine (16 cores, shared with the user's desktop).**
  - Set `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1` for every Python job.
  - Use at most 12 worker processes in total across all sessions.
  - Launch heavy jobs with `nice -n 19`.
  - Check `uptime` load. If the load average goes above about 20, cut the workers.
- **ALL compute runs on Kaggle, none on the laptop (user, 2026-12-06 09:30; overrides the earlier "light checks locally").** The laptop CPU runs hot and its life matters. Run every Python/mpmath/Arb job, scan and numeric check as a Kaggle kernel (CPU or GPU). Locally only: file edits, git, `lake build`/Lean, Kaggle CLI calls, and trivial one-liners lasting seconds. Subagents must not run compute locally either.
- **If anything unsolved turns up other than the 4D stable-GCB result, tell the user IMMEDIATELY** (label theoretical/verified), before continuing.
- **Offload heavy jobs to Kaggle instead of the user's laptop** (user's instruction, 2026-12-05). The Kaggle CLI is at `~/.local/bin/kaggle` and already authenticated.
  - Never print, copy or upload the credentials file.
  - Workflow: put the script and its inputs in a folder `computations/kaggle/<job>/` with a `kernel-metadata.json`:
    - `id`: `<username>/<slug>` (take the username from `kaggle kernels list --mine`)
    - `code_file`, `language: "python"`, `kernel_type: "script"`
    - `is_private: true`
    - `enable_gpu: true` only if the job uses the GPU (a T4 is available)
    - `enable_internet: true` if it needs `pip install`
  - Run `kaggle kernels push -p <folder>`, then poll `kaggle kernels status <id>` at most every few minutes, then fetch outputs with `kaggle kernels output <id> -p <folder>/out`.
  - Small inputs go inside the script; for large ones, `kaggle datasets create` as private.
  - **GPU helps only float32/float64 array work** (numpy→CuPy/PyTorch, matrix spectra, Monte-Carlo, large linear algebra). High-precision mpmath work is CPU-only: on Kaggle use its CPU cores, or run it locally under the limits above.
  - Kernels are private. Upload nothing personal. Kaggle limits apply (weekly GPU quota; sessions of up to about 9–12 h).
- **Token budget is tight (user, 2026-12-05).**
  - Use as few agents as possible: one independent review per real decision, not per step.
  - Ask agents for reports of 200 words or fewer.
  - Keep messages to the user to a few lines.
  - Don't re-read big files, and use `head`/`grep`.
  - Batch log updates: one Haiku log write per major milestone.
- Keep the context small: give big self-contained chunks to fresh sub-sessions with a compact brief. They pick up from `logs/` and `research/` rather than this conversation's history.

## Proving anything new

0. **Before running ANY computation, Kaggle job, or proof (user, 2026-12-06): first check whether the result is already public.** Search papers (arXiv/INSPIRE), the web, and GitHub repos for the same data, proof or result. Record what you found (even "nothing found") in the log and in `research/10` before launching. Only run it if it is not already available. Also keep a list of what we have proven that is genuinely unsolved/open, and check GitHub for repos working on the same problem.

1. **First check whether it is already proven**: in Mathlib, Physlib, other Lean repos, papers, textbooks and websites. If it is, use and cite that existing proof or source rather than writing a new one.
2. **If we solve a currently unsolved problem, tell the user immediately.** This applies both to a *theoretical* solution (an argument or derivation on paper, not yet in Lean) and to a Lean-verified proof. Label which kind it is. A theoretical solution counts as a claim until it is checked, and it needs to be checked against the literature to make sure it really is open and really is new.
   Report it before doing anything else. State exactly what was proved, how it was checked (`lake build`, no `sorry`, `#print axioms`), and why we believe it is open.
3. Re-deriving a known result (for example, a textbook GR fact) is never "solving an open problem". Say plainly that it is known.

## Work log (always keep updated, written by Haiku)

- Layout: `logs/YYYY-MM-DD/NN-topic.md`, plus `logs/YYYY-MM-DD/README.md`, which is that day's index.
- Every day, log everything:
  - each task and command run
  - each agent launched and what it returned
  - each finding, decision, correction and path check
  - each file created or changed
  - each build or verification result, with the exact output line
  - what we learned, and what is still open
- **Split by size.** Start a new numbered file when the current one passes about 300 lines or 40 KB. Group entries by topic or session.
- At the end of every task, or whenever a meaningful step finishes, hand a Haiku agent (`model: "haiku"`) a complete factual summary, and have it append to that day's log. Haiku starts without context, so the summary must include file paths, results and dates. Log facts only: never claim something was solved or verified unless it was.

## Git and GitHub (user's instruction, 2026-12-05)
- The repository is **public** (made public by the user, 2026-12-06, third-party PDFs included on purpose; nothing deleted): https://github.com/nevil-sanish/quantum-gravity-research (branch `main`).
- **Commit and push after every meaningful step and every new finding**: `git add -A && git commit -m "<what changed>" && git push`.
- Commits are authored as the user, with no Claude trailers.
- **Always work and push on `main`.** No feature branches (overrides the global branch rule for this project).
- **Never lose a finding.** Every finding, check, review verdict and decision goes into the relevant MD files the moment it happens, in both projects (`research/`, `STATE.md`, `logs/`, and the same for `black-hole-information-paradox/`). Then commit and push.
- `.gitignore` excludes dependencies only (`.venv/`, `.lake/`, `__pycache__/`). Everything else is pushed.
- Never commit credentials. The Kaggle and GitHub credentials live outside the repository.

## Layout

- `research/`: numbered topic notes (`NN-topic.md`).
- `papers/<year>-<author>-<topic>/`: one folder per paper, holding the PDF and a `.md` copy.
  - Prefer arXiv LaTeX source for exact equations.
  - Flag OCR or `pdftotext` copies as possibly garbled.
  - Paywalled papers go in `papers/TO_DOWNLOAD.md`, with DOIs checked against Crossref.
- `lean/QuantumGravity/`: Lean 4 + Mathlib project. Build with `lake build`; elan lives in `~/.elan/bin`.

## Rules

- Never cite a DOI, arXiv ID or URL from memory. Verify it first.
- Only use legal free copies of papers: publisher free access, arXiv, author or university pages, public-domain archives. No Sci-Hub or LibGen.
- Lean results count as done only when `lake build` passes with no `sorry`. Report exactly what is proved.
