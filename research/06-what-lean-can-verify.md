# 06 — What Lean can (and cannot) verify for this project

## What Lean is

Lean 4 is an **interactive theorem prover**. You write a mathematical statement and a proof. Lean's small trusted kernel checks every step down to the axioms, using dependent type theory plus Mathlib's standard axioms. If `lake build` passes with no `sorry`, the theorem is **mathematically certain**, given the definitions.

The AI results that "solved unsolved problems" (Erdős-type problems, olympiad problems, and so on) all had one thing in common: **the problem was a single precise mathematical statement.** Lean was the referee that showed the AI's proof was correct.

## The catch: Lean checks mathematics, not physics

| Lean can check | Lean cannot check |
|---|---|
| "Equation X follows from assumptions Y" | Whether assumptions Y describe nature |
| "This operator is self-adjoint" | Whether a theory matches experiment |
| "This metric solves Einstein's vacuum equations" | Whether gravity *is* quantum |
| "This series converges / this integral is finite" | Whether a new theory is *the right one* |

**"Unify QM and GR" is not one theorem.** It is a search for a new physical framework, and physicists themselves disagree on what a correct answer would look like (see `03-the-conflict.md`, "What a solution must do"). Lean cannot verify that something "is the unified theory." It **can** verify every mathematical claim made along the way. That is valuable: many published quantum-gravity papers contain unproven steps, truncations, or "formal" manipulations.

## How to use Lean here: turn each claim into a theorem

Strategy: break any candidate idea into **precise, checkable lemmas**. Examples, roughly from easiest to hardest:

1. **Robertson uncertainty relation** ΔA·ΔB ≥ ½|⟨[A,B]⟩| for bounded self-adjoint operators. *Already in Physlib* (`Physlib/QuantumMechanics/Operators/Uncertainty.lean`). Study it as a worked example.
2. **Planck units**: dimensional analysis showing ℓ_P = √(ħG/c³) is the unique length built from ħ, G, c. (Physlib has a `Units` module.)
3. **Schwarzschild metric solves R_μν = 0.** Physlib's experimental `PhyslibAlpha/Relativity/General/Schwarzschild/` has started on this. Mathlib has manifolds but **no full Riemannian curvature / Einstein-equation library yet**. Update: we have now done this in coordinates (`research/07`), but other Lean repos had already done it, so it was not a gap. See the correction in 07.
4. **Kretschmann scalar = 12 r_s²/r⁶**, which proves r = 0 is a true singularity and r = r_s is not.
5. **Hawking temperature / Bekenstein–Hawking entropy algebra**: e.g. that S = A/4 together with dM = T dS gives T = 1/(8πM).
6. **Power counting**: a coupling of negative mass dimension makes the superficial degree of divergence grow with loop order. This is the combinatorial core of non-renormalizability.
7. **Quantum-extremal-surface / Page-curve toy models**: finite-dimensional entropy inequalities (subadditivity, strong subadditivity). Physlib's `QuantumInfo` folder covers some of this.
8. **Any new proposal we make**: state its axioms as Lean definitions, then prove (a) internal consistency (no contradiction), (b) the GR limit, (c) the QM limit. Those three proofs are the *mathematical* part of a "unification" and are fully checkable.

## Installed tooling (this folder)

- `lean/QuantumGravity/`: a Lean 4 project with Mathlib (created with `lake new QuantumGravity math`; the cache was downloaded with `lake exe cache get`). See the README for the build status.
- **Physlib** (github.com/leanprover-community/physlib; formerly PhysLean, formerly HepLean): active, pushed daily, about 930 stars, sorry-free main library since Oct 2026, uses Lean v4.36.0. Areas include QuantumMechanics (harmonic oscillator, hydrogen, uncertainty), Relativity (special relativity: Lorentz group, spinors, tensors), QFT, StringTheory, Cosmology, and QuantumInfo. **General relativity is only in the experimental `PhyslibAlpha`.** It is not yet a dependency of our project; adding it is a one-line `require` in `lakefile`.

## Honest expectation-setting

- Realistic: formally verify known results, find and fix gaps in existing papers, and rigorously check the mathematics of any new idea we propose.
- Not realistic to expect from Lean: a "proof that quantum gravity is solved." Physics also requires experiment. The strongest result we could aim for: "here is a mathematically consistent framework, machine-checked, that reduces to GR and to QM in the right limits and makes a distinct, testable prediction." Physicists would then still need to test that prediction.
