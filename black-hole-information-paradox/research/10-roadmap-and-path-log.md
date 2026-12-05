# 10 — Roadmap and path log (black-hole information sub-project)

Each step records a path check: (1) Does it move toward the goal? (2) Are we deviating? (3) What result do we expect? (4) If we are off the path, what is the switch? It also records the independent second opinion and how any disagreement was resolved.

Goal: R7 of `../../research/09-precise-qg-statement.md`, unitary black-hole evaporation (the Page curve). Method: find a precisely stated open sub-problem that is still open according to 2024+ sources, then attack it with derivation, computation and Lean.

---

## Step 0 — Setup (2026-12-05 ~23:35 IST)
- **Toward goal?** Infrastructure only. It is needed so that the attack can be checked.
- **Deviation?** Yes, but a short and necessary one.
- **Lean:** `lean/BHInfo` was created with `lake new BHInfo math` (Lean v4.36.0). Reservoir/curl failed (exit 55), so the Mathlib packages were **reflink-copied from `../lean/QuantumGravity/.lake/packages`** together with its `lake-manifest.json`.
  - A Mathlib import builds from cache: 3984 jobs, success.
  - Do **not** run `lake update` or `lake exe cache get` here.
- **No QuantumInfo / density-matrix Lean library is available locally.** Consequence (advisor point): the Lean core of the attack must reduce to one of these:
  - real or combinatorial inequalities,
  - LP dual certificates,
  - explicit finite sums,
  - graph or contraction arguments.

  Building a von Neumann entropy library would be a detour.
- **Known gate-1 traps (not open):** none of the following is to be attacked or re-proved as "progress":
  - Page's average-entropy conjecture (proved in the 1990s).
  - The Page curve in JT gravity and island set-ups (established 2019).
  - Hayden–Preskill decoding in the Haar model.

## Step 1 — Papers and notes (2026-12-05 ~23:40)
- 20 papers are in `papers/`. Their IDs were verified against arXiv API titles. Hayden–Preskill is pdftotext, so possibly garbled.
- Notes written: 01, 02 (equations with line citations), 03 (settled vs open), 09 (precise sub-questions P0–P5).

## Step 2 — Choosing the attack (2026-12-05 ~23:45)
- **Harvest:** a Haiku grep found about 30 lines stating open questions. The key ones were verified by hand (HHM `:502`, `:507`; AHMST `:840`; Geng `:2202`). Most have no finite-dimensional core.
- **Independent fresh Opus shortlist (blind):**
  1. An exact, all-ε small-corrections bound (Mathur 2009) and its tightness, ~25%.
  2. Hayden–Preskill with a U(1) charge, ~12%.
  3. A quantum-corrected monogamy of mutual information (MMI) for quantum extremal surfaces (QES), ~10%.
  4. A hypergraph or random-tensor-network entropy cone, ~10%.
  5. Non-isometric codes, ~7%.
  6. Greybody-factor QES, <5%.

  Its top pick was 1. That **agrees** with my own preference (P5a), so we proceed.
- **Path check:**
  - *Toward R7?* Yes, modestly. It sharpens the main quantitative no-go about *how* unitarity must be restored, namely that small corrections cannot produce a Page curve.
  - *Deviation?* No. It is not a re-derivation.
  - *Expected result:* an exact bound. Its value to R7 is modest, but it is precisely checkable.
- **Gate-1 check (Haiku arXiv search):**
  - Avery 2011 (1109.2911) gives a finite-ε but non-optimal bound.
  - No tightness result was found, and nothing from 2015–2026 was found.
  - The exact form is therefore partly known. Tightness is unknown.

## Step 3 — Attack result so far (2026-12-05 ~23:50)
See `04-attack-small-corrections.md`. In Lean (no `sorry`; standard axioms only):
- In Mathur's two-state pair model, ΔS ≥ 0 for *any* correction size.
- ΔS > 0 if ‖Λ²‖² < ½.

The decrease needed for a Page curve requires |01⟩ and |10⟩ pair components; numerics confirm this.

**Course correction:** the ε-threshold framing was superseded by the pinching observation, which is stronger. Status: unverified candidate, pending an independent Opus review and a novelty check against Avery, Mathur 1108.0302 and Giddings.

## Step 3 outcome (2026-12-06 ~00:00)
- **Independent Opus review:** PASS-with-caveats on correctness, and NOT NEW. ΔS ≥ 0 in the two-state model is an elementary cq-state fact.
- **Do I agree?** Yes. I checked this myself: c′ is a z-copy of b′, so ρ_{B b′} is classical on b′ and conditional entropy is ≥ 0. No disagreement to resolve.
- **Path check:** the candidate is closed. Continuing to polish it would be a detour.
- **Correction (advisor, verified in the Avery text, lines 941–944):** Avery's "decrease at ε ≈ 0.02" only means his bound k_ε stops excluding a decrease there. He gives no decreasing state. Nothing needs reconciling.
- **Next step, to be decided by a path check at the start of the next session; do not default:**
  - (A) The optimal ε-bound in the 4-dim pair model. This fails filter (a): no paper states it as open. Its R7 value is modest.
  - (B) Run the gate-1 2024–2026 check on shortlist #2 (Hayden–Preskill with U(1) charge) and #3 (quantum-corrected MMI for QES). These were never checked. The task asked for about 5.

  B is preferred: it is the missing process step, and it may give a target that is genuinely stated as open.
