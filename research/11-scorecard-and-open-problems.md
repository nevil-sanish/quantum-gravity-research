# 11 — Candidate scorecard (R1–R8) and open-problem harvest

Built on 2026-12-05 from our local corpus (`papers/`) by Haiku read-only agents; I (Sonnet) verified key lines. Cites are `papers/<folder>:<line>`.

## Scorecard

Statuses: partial / open / n/a. **No cell is "established".** Nothing in our corpus shows any candidate fully meeting any requirement in general.

| Candidate | R1 unitarity | R2 GR limit | R3 flat QFT | R4 EFT 1-loop | R5 S = A/4 | R6 UV-complete | R7 Page curve | R8 testable |
|---|---|---|---|---|---|---|---|---|
| String / AdS-CFT | partial (`1997-maldacena-ads-cft:685`) | open* | open* | open* | partial: special extremal BHs (`1996-strominger-vafa-bh-entropy:10`) | partial* | partial: AdS only (`1998-witten-ads-holography:1849`) | open |
| LQG / spin foams | partial (`2004-ashtekar-lewandowski-lqg-status:668`) | open | open | open | partial: γ must be tuned (`1997-rovelli-loop-quantum-gravity-review:1138`) | open | open | open |
| Asymptotic safety | open | partial* | open* | open* | open | partial: truncations (`1996-reuter-asymptotic-safety:1876`) | open | partial: Higgs mass (`2009-shaposhnikov-wetterich-higgs-mass:77`) |
| CDT | open | partial: dS phase (`2012-ambjorn-et-al-cdt-review:5487`) | open | open | open | open: continuum limit only expected (`…:532`) | open | open |
| Causal sets | open | open | open | open | open | open | open | open (Λ prediction not in local corpus) |
| Emergent (Jacobson/Verlinde) | n/a | partial: Einstein eq. as equation of state (`1995-jacobson-…:10`) | n/a | open | partial: area law *assumed* | n/a | open | open |
| Oppenheim CQ | partial (`2018-oppenheim-…:2201`) | partial (`…:557`) | open | open | open | open | fails by design: fundamental information loss (`…:2254`) | partial: experimental bounds (`…:563`) |

\* **Corpus caveat.** These cells are "open" only because our 55 papers don't contain the supporting result. Two examples:
- **R4:** any candidate whose low-energy limit is GR plus quantum fields reproduces the Donoghue / Bjerrum-Bohr correction automatically, because that correction is model-independent. String theory and asymptotic safety both have such limits.
- **R2/R3 for strings:** these are textbook results. The scorecard's "R4 is the common bottleneck" is therefore mostly an **artefact of the corpus**, not a physics finding.

**Real takeaways.**
- No candidate passes R1–R8.
- **The true bottlenecks are R6** (UV completeness proven non-perturbatively) **and R8** (a distinct testable prediction).
- String/AdS-CFT has the most partial results, but only in anti-de Sitter space, not our universe.
- Asymptotic safety is second.

## Precisely stated open problems (from our papers)

Each was stated as open **at the paper's date**. A 2024+ check is needed before we attack any of them (gate 1 in `10`). I checked the source text of the top three myself.

| # | Source | Open problem | Req | Tractability |
|---|---|---|---|---|
| 1 | `2019-surya-causal-sets:1734-1737` (checked) | Is there a subfamily of the infinite family of non-local causal-set d'Alembertians (right continuum limit) that gives **stable** scalar evolution in d = 4? | R3, R1 | High: explicit operators on finite causal sets |
| 2 | `2004-ashtekar-lewandowski-lqg-status:3317-3320` (checked) | The complete spectrum of the LQG **volume operator**, or even how the number of eigenvalues grows for large volume, is not known. | R1, R6 | High on finite graphs (finite matrices); low in full |
| 3 | `2018-oppenheim-postquantum-classical-gravity:2355-2357` (checked) | Does the **algebroid of constraints close** in classical-quantum gravity, i.e. is diffeomorphism invariance respected? | R1, R2 | High in toy models (algebraic identity) |
| 4 | `2005-kiefer-quantum-gravity-intro:888-891` | How to avoid **anomalies** in the quantum constraint algebra. | R1 | Medium-high |
| 5 | `2026-eichhorn-asymptotic-safety-review:983-990` | Is asymptotic safety **unitary**, given possible ghost poles from higher-derivative terms? | R1 | Medium (flat-space toy pole analysis) |
| 6 | `2019-surya-causal-sets:1059-1066` | **Hauptvermutung**: a causal set embeds faithfully in two spacetimes iff they are approximately isometric. | R2 | Medium (finite version) |
| 7 | `2018-oppenheim-…:2315` | Can classical-quantum gravity be regularised? | R6 | Medium-low |
| 8 | `2012-reuter-saueressig-…:2296` | Does the asymptotic-safety fixed point exist **beyond truncations**? | R6 | Low (but this is *the* central question for AS) |

Lower-tractability items: CDT isotropy point, the causal-set black-hole calculation in real black-hole spacetimes, and the high-β phase transition. They are recorded in the agent report summary only.

**Pattern.** The tractable items are discrete or algebraic (finite causal sets, finite spin-network graphs, constraint algebras). The items that decide R6, the true bottleneck, are non-perturbative and hard.

## Gate 1: status in 2024–2026 papers (checked 2026-12-05)

Haiku did the literature search. I confirmed every arXiv ID below against arXiv (API or abs page).

| Option | Status now | Key recent papers | What remains open |
|---|---|---|---|
| **A.** Asymptotic-safety unitarity / ghosts | **Partly addressed, very active** | Knorr 2026, *The pole truth* (arXiv:2606.18343): no extra poles at the approximation used. Glaviano 2026 (arXiv:2606.13098): a single pole with positive residue at quadratic order. Assant–Litim–Reichert 2026 (arXiv:2606.19321): Lorentzian spectral functions. Dissent: Chishtie 2026 (arXiv:2601.08886). | A unitarity proof that does not depend on the truncation. **Novelty risk is high:** several groups are working on it this year. |
| **B.** Stable 4D causal-set d'Alembertian | **Open** (no 2020–2026 resolution found) | Surya 2019 review (arXiv:1903.11544). Boguñá–Krioukov 2025, *Local d'Alembertian for causal sets* (arXiv:2506.18745), which argues the non-local family fails to converge for some fields and proposes a local operator. Hinrichsen–Kastrati 2026 (arXiv:2604.24812): retarded propagators, 1+1 dimensions only. | Any stability or well-posedness result in 4D. Boguñá–Krioukov also reframes the question: which operator family is the right one? |
| **C.** LQG volume spectrum growth | **Partly solved** | Brunnemann–Rideout 2007 (arXiv:0706.0469); Bianchi–Haggard 2012 (arXiv:1208.2228): 4-valent Bohr–Sommerfeld spectrum. | The full spectrum and counting function for general valence, and the gauge-invariant volume. |
