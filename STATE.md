# >>> STOPPED / HANDOFF (2026-12-06 ~11:40 IST, user asked to stop and save) <<<
- **Result:** stable 4D GCB operator (ASS family, L=5 (b4,b5)=(86,−30), certified family L=6–14): Arb-certified zero-free, Lean-checked IR identities, continuum-average only. NOT a classical proof, NOT QG. Novelty narrowed: arXiv:1502.01655 has a different stable 4D nonlocal operator (research/13 §10–11).
- **Published:** Zenodo preprint https://doi.org/10.5281/zenodo.24885634 (user-authorised, creator "Claude (Anthropic)"); paper in `paper/` (tex, md, pdf, SUBMISSION_CHECKLIST). Repo is PUBLIC (user decision). arXiv NOT submitted (needs human submitter+endorser; AI authors refused); viXra/ResearchGate/Authorea/Preprints.org declined; OSF Preprints pending (user must sign in at osf.io; pane was hidden).
- **Email:** user sent to Sorkin (auto-reply: unmonitored, redirects research to Fay Dowker). A new Gmail DRAFT to f.dowker@imperial.ac.uk (verified on Imperial profile) is waiting for the user to send; sign-off "[your name]" to fill.
- **dS (research/16 Steps 28–31), NOT claimed anywhere:** IR pole residue = −2a h², g(0)=−8h² (not −6h²); fixed-operator dS has a real positive zero (a=0 scan negative); pole-cancelled h-dependent operator: minimal 2 zeros, certified 0 (robust over δb choices) — unverified.
- **11:45 user said STOP everything; Kaggle CLI now reports "authentication required" (needs `kaggle auth login` by the user), so I could not stop gcb-ds-fixcount from here: stop it on kaggle.com (Your Work → running session → Stop) if still running.**
- **Compute rule (user):** ALL compute on Kaggle, none on laptop (CLAUDE.md). Kaggle job `anonymousguy011/gcb-ds-fixcount` was still RUNNING at stop (assumes g(0)=−6h², secondary); fetch: `kaggle kernels output anonymousguy011/gcb-ds-fixcount -p computations/kaggle/ds-fixcount/out`. All other jobs done and recorded. No local background processes, no waiters.
- **Next (if resumed):** expert feedback on the email; OSF upload; fix g(0) −8h² vs −R/2 gap; finite-region (Belenchia W1) dS kernel; discrete-level fluctuations; compile LaTeX and verify 3 bib titles.

# >>> START HERE (2026-12-06 02:20 IST) <<<
- **User rule (2026-12-06 ~04:45):** no per-step path checks or second opinions; only at a dead end. Light compute locally (nice -n 19, OMP_NUM_THREADS=1); only heavy jobs to Kaggle. Keep recording in MD files.
- **[SUPERSEDED 09:30: all compute now on Kaggle, see CLAUDE.md] Run LOCALLY only (user, 2026-12-06).** No cloud sessions; `CLOUD_SETUP.md` is unused. Heavy jobs: Kaggle CLI or local under the CLAUDE.md limits.
- **Model use:** Sonnet for nearly everything (reviews too); Haiku for chores/logs; Opus only if Sonnet fails.
- **Step 26 (research/16):** curvature. Crude constant-shift model (−R/2 universal, 1510.04665): dS sign adds no unstable zeros to any certified GCB (L5–L14), minimal keeps 2. UNVERIFIED. Step 27: no dS kernel in the literature; Rouché tolerance ~r² inconclusive; AdS zero = continuum ξ=1/2 coupling below the BF bound (shared by all GCBs, not a defect). Next: derive the dS-invariant mean GCB F(Casimir) from exact dS interval volumes.
- **Latest result:** the L = 5 stable 4D GCB candidate is **certified with interval arithmetic** (exactly 0 zeros; Kaggle ALL_PASS). See the top of `research/12`.
- **Next:**
  1. ✅ cert.py review: SOUND (Sonnet, 02:22).
  2. ✅ (GCBCandidate.lean) Formalize the IR-identity check and the certified statement's structure in Lean (`lean/QuantumGravity`).
  3. ✅ (draft) Write up the result (`research/13-result-stable-4d-gcb.md`).
  4. ✅ proxy: candidate std ≈ 3.4–4× minimal (research/13). Heavy jobs → Kaggle only (user, 02:23).
  5. ✅ Step 15 (research/14): smeared (ε) mean spectrum = same g̃ with Z rescaled ⇒ candidate zero-free for all ε (App. dampFluct of 1403.1622; identity checked to 1e-49). Step 16 (Kaggle MC): smeared fluctuations damp like N^-0.6–0.7 for both; candidate std ≤ minimal for N≥4000 (proxy, research/14).
  6. Step 17 (research/15): chose D2 = analytic stability criterion (linear half-plane sufficient condition along the cut, LP, min-|b|). Results (UNVERIFIED): Im-sign criterion impossible at L<=6; quadrant criterion (Re<0 or Im<0 on cut) holds at candidate; LP gives max|b| 90.2 (L5), 89.8 (L6), N=0 by cut_count; Lean SlitCriterion.lean (pointwise lemma). MILP: L6 point max|b| 32.4, N=0 (cut_count), UNVERIFIED; Arb-certified W=0 for LP5, LP6, MILP6 (L6, max|b| 32.4). Arb-certified W=0 also MILP7 (max|b| 17.5), MILP8 (max|b| 10.3, fluct proxy ~0.6x minimal). Arb-certified L9 (6.67), L10 (4.85), MILP8r (Lean exact IR). Novelty: not found (shallow). Smeared proxy MILP8r ~0.57x minimal. Arb-certified through L=14 (max|b| 2.15); decay fit inconclusive; INSPIRE novelty not found. 1510.04665 = curvature −R/2 universality (no overlap); the "universal 4D instability" claim is an unreviewed web essay about the minimal operator on hypergraphs, no conflict (research/15 step 25). Next: correctly normalized infinite family + Rouche; write-up. BH sub-project still paused.
- The BH sub-project is paused (resume point in its STATE.md).

# STATE — read this first after a context reset

Last updated: 2026-12-05 ~23:25 IST. It is short on purpose. For the details, follow the links.

## Goal and method
- **Goal:** a unified quantum gravity theory, meaning one equation or framework E that passes the necessary conditions R1–R8 in `research/09-precise-qg-statement.md`. The candidate "single equations" (the gravitational path integral, Wheeler–DeWitt) already exist; they fail at the Planck scale. See `research/10`.
- **How we work:** `CLAUDE.md`. Key points:
  - Model roles: Opus thinks only; Sonnet writes code and docs; Haiku handles web and file chores and writes the log.
  - Run a path check at every step, logged in `research/10-roadmap-and-path-log.md`.
  - Get an independent fresh-agent second opinion before every decision.
  - Report anything newly solved immediately, labelled theoretical or verified.
  - Write each completed proof in Lean.
  - Overnight mode is autonomous: no questions, low token use, a 10-minute liveness check on jobs, and kills by PID only.
- **Full history:** `logs/2026-12-05/` (README index plus files 01–05).

## What exists
- `research/01–12`: the literature notes, the precise QG statement (09), the roadmap and path log (10), the scorecard of 7 candidates (11), and the current attack (12).
- `papers/`: 61 paper folders, each with a PDF and a `.md` copy (arXiv LaTeX where available). 11 papers are still missing (`papers/TO_DOWNLOAD.md`).
- `lean/QuantumGravity/`: Lean 4.36 and Mathlib. `lake build` passes with no `sorry`.
  - `Schwarzschild.lean`: Ricci = 0. This already existed elsewhere in Lean, so it is a re-derivation.
  - `Kretschmann.lean`: K = 12 rs²/r⁶, derived from the metric. Textbook value.
  - `Statements.lean`: the R2, R4 and R5 predicates with two-sided sanity checks.
  - `CausalSetStability.lean`: Lemma A (see below).
  - Shell: elan is at `~/.elan/bin`. The user's fish shell needs `fish_add_path ~/.elan/bin`.
- `computations/causal-set-stability/` with venv `computations/.venv` (mpmath, python-flint, numpy). Run with `python -u`, not `-I`.

## Current attack (step 13): a stable 4D causal-set d'Alembertian
- **Open problem** (Aslanbeigi–Saravani–Sorkin, arXiv:1403.1622): find IR-admissible 4D GCB coefficients whose spectrum g̃(Z) has no zeros off Z = 0. The full statement and progress log are in `research/12`.
- **Done:**
  - The reproduction gate passed 14/14 (minimal 4D has 2 zeros; minimal 2D has 0).
  - An exact fast series for g̃ in 4D.
  - L = 4 scan: 2–9 zeros, no stable point. The apparent zeros-0 points were artifacts.
  - An independent Opus review gave an exact cut formula, N = Θ/π − 1.
  - **Lemma A:** a > 0 ⇒ unstable. It is elementary, not found in the literature, and does not solve the problem.
- **Cut-method results (sub-agent, ~23:50):**
  - The gate passed (identity and counts).
  - **L = 5 has N = 0 points**: 64 grid points in a strip b₄ ∈ [68, 128], b₅ ∈ [−44, −24], with the best at (86, −30).
  - A high-dps independent recount gives N = 0, and Re g̃ < 0 at every Im-zero (−0.865).
  - NM optimum: f = −0.956 at (86.27, −30.20).
  - L = 6 was not done (local CPU stopped; a Kaggle job if needed).
  - **UNVERIFIED CANDIDATE**: see the box at the top of `research/12`.
  - Pending: roots.py, a keyhole check, independent review, a novelty check, an Arb certificate.
- **If a stable choice appears:** label it an "unverified candidate observation", tell the user, then require two-method agreement, an Arb-certified check, and a novelty check.

## Honest status
**UNVERIFIED CANDIDATE (23:40):** a stable 4D GCB operator at L = 5 (b₄ = 86, b₅ = −30). Two independent counting methods give 0 unstable zeros, across a whole region of 64 points. Review, novelty check and certification are pending. Details at the top of `research/12`.
**NOVELTY NARROWED (10:00): arXiv:1502.01655 already has a stable 4D nonlocal causal-set operator (different family); our claim = only the ASS finite-L GCB family (research/13 §11).** **Open-problem status (corrected 2026-12-06):** a stable 4D GCB operator (L=5 and a certified L=6–14 family) is an Arb-certified, Lean-checked-IR, continuum-average result (research/13). It is NOT a classical proof and NOT a QG theory; novelty screen was abstracts only; discrete-operator stability not shown. Lemma A is a small elementary observation.
- `black-hole-information-paradox/`: a parallel sub-project, started 2026-12-05, with its own CLAUDE.md, STATE.md, research, papers, lean and logs.

## Resume point (23:46, tokens ran low)
- Pending: an independent Opus review of the L = 5 candidate (it started ~23:39; its output was not collected before the session paused). **If it's lost, rerun one fresh Opus review with the same brief** (try to break: IR equations, large-|Z| series precision, zeros near the cut or 0, the continuum-vs-discrete caveat).
- `roots.py 5 86 -30` may still be running (PID 24131), with output in `computations/causal-set-stability/roots_L5_86_m30.log`.
- Then do an Arb-certified zero-free check, and if everything passes, formalize the IR-equation check in Lean.
- The BH sub-project (`black-hole-information-paradox/STATE.md`) is waiting on its own Opus review.
- Heavy compute goes to Kaggle only; the laptop is kept light.

- 2026-12-06 08:55: public-availability check done for dS zero count (nothing public; see research/10). CLAUDE.md rule added.

## dS count RESULT (09:11): Kaggle done, NOT a clean stable count (all operators gain zeros; certified = minimal − 2; extra zero likely IR-pole artifact). See research/16 Step 28 RESULT. Do not claim dS stability. Novelty full-text check: no pre-emption (research/13 §10).

## Handoff (2026-12-06 08:55, partly superseded)
- Kaggle job `anonymousguy011/gcb-ds-count` (dS zero count) running since 03:30 IST; fetch with: kaggle kernels output anonymousguy011/gcb-ds-count -p computations/kaggle/ds-gcb-count/out. If past ~12h or failed, rerun reduced locally (nice -n 19, OMP_NUM_THREADS=1).
- On result: record in research/16, STATE.md, logs; commit and push.
- No background agents or waiters survive a new session. Reboot killed earlier ones.
- Open: L=11,13 grid-only (not Arb-certified); coefficient-decay trend; final Opus review + path check; check public sources before any new run (CLAUDE.md item 0).
