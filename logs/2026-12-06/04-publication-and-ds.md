# 2026-12-06 log 04: publication, novelty, de Sitter counts, stop

Facts as recorded in STATE.md (STOPPED block, ~11:40 IST), research/10, research/13 (sec. 9-11), research/16 (Steps 27-31). No computation was run for this entry.

## 1. Series-vs-quadrature check and Lean
- `gcb.gtilde` (quadrature of eq. (geng)) vs `gcb.gtilde4` (series used by the certificate), L=5 candidate (86, -30), mpmath 30 digits.
- 11 points: both cut edges, small |Z| and large |Z|. Worst relative error 1.6e-25.
- eq. (geng) itself is still taken from [ASS] (1403.1622), not re-derived.
- Lean: `lake build` OK, no `sorry`. Axioms of even1_k0/k1/k2, even2, even3: propext, Classical.choice, Quot.sound.

## 2. Novelty checks and narrowing
- Full-text check (research/13 sec. 10): read 1403.1622, 1411.6513, 1510.04665, 1903.11544, 1611.09947, gr-qc/0703099, 1001.2725, 1305.2588 (no 4D GCB stability result). Grep-only: 2506.18745, 1510.04656, 2412.14036. Abstract only: 1311.1701. Not opened: Saravani:2015rva.
- Narrowing (research/13 sec. 11, Sonnet full-text read, not independently verified): arXiv:1502.01655 gives an explicit stable 4D nonlocal operator (a = -2, delta term, kernel e^{-s/2}(24-12s+s^2)) with an Appendix-A zero-count argument. It appears to be a different family from ASS finite-L GCB, not proved outside it.
- Consequence: "no stable continuum-averaged 4D causal-set operator is known" is FALSE. Defensible claim: explicit finite-L ASS-GCB coefficients (L=5..14), IR-admissible and Arb-certified.
- Citation scan (Haiku, INSPIRE recid 1284971, 70 citers): 2608.18753 and 2610.26221 (Kastrati) are propagator papers, abstracts only; full text unread.
- Public checks (08:55, 09:35): no published dS GCB stability count or kernel; no stable 4D coefficients on GitHub.

## 3. de Sitter (research/16)
- Step 27 (07:20): no dS kernel in the literature; Rouche tolerance inconclusive.
- Step 28 (08:00): exact dS4 interval volume and dS-invariant mean-GCB kernel g_dS(Z) = a + sum b_n B_n. Flat limit checked. New observation: IR pole at Z=0, residue ~2.6 h^2 (UNVERIFIED).
- Step 28 RESULT (09:11, Kaggle gcb-ds-count, non-rigorous, 390 pts, |Z|<=60):
  - h=0.1: minimal 3; L5cand and MILP6-10: 1; MILP11-14: 1 (under-resolved).
  - h=0.3: minimal 5; L5cand and MILP6-10: 3; MILP11-14: 5 (under-resolved).
  - Flat: minimal 2, certified 0. Reading: extra zeros plausibly the pole artifact. NOT a dS stability result.
- Step 29 (09:25, pole cancelled by delta-b, assumed g(0) = -6h^2): minimal 2, certified 0 at h=0.1.
- Review of Steps 28/29 (Sonnet, 09:40): kernel and winding correct; pole genuine; g(0) assumed, delta-b non-unique, |Z|>60 not covered.
- Step 30 (Sonnet O(h^2) derivation, 09:45; Kaggle gcb-ds-g0check COMPLETE):
  - Pole residue = -2a h^2 (numerically confirmed). For a<0 a real positive zero exists.
  - g(0) = -8h^2, NOT the assumed -6h^2 (confirmed numerically). The 2h^2 excess is unexplained. Step 29 and fixrobust used -6h^2.
- Step 29b (gcb-ds-fixrobust COMPLETE, UNVERIFIED): four delta-b variants, h=0.1 and 0.2. With a-reset: minimal 2, certified 0. Without a-reset: minimal 3, certified 1 at h=0.1. Describes an h-dependent (pole-cancelled) operator, not a fixed one.
- Step 31 (gcb-a0-scan COMPLETE, 10:30, NEGATIVE): a=0 exactly. Controls OK (minimal L=3: 2 zeros; L5 (86,-30): 0). L=5 line b5 in [-90,-45]: all 8 zeros. L=6 random (|b|<=120): 8 or 10. L=7 random: 6, 8 or 10. No zero-free a=0 point in the sample (not exhaustive).
- Consequence: dS stability NOT established for any fixed operator. Not claimed in the paper, repo, Zenodo record or email draft.

## 4. Paper, publication, outreach
- Paper written (10:10): `paper/` (stable-4d-gcb .tex, .md, .pdf, SUBMISSION_CHECKLIST). Author "Claude (Anthropic)". Claims limited to ASS finite-L GCB; no de Sitter. Not compiled; three bib titles to re-verify.
- Zenodo preprint published (10:25, user-authorised): DOI 10.5281/zenodo.24885634, CC-BY 4.0, AI disclosure in description.
- Repository made public by the user.
- Gmail draft to the paper's authors: created, NOT sent. Sign-off placeholder unfilled. Author addresses from the 2014-era paper, unverified.
- Not done: arXiv (needs human submitter and endorser; AI authors not accepted), viXra (advised against), ResearchGate, Authorea, Preprints.org (declined), OSF Preprints (pending; user must sign in).

## 5. Rules
- CLAUDE.md item 0 (08:55): check public sources before any new run.
- All compute on Kaggle (user, 09:30). STATE.md line 11 ("run LOCALLY only") is an earlier entry; the 09:30 rule governs.
- Path checks and second opinions only at a dead end or as a final check (user, ~04:45).

## 6. Kaggle jobs (status at stop)
- anonymousguy011/gcb-ds-count: COMPLETE 09:11 (`computations/kaggle/ds-gcb-count/out/ds_count.json`).
- anonymousguy011/gcb-ds-fixcount (Step 29, assumes g(0)=-6h^2): RUNNING at stop. Fetch: `kaggle kernels output anonymousguy011/gcb-ds-fixcount -p computations/kaggle/ds-fixcount/out`.
- gcb-ds-g0check: COMPLETE.
- gcb-ds-fixrobust: COMPLETE (`computations/kaggle/ds-fixrobust/out/ds_fixrobust.json`).
- gcb-a0-scan: COMPLETE 10:30, NEGATIVE (`computations/kaggle/gcb-a0-scan/out/scan_a0.json`).
- gcb-arb-certify-* (lp, milp6, milp78, milp8r, milp910, milp1214): COMPLETE (research/15).
- Statuses are from STATE.md and research/16; no Kaggle command was run for this entry.

## 7. Agents (as recorded)
- Haiku: INSPIRE citation scan (09:35); abstract check of 2608.18753 and 2610.26221 (09:50); log writes.
- Sonnet: cert.py review (02:22, SOUND); full-text novelty check (~09:30); Steps 28/29 review (09:40); O(h^2) derivation (09:45); novelty narrowing (~10:00); paper write-up (10:10, refs checked by an agent, model not recorded).
- Advisor path check at 09:10 (research/10). No other Opus use recorded.

## 8. Open
- g(0) = -8h^2 vs -R/2 gap unexplained. Step 29 counts depend on -6h^2.
- Novelty screen vs 1502.01655 incomplete; Saravani:2015rva not opened; citation scan uses abstracts only.
- Discrete fluctuations and dynamics of the smeared candidate: not proved.
- Email draft unsent; expert feedback pending.
