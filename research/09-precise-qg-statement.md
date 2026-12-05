# 09 — A precise statement of the quantum gravity problem (draft spec)

**Status: draft for review by physicists.** Nothing here is solved. The list of requirements is **not new**. It collects conditions that are standard in the literature (see §6) into one place, with a status for each and a Lean predicate where one is possible.

This is step 2 of the workflow in `08-how-ai-solved-math-problems.md`: **fix the exact statement before trying to prove anything.**

---

## 1. Why there is no single theorem (yet)

The Riemann Hypothesis has one agreed formal statement (Mathlib's `RiemannHypothesis`). The closest physics analogue is the **Clay Yang–Mills problem** (Jaffe & Witten, https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf). Its template is: *construct a quantum Yang–Mills theory on ℝ⁴ that satisfies the Wightman (or Osterwalder–Schrader) axioms, and prove it has a mass gap Δ > 0.* That works because everyone agrees on the target framework, the axioms.

**Quantum gravity has no agreed framework.** The Wightman axioms assume a fixed Minkowski background, a Poincaré-group symmetry and local observables at spacetime points. Quantum gravity removes all three, because spacetime itself is dynamical and diffeomorphism-invariant (`03-the-conflict.md` §2). So "solve quantum gravity" cannot yet be written as one Lean `theorem`.

What *can* be made precise is a list of **necessary conditions**: tests any candidate theory must pass. That is what this document does.

---

## 2. The requirements

Units: G = ħ = c = k_B = 1 unless shown. "Formal now" means there is a Lean predicate in `lean/QuantumGravity/QuantumGravity/Statements.lean`.

| # | Requirement | Precise statement | Status | Closest formal precedent |
|---|---|---|---|---|
| **R1** | Quantum consistency | The theory has a Hilbert space ℋ (or a C*-algebra 𝔄 with a positive, normalized state). Probabilities are non-negative and sum to 1. Physical time evolution, where it is defined, is unitary. | Formal later (Mathlib has Hilbert spaces and self-adjoint operators; Stone's theorem is missing) | Mathlib `InnerProductSpace`, `LinearPMap`; `xiyin137/OSreconstruction` `WightmanQFT` (research code, unvetted) |
| **R2** | Classical limit = GR | There is a family of states ψ_ħ such that, as ħ → 0, the expectation values of geometric observables approach a Lorentzian metric g satisfying Einstein's equations G_μν + Λg_μν = 8πG T_μν, with T the classical limit of matter. In vacuum: R_μν = Λ g_μν. | **Formal now, vacuum case only:** `Statements.IsRicciFlatOn` applied to our derived Ricci tensor (diagonal coordinate metrics; Λ = 0) | Our `Schwarzschild.ricci`; `richardsondx/lean-geometry-pde` `ricciComponents` |
| **R3** | Weak-gravity limit = QFT | As G → 0 (gravity switched off), the theory reduces to a relativistic QFT on Minkowski space satisfying the Wightman / Osterwalder–Schrader axioms, including the Standard Model if the candidate claims to include matter. | Formal later | Physlib `Physlib/QFT/Euclidean/GlimmJaffe/Axioms.lean` (`GlimmJaffeAxioms`: OS0–OS4) |
| **R4** | Universal low-energy quantum correction | At energies ≪ Planck, the theory must reproduce the **model-independent** one-loop corrections of GR treated as an effective field theory. These are the non-analytic terms (∝ 1/√(−q²) and ln(−q²)) of the 2→2 gravitational scattering amplitude. In one standard convention they give the potential V(r) = −(Gm₁m₂/r)[1 + 3G(m₁+m₂)/r + (41/10π)Għ/r²] (Bjerrum-Bohr, Donoghue & Holstein 2003, eq. (eq:pot), c = 1). **Caveat:** the "potential" depends on its definition. The invariant content is the non-analytic part of the amplitude. | **Formal now, as a coefficient check only:** `Statements.MatchesEFTCorrection` | `papers/2003-bjerrum-bohr-donoghue-holstein-newton-correction/` (LaTeX source) |
| **R5** | Black-hole entropy | The number of quantum microstates of a black hole of mass M, N(M), satisfies ln N(M) / (A(M)/4) → 1 as M → ∞, where A = 16πM² is the horizon area of a Schwarzschild black hole. **The coefficient must be exactly 1/4**, with no tunable parameter (compare LQG's Immirzi parameter, `04-approaches.md` §3). | **Formal now:** `Statements.SatisfiesBHEntropy` | Strominger–Vafa 1996 (`papers/1996-strominger-vafa-bh-entropy/`) for extremal black holes |
| **R6** | UV completeness | All physical predictions (scattering amplitudes, expectation values) are finite at all energies, and the theory has **finitely many free parameters**. | Informal (no agreed mathematical definition) | Perturbative GR fails this (Goroff–Sagnotti 1986); see `03` §1 |
| **R7** | Unitary black-hole evaporation | A black hole formed from a pure state evaporates into radiation whose entanglement entropy follows a **Page curve** (it rises, then returns to 0), so information is preserved. | Formal only in toy models (finite-dimensional entropy inequalities) | Island formula papers in `papers/2019-*`, `papers/2020-*` |
| **R8** | Testable prediction | The theory makes at least one prediction that differs from GR + QFT and is measurable in principle (e.g. gravitationally induced entanglement, `papers/2017-bose-*`). | Informal | — |

---

## 3. Anti-cheat conditions (known non-solutions must FAIL)

A specification is useless if wrong answers pass it. Each of these known non-solutions must fail at least one requirement:

| Known non-solution | Fails | Why |
|---|---|---|
| Semiclassical gravity G_μν = 8πG⟨ψ\|T̂_μν\|ψ⟩ | R1 (with collapse) and agreement with experiment | Non-linear in ψ; contradicts Page–Geilker 1981 (`03` §6) |
| Perturbative quantum GR (graviton QFT) | R6 | Diverges at two loops with a new counterterm (Goroff–Sagnotti) |
| "GR and QFT used side by side" (no unification) | R5, R7 | Gives no microstate count and no unitary evaporation |
| Donoghue 1994 coefficients (−1, −127/30π²) | R4 | Superseded by the corrected 2003 calculation. In Lean, `donoghue1994_fails` proves this candidate fails the predicate. |
| Entropy A/2 (wrong coefficient) | R5 | In Lean, `entropy_half_area_fails` |

---

## 4. What the Lean file does and does not do

`lean/QuantumGravity/QuantumGravity/Statements.lean`:
- Defines the predicates for R2 (vacuum), R4 and R5.
- Proves **two-sided sanity checks**. A correct example passes: Schwarzschild is Ricci-flat; the entropy A/4 holds; the 2003 coefficients match. A wrong example fails: a Ricci tensor that is not zero; the entropy A/2; the 1994 coefficients.
- **Does not define "a solution to quantum gravity".** Any bundle of these predicates with free fields would be trivially satisfiable: you could plug in the answers without building a quantum theory. It is a test harness, not a target theorem. Unlike the RH project's `Statements.lean`, this file imports our own `Schwarzschild` machinery, not only Mathlib, because Mathlib has no Lorentzian curvature library yet.

---

## 5. Open questions for expert review

1. Should R5 also fix the **logarithmic correction** to black-hole entropy (−(3/2) ln A in some approaches)? Its coefficient is debated.
2. Must a solution handle **de Sitter space** (Λ > 0, our universe), or is anti-de Sitter (where AdS/CFT works) acceptable as a first step?
3. Is R3 too strong? Should a candidate be allowed to describe gravity only, without the Standard Model?
4. What is the right **observable** in R2, given there are no local observables in a diffeomorphism-invariant theory? (Relational observables? Asymptotic ones?)
5. Should R4 be stated on the invariant amplitude (non-analytic terms in q) rather than on a gauge-dependent potential? Probably yes; doing that formally needs scattering theory that Mathlib lacks.

---

## 6. Prior art: these requirements are standard, not new

- `03-the-conflict.md`, "What a solution must do" (our own summary).
- Jaffe & Witten, Clay Yang–Mills problem description (template for "construct a theory satisfying axioms with property P").
- Hollands & Wald, *Quantum fields in curved spacetime*, arXiv:1401.2026 (axioms for QFT on curved backgrounds).
- Brunetti, Fredenhagen & Verch, *The generally covariant locality principle*, arXiv:math-ph/0112041 (locally covariant QFT).
- *Lectures on the Swampland Program in String Compactifications*, arXiv:2102.01111 (consistency criteria for low-energy theories coupled to gravity).
- Physlib's `GlimmJaffeAxioms` (one predicate per axiom, then bundled). This file copies that style.
