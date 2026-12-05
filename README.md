# Unsolved problem: unifying quantum mechanics and general relativity

**Goal:** research the problem of quantum gravity, collect the primary literature, and set up Lean 4 so any mathematical claim we make can be machine-checked.

**Honest framing.** This is one of the hardest open problems in physics. Thousands of researchers have worked on it for about 90 years. Lean can certify the *mathematics* of a proposal. It cannot certify that the proposal is how nature works; only experiment can do that. See [research/06-what-lean-can-verify.md](research/06-what-lean-can-verify.md).

## Research notes (`research/`)

| File | Contents |
|---|---|
| [01-quantum-mechanics.md](research/01-quantum-mechanics.md) | QM equations in historical order: Schrödinger, Heisenberg, Born, uncertainty, Dirac, Klein–Gordon, path integral, QFT, renormalization, Standard Model, Hawking/Unruh |
| [02-general-relativity.md](research/02-general-relativity.md) | GR: metric, curvature, Einstein field equations, geodesics, Schwarzschild/Kerr/FLRW, ADM, singularity theorems, black-hole thermodynamics, tests |
| [03-the-conflict.md](research/03-the-conflict.md) | Exactly why they clash: non-renormalizability, background dependence, problem of time, information paradox, singularities, semiclassical gravity, Λ problem; what a solution must do |
| [04-approaches.md](research/04-approaches.md) | Every major attempt: strings/M-theory, AdS/CFT, LQG, Wheeler–DeWitt, asymptotic safety, CDT, causal sets, emergent gravity, Penrose collapse, Oppenheim's classical-quantum gravity; comparison table |
| [05-history-einstein-hawking.md](research/05-history-einstein-hawking.md) | What Einstein and Hawking actually attempted, a timeline, and corrections to common assumptions |
| [06-what-lean-can-verify.md](research/06-what-lean-can-verify.md) | What Lean can and cannot prove here; a ladder of formalization targets; Physlib status |
| [07-target-1-schwarzschild-vacuum.md](research/07-target-1-schwarzschild-vacuum.md) | Lean target 1: Schwarzschild is Ricci-flat (done) |
| [09-precise-qg-statement.md](research/09-precise-qg-statement.md) | Draft precise statement of the QG problem: 8 necessary conditions (R1–R8), status of each, known non-solutions that must fail, open questions for physicists |
| [08-how-ai-solved-math-problems.md](research/08-how-ai-solved-math-problems.md) | How the 2026 Riemann Hypothesis Lean proof, the Erdős problems, the Equational Theories Project and strong PNT were done and verified; repo links; how we copy the workflow |

## Papers (`papers/`)

Each downloaded paper has its own folder: `papers/<year>-<author>-<topic>/` holding the `.pdf` and a `.md` copy.
- **arXiv papers:** the `.md` contains the authors' **original LaTeX source**, so equations are exact. The raw source archive is kept as `*-source.bin`.
- **Scanned papers** ('t Hooft–Veltman 1974): the `.md` is OCR text, and equations may be garbled. It is flagged inside the file.
- **Einstein 1915 / 1916:** `.md` copies made from Wikisource, with LaTeX math.
- **Classic papers found free online** (12 folders). Each `.md` is `pdftotext` or OCR text, flagged as possibly garbled. Each file records its source and copyright status. Copies hosted on course pages are for personal research only.
  - QM founders: `papers/1925-heisenberg-umdeutung` (+ `-english`), `papers/1926-born-probability` (+ `-english`), `papers/1926-schrodinger-eigenvalue-1`, `papers/1926-schrodinger-eigenvalue-2` (scan, German, English OCR model only), `papers/1927-heisenberg-uncertainty-english`, `papers/1928-dirac-electron`, `papers/1948-feynman-path-integral`.
  - GR / quantum gravity: `papers/1965-penrose-singularity-theorem` (free from APS), `papers/1967-dewitt-canonical-quantum-gravity` (Wheeler–DeWitt), `papers/1987-bombelli-et-al-causal-set` (scan, OCR).

Papers I could not get (paywalled) are listed, with Crossref-verified DOI links, in **[papers/TO_DOWNLOAD.md](papers/TO_DOWNLOAD.md)**.

## Lean (`lean/QuantumGravity/`)

A Lean 4 + Mathlib project. Install: `elan` (Lean version manager) in `~/.elan`, toolchain v4.36.0.

The elan installer added itself to `~/.profile` only. Your login shell is fish, so run this once to put Lean on your PATH:

```bash
fish_add_path ~/.elan/bin
```

Then build:

```bash
cd lean/QuantumGravity && lake build
```

`QuantumGravity/Basic.lean` holds a small Mathlib-based sanity check. Build status is recorded at the bottom of this file.

Related library: **Physlib** (github.com/leanprover-community/physlib, formerly PhysLean/HepLean) formalizes QM (including the uncertainty principle), special relativity, QFT, and more. GR is in its experimental part. It is not yet added as a dependency.

## Status

As of 2026-12-05:

- **Papers:** 55 folders.
  - 40 from arXiv. 39 of their `.md` copies hold the exact LaTeX source. Rovelli–Smolin 1995 has only a PostScript source, so its `.md` uses PDF-extracted text.
  - 't Hooft–Veltman 1974 from Numdam, as OCR text.
  - Einstein 1915 and 1916 from Wikisource.
  - 12 classics found free online (QM founders, Penrose 1965, DeWitt 1967, causal sets 1987).
  - 11 papers are still missing, listed in `papers/TO_DOWNLOAD.md`. Two of them (Hawking 1975, Unruh 1976) have free links that you can open in a browser.
- **Lean:** elan + Lean 4.36.0 are installed, and Mathlib v4.36.0 comes from the prebuilt cache (9117 files). `lake build` passes: **Build completed successfully (18254 jobs)**, with no `sorry`. `QuantumGravity/Basic.lean` proves four facts:
  - the Schwarzschild factor `1 − rs/r` vanishes iff `r = rs`
  - it is positive outside the horizon
  - the textbook Kretschmann formula `12 rs²/r⁶` is finite at the horizon (`12/rs⁴`)
  - that formula diverges as `r → 0⁺`

  The Kretschmann formula is now **derived from the metric** on the exterior r > r_s, in `QuantumGravity/Kretschmann.lean`. The value at r = r_s and the r → 0⁺ divergence are facts about that closed-form formula.
- **Lean target 1 done** (`research/07-target-1-schwarzschild-vacuum.md`): `QuantumGravity/Schwarzschild.lean` proves from the metric alone that all 16 Ricci components of the Schwarzschild metric vanish for r > r_s, 0 < θ < π (`ricci_eq_zero`). As a non-vacuity check it also proves R^r_{trt} = −r_s(r − r_s)/r⁴ ≠ 0. `lake build`: **Build completed successfully (18256 jobs)**, no `sorry`, standard axioms only. This verifies Schwarzschild's 1916 result; it is not new physics.
- **Prior art:** a Lean proof that Schwarzschild is Ricci-flat **already existed** (`richardsondx/lean-geometry-pde`, `x-oai/ProjectAinos`, Physlib's `gravity` branch). Ours is an independent re-derivation.
- **Lean target 2 done:** `QuantumGravity/Kretschmann.lean` defines K = R_{ρσμν}R^{ρσμν} as the full index contraction of the derived Riemann tensor and proves `kretschmann_eq`: K = 12 r_s²/r⁶ for r > r_s, 0 < θ < π. `lake build`: **Build completed successfully (18258 jobs)**, no `sorry`, standard axioms only.
  - The value is a textbook result.
  - A GitHub code search found no earlier Lean derivation *from the metric*. BishopWolf/physics computes it from a hand-typed tidal ansatz instead. This is "not found", not a guaranteed first.
- **QG statement drafted:** `research/09-precise-qg-statement.md` and `QuantumGravity/Statements.lean`.
  - Lean predicates for R2 (vacuum GR limit), R4 (EFT quantum correction) and R5 (entropy = A/4).
  - Each predicate has two-sided sanity checks (a correct example passes, a wrong one fails).
  - `lake build`: **Build completed successfully (18260 jobs)**, no `sorry`, standard axioms only.
  - These are **necessary conditions only**, not a definition of "a solution". The draft needs review by physicists.
- **Have we solved anything unsolved? No.** Everything so far re-derives known physics.
