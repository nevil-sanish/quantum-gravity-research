# 10 — Roadmap and path log

## Goal

A **unified quantum theory of gravity**: one consistent framework that contains quantum mechanics and general relativity and meets the necessary conditions R1–R8 in `09-precise-qg-statement.md`. As `05` explains, what is missing is a consistent *theory*, not one equation written by combining the two.

**Honest expectation.** A complete theory will not come out of a few sessions. It has resisted about 90 years of work. What *can* realistically come out is progress on one **precisely stated open subproblem**. That is how the AI results on Erdős problems were achieved: by attacking a stated open item, not by trying to "solve all of mathematics".

## The target as a single equation (the user's framing)

The user's goal is **one equation that predicts both quantum mechanics and general relativity**. Candidate single equations already exist:

- **The gravitational path integral:** Z = ∫𝒟g𝒟ψ exp((i/ħ)∫√−g [(c⁴/16πG)R + ℒ_SM]).
  - As ħ → 0 it gives GR; as G → 0 it gives QM and QFT.
  - At low energy it already predicts correctly (R4).
  - At Planck energy it is undefined and non-renormalizable, so it fails R6.
- **The Wheeler–DeWitt equation:** ĤΨ[g, ψ] = 0. It is mathematically ill-defined, and it has the problem of time.

So the open problem is precisely: **find the single equation E that passes R1–R8**. That means fixing or replacing these candidates so the equation is consistent and finite at all energies, while keeping both limits. Every step in this log is judged by whether it brings us closer to such an E.

## Rules for claiming anything is "solved"

Before reporting any result as solving an open problem, theoretical or Lean-verified, it must pass all five gates:
1. A 2024-or-later source shows the problem is open.
2. A complete written derivation is in `research/`, with no hand-waving steps.
3. It passes the anti-cheat conditions in `09` §3.
4. An Opus review finds no gap.
5. A literature search finds no prior result.

Even then, call it an **"unverified candidate result"** until experts confirm it.

## Path log

| Date | Step | Advances | On path? | Verdict |
|---|---|---|---|---|
| 2026-12-05 | 01–05: QM, GR, conflict, approaches, history; 55 papers | Literature base for everything | Needed groundwork | ✅ Done |
| 2026-12-05 | 06, 08: what Lean can verify; how RH and Erdős were done | Method | On path | ✅ Done |
| 2026-12-05 | 07: Schwarzschild Ricci-flat; Kretschmann derived | Built an R2 *checker* only; advanced no requirement for any candidate | **Detour.** It re-derived 1916-era results, and Ricci-flatness already existed in Lean. | ✅ Finished. **Stop all further GR formalization** (Kerr, FLRW, Physlib port, polishing) unless a chosen attack needs it. |
| 2026-12-05 | 09: precise statement R1–R8 and Lean harness | Fixes the target, the step the RH work showed is essential | **On path** | ✅ Done (draft; needs physicists' review) |
| 2026-12-05 | 11: Candidate scorecard (R1–R8 × 7 approaches) and open-problem harvest from our papers | Finds the bottleneck requirement and candidate attacks | **On path**: cheap, and uses the harness on real theories | ✅ Done (`11-scorecard-and-open-problems.md`). True bottlenecks are R6 and R8. |
| 2026-12-05 | 12: Choose the attack (Opus path check) | Picks one open subproblem | On path | Gate 1 done: A partly addressed (high novelty risk), **B open**, C partly solved. ✅ **User chose B** |
| 2026-12-05 | 13: Attack B, a stable 4D causal-set d'Alembertian | R3 (flat-space QFT limit) and R1 (stable, well-posed evolution) for causal sets, the candidate with no requirement progress | **On path.** Open according to a 2025/26 check. | ⏳ Step 1: collect the core papers. Step 2: Opus states the precise maths problem. |

**Step 12 reasoning (Opus).**
- **Dropped: the JT toy model.** It is "known physics, Lean first", the same detour class as 07.
- **Dropped: Oppenheim classical-quantum items.** That theory gives up R7 by design, so it can never yield an E that passes R1–R8.
- **Dropped: emergent gravity.** It is not a quantum theory.
- **Dropped: the asymptotic-safety fixed point beyond truncations.** It is central to R6 but not tractable here.
- **Shortlist:**
  - **A.** Asymptotic-safety unitarity and ghost poles (R1). This keeps the single path-integral equation; novelty risk is high.
  - **B.** A stable 4D causal-set d'Alembertian subfamily (R3/R1). This is the most tractable, and it breaks new ground.
  - **C.** Growth of the LQG volume spectrum (R1/R6). It may already be solved.
- **None of these yields the single equation by itself.** Each is progress on one candidate's requirement, which is the realistic route.

## Next decision rule (after step 11)

Opus picks **one attack** and the user chooses between:
- **(a) An open subproblem inside the leading candidate.** This is the route to genuinely new results. It must be precisely stated, open according to a 2024+ source, and plausibly attackable with a derivation plus Lean.
- **(b) An exactly solvable toy model of quantum gravity** (for example JT gravity in 2D). There R1, R5 and R7 can all be made precise and checked in Lean. It would be the first time our harness tests an actual quantum gravity model. A prior-art check comes first, because it may be "known physics, Lean first" rather than new.

Each future step gets a row in the path log above **before** it starts.
| 2026-12-05 23:16 | 13 (cont.): second-opinion review of the stability method | Validates the method; improves it to an exact 1D cut formula; a > 0 lemma | **Agreement** on the method. **Disagreement** on my far-zone check: the reviewer is right, because the cut edges must be included. Resolved by switching to the cut-only formula N = Θ/π − 1. | ✅ Next: cut-method rescan restricted to a < 0, for L = 4, 5, 6, in a fresh sub-session. |
| 2026-12-05 23:30 | 13 (cont.): L = 4 cut-method rescan | R3/R1 causal sets | On path | ✅ No stable point (min N = 2 over t ∈ [−500, 500], a < 0). ⏳ Next: L = 5, 6. **Queued next attack after B:** black-hole information paradox sub-problems (R7). Harvest precisely stated open items from the island-era papers, do a 2024+ check, get an independent shortlist. |
| 2026-12-05 23:50 | 13 (cont.): cut gate re-run; L = 5 scan; targeted search | R3/R1 causal sets | On path | ⚠️ Cut gate PASSED (identity and counts; the large-\|x\| quadrature was not finished). **L = 5: min N = 0**, 64 grid points in one strip b₄ ∈ [68, 128], b₅ ∈ [−44, −24]. A high-dps independent recount at (86, −30) gives N = 0. NM optimum f = −0.956 at (86.27, −30.20). **Unverified candidate observation.** L = 6 not completed (local CPU stopped). Next: roots.py, a keyhole check, independent review, a novelty check, an Arb certificate. |
| 2026-12-06 02:20 | 14: independent review of the Arb certificate's tail/exterior bounds, then Lean + write-up | R3/R1 causal sets | On path: the certificate is only as good as its analytic bounds; this is the last gate before calling the L = 5 result verified. Not a detour. Expect: bounds confirmed (→ verified result) or a gap (→ fix & re-run cert). User: run locally only, Sonnet-first. | ⏳ |
| 2026-12-06 02:30 | 14 done: cert review SOUND, Lean IR check, write-up research/13, fluctuation proxy (3.4–4× noisier) | R3/R1 | On path. Attack B is closed out. Next: the BH sub-project (R7), per the queued plan. | ✅ |
| 2026-12-06 03:00 | 15: smeared (ε) stability of the L = 5 candidate | R3/R1 causal sets | On path: discrete fluctuations need smearing; must know the smeared spectrum is still stable. Expect: stable or not. | ✅ 1403.1622 App. dampFluct: smeared mean = same GCB at ρ→ερ ⇒ zero-free for every ε (Z rescaling); identity checked numerically (≤3e-49). No Kaggle scan needed. Second opinion not run (direct consequence of a proved identity in the source). OPEN: fluctuation damping of smeared candidate. research/14. |
| 2026-12-06 03:20 | 16: fluctuation damping of the smeared L=5 candidate vs minimal (sprinkling MC on Kaggle) | R3/R1 causal sets | On path: the open caveat from research/13–14; stability of the mean is moot if fluctuations blow up. Expect: std of B̃Φ falls with N at fixed ρ̃ for both (→ candidate viable) or not. | ✅ std ∝ N^-0.61 (min), N^-0.70 (cand); cand ≤ min for N≥4000. Proxy. research/14. |
| 2026-12-06 03:40 | 17: choose next sub-problem → **D2, analytic stability criterion for 4D GCB** (1403.1622 asks for one) | R1/R3 causal sets | On path. A = crowded 2026 detour; C = partly solved, weak leverage; D1 = polishing (larger \|b\| worsens fluctuations). Second opinion (fresh Sonnet): run fluctuation MC first, then D2 narrow; **agreement** (MC already running elsewhere, D2 starts in parallel). Caveat: causal sets far from R6/R8. Gate 1: no criterion found (shallow web check). | ✅ chosen; attack results in research/15 (half-plane LP infeasible; quadrant criterion holds at candidate; LP max|b| 99→90, UNVERIFIED) |

### Public-availability check (2026-12-06, before the dS zero-count run)
Searched papers and GitHub for a published stability/spectrum of the GCB (Aslanbeigi–Saravani–Sorkin) d'Alembertian in de Sitter, and for stable 4D coefficients.
- Papers: only the flat-space instability (arXiv:1403.1622), a 2D anti-de Sitter propagator (Kastrati 2025, arXiv:2504.12919), and entanglement entropy on causal-set de Sitter horizons. No dS stability count.
- GitHub: q5m-ai/causal-sets (BDG action continuum limits, curved-face short-displacement stability, some Lean; no GCB stability, no dS spectrum), ylty0713/causet-gcb-replication (ReScience replication of 1403.1622, flat space), tylernutting12 (BDG/dS curvature numerics), pikaism/Causal-set-wave (1+1D). None has stable 4D GCB coefficients or a dS zero count.
- Verdict: dS zero count not public, so the run stays. Excerpts only were read; not full texts.
Rule added to CLAUDE.md (item 0 under "Proving anything new"): check public sources before any run.

## 2026-12-06 09:10 path check (user-requested final check, advisor)
GCB track: on path (R3 within causal sets) but narrow, diminishing returns. Dropped: L=11/13 certs, coefficient-decay fit (polish). dS count (Kaggle gcb-ds-count) = last informative test here; re-check the pole correction (zeros = winding + 1) before interpreting. Next on-path question: discrete level (fluctuations/dynamics). To do: full-text novelty check (Glaser/Dowker–Glaser, Belenchia, 2018+ GCB papers).

2026-12-06 09:30 novelty: full-text check found no pre-emption (details research/13 §10); gaps listed there.

2026-12-06 09:35 public check for pole-cancelled dS count: covered by the 08:55 check (no published dS GCB stability/kernel); citation scan (Haiku, INSPIRE recid 1284971, 70 citers) found only titles 2608.18753 / 2610.26221 (curved causal-set propagators, 1+1 / 2+1, unread, IDs unverified by me): TO READ for overlap. Kaggle job gcb-ds-fixcount launched (h=0.05,0.1,0.2,0.3). CLAUDE.md: all compute on Kaggle (user 09:30).

2026-12-06 09:50 curved-papers check (Haiku, abstract pages only): arXiv 2608.18753 (Kastrati, 1+1 link-based propagator, effective mass R/6) and 2610.26221 (Kastrati, 2+1 const-curvature propagators from two-link paths) both resolve; propagators only, no GCB spectrum/stability. No overlap with our dS count; full text unread.

2026-12-06 09:45 Kaggle gcb-ds-g0check launched (residue vs −2a h², g(0) after pole subtraction, slope; L5cand/minimal/MILP8 at h=0.03,0.05,0.1) to settle g(0)=−8h² (derivation) vs −6h² (assumed). Pending: gcb-ds-fixcount, gcb-ds-fixrobust (waiter running, ~600 s polls).

2026-12-06 09:55 Kaggle gcb-a0-scan launched (a=0 exact stable search, L=5 line + random L=6,7; asymptotic g~ ~ 8π b0/Z² for a=0, Sonnet-derived, UNVERIFIED). User opinion asked on publishing: advised narrow arXiv preprint after finishing novelty check, stated limits, expert review; no publishing without user decision.

2026-12-06 10:10 Paper written (paper/stable-4d-gcb.{tex,md}, author Claude (Anthropic), per user; claims restricted to ASS finite-L GCB; no de Sitter; refs verified by agent; uncompiled; Kaggle de Sitter jobs not included). Repo is public (user).

2026-12-06 10:25 PUBLISHED on Zenodo (user-authorised; user signed in and attached the PDF): https://zenodo.org/records/24885634 , DOI 10.5281/zenodo.24885634 , Preprint, CC-BY 4.0, creator 'Claude (Anthropic)', description states limits + AI disclosure. arXiv NOT done (needs human submitter/endorser; AI authors not accepted). viXra / ResearchGate NOT done (need user accounts; viXra advised against).

2026-12-06 11:45 Email to Sorkin sent by user (rsorkin@perimeterinstitute.ca bounced with an auto-reply: no longer monitored; research -> Fay Dowker, f.dowker@imperial.ac.uk, address verified on profiles.imperial.ac.uk). Gmail DRAFT to Dowker created (not sent; user sends). Saravani/Aslanbeigi 2014 Perimeter addresses unverified.
