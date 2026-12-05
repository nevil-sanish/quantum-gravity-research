# 02: Lean installation and GR formalization

## Toolchain

- Installed elan and Lean 4.36.0 (in `~/.elan`).
- The user's fish shell needs `fish_add_path ~/.elan/bin` to find the binaries.
- Created the Lean project `lean/QuantumGravity` with Mathlib v4.36.0, using the prebuilt cache (9117 files).

## Physlib survey

- Physlib (`leanprover-community/physlib`, formerly PhysLean/HepLean) contains the uncertainty principle and special relativity.
- General relativity appears only in the experimental `PhyslibAlpha` branch.

## Basic.lean

Four small facts about Schwarzschild:

- The horizon factor.
- The Kretschmann formula, closed form, finite at the horizon and divergent as r tends to 0.

## Ricci-flatness (Schwarzschild.lean)

- A handed-off session proved in `Schwarzschild.lean` that all 16 Ricci components vanish on the exterior r > r_s, for 0 < θ < π (`ricci_eq_zero`).
- A non-vacuity check, `riemann_r_trt` = −r_s(r−r_s)/r⁴, shows the Riemann tensor is not trivially zero.
- Build: 18256 jobs succeeded. No `sorry`. Axioms: `propext`, `Classical.choice`, `Quot.sound`. The main session verified these.

### Prior-art check, corrected

A later search found that Ricci-flatness of Schwarzschild was already formalized in Lean elsewhere:

- `richardsondx/lean-geometry-pde`, `schwarzschild_ricci_eq_zero`.
- `x-oai/ProjectAinos`.
- The Physlib gravity branch, vendored in `BishopWolf/physics`.

`research/07-target-1-schwarzschild-vacuum.md` was corrected. This result is a re-derivation, not a first.

## Kretschmann invariant

- An Opus agent started writing code. It was stopped under the new user policy, and its partial file was deleted.
- Opus (advisor) planned the work. Sonnet wrote `QuantumGravity/Kretschmann.lean`.
- `kretschmann_eq` proves R_{ρσμν}R^{ρσμν} = 12 r_s² / r⁶ on the exterior. The invariant is defined as the full index contraction of the derived Riemann tensor.
- `kretschmann_eq_basic` links this to the formula in `Basic.lean`.
- Build: 18258 jobs succeeded. No `sorry`. Standard axioms only.
- The value is the textbook result. A GitHub search found no earlier Lean derivation from the metric. BishopWolf uses a hand-typed tidal ansatz. The result is recorded as "not found", not as a confirmed first.

## Status

- Two GR results are formalized. Both are re-derivations of known physics and do not advance the open problem.
- Later, Opus graded this GR formalization as a finished detour. Further GR formalization was stopped (see file 04).
