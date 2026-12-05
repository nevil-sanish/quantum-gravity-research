# A stable choice of continuum-averaged generalized causal-set d'Alembertian in four dimensions

Status (2026-12-06): **certified numerical result, independently reviewed (Opus 2026-12-05, Sonnet 2026-12-06: sound).** IR admissibility checked in Lean. Continuum-average level only (see Limitations).

## Abstract
Aslanbeigi, Saravani and Sorkin [ASS] introduced a family of generalized causal-set d'Alembertians (GCB) and reported that, in four dimensions, they had not found any choice of coefficients for which the continuum-averaged operator is stable. We exhibit one. For L = 5 we give coefficients in ℚ(√6) that satisfy the IR equations exactly, so that the continuum average reproduces □, and whose momentum-space function g̃(Z) has no zeros on ℂ∖(−∞,0] other than Z = 0. By the stability criterion of [ASS] there are therefore no unstable plane-wave modes. The zero count is certified with Arb interval arithmetic; the IR identities are checked in Lean 4. A connected 64-point region of nearby coefficients is also zero-free, and the result carries over unchanged to the smeared (non-locality-scale ε) operators. The discrete operator's fluctuations are larger than for the minimal operator.

## 1. Introduction
[ASS] (arXiv:1403.1622, JHEP 06 (2014) 024, doi:10.1007/JHEP06(2014)024; local copy `papers/2014-aslanbeigi-saravani-sorkin-generalized-dalembertians/`) state (local `.md` ~line 1618): "we have not been able to find any choice that would make □ρ⁽⁴⁾ stable". This note gives such a choice at the level of the continuum-averaged operator.

Novelty screen: none of the 54 papers citing 1403.1622, the 46 citing 1411.6513 [BBL] (Belenchia–Benincasa–Liberati, JHEP 03 (2015) 036, doi:10.1007/JHEP03(2015)036), or the first 100 citing 1903.11544 (Surya, `papers/2019-surya-causal-sets/`) reports such a choice, based on abstracts only. A Physics StackExchange question (877816) treats the question as open.

## 2. Setup
- Operator family: the GCB family of [ASS] with D = 4, L = 5, coefficients b₀…b₅ and a.
- IR equations: even1 (k = 0, 1, 2), even2 and even3 of [ASS]. They fix b₀…b₃ and a given (b₄, b₅), and guarantee that the continuum average of B gives □ in the IR.
- Stability criterion ([ASS], Sec. "Stability"): no zeros of g̃(Z) on ℂ∖(−∞,0] other than Z = 0 ⇒ no unstable plane-wave modes. Z = ρ^(−2/D) p·p.

## 3. Result
Take (b₄, b₅) = (86, −30), and

- b = (−3/64 + 4/√6, −253/64 − 36/√6, 137/4 + 64/√6, −345/4 − 32/√6, 86, −30)
- a = 7/64 − 4/√6 ≈ −1.5236

**Statement.**
1. The IR equations even1 (k = 0, 1, 2), even2 and even3 hold exactly, so the continuum average of B gives □ in the IR.
2. g̃(Z) has no zeros on ℂ∖(−∞,0] other than Z = 0. Hence, by the [ASS] criterion, there are no unstable plane-wave modes.
3. Robustness: a whole connected region of 64 grid points, b₄ ∈ [68, 128] and b₅ ∈ [−44, −24], gives N = 0 by an independent cut-formula count.

## 4. Method
- **Cut count.** An independent cut-formula zero count over a (b₄, b₅) grid gives the 64-point N = 0 region (item 3).
- **Series form.** g(Z) = a + P/Z + Σ_k (A_k + B_k ln Z) Z^k. The IR equations give exact identities P = B₀ = B₁ = A₀ = 0 (a absorbed) and A₁ = −1, so g(Z) = −Z + Σ_{k≥2}(A_k + B_k ln Z) Z^k. The script checks that the Arb enclosures contain these exact values, then uses them. The tail k ≥ K is bounded by w_k M(m) λ_nk with a Wendel ratio bound.
- **Arb certificate** (`computations/kaggle/arb-certify/cert.py`, prec 1024, ALL_PASS):
  - (M) Mellin–Barnes representation of Z^(−1/2) I_n(Z), absolutely convergent up to both cut edges, gives explicit bounds on |g − a| and |g′|.
  - (E) Exterior |Z| ≥ 400: |g − a| < |a| ⇒ no zeros.
  - (D) Inner disk 0 < |Z| ≤ ε: g = −Z(1 − E) with a series bound |E| < 1 ⇒ no zeros.
  - (W) Keyhole winding: big arc at R, both cut edges (ln|x| ± iπ), small arc at ε. Each segment is accepted only if a rigorous disk bound keeps g away from 0, so each arg increment lies in (−π/2, π/2). Result: winding [± 1.7e-250], i.e. exactly 0 zeros.
  - Control: the minimal L = 3 operator certifies to exactly 2 zeros, as [ASS] report.
  - Not machine-checked: the derivation of the series (`gcb.py`) and of (M) from eq. (geng) of [ASS].

## 5. Checks
- **Independent Opus review (2026-12-05):** no flaw found.
- **Independent Sonnet review of cert.py (2026-12-06 02:22): SOUND.** Checked by hand: the series tail (w·M·λ bound, Wendel ratio), the exact IR identities P = B0 = B1 = A0 = 0 and A1 = −1, the Mellin–Barnes majorant, the tail, the residue at u = p+1; the winding contour has no gaps and its integer conversion is strict; floats are used only for parameter choices. Gaps, not flaws: g − a = Σ bₙ cₙ Z^(−1/2) Iₙ is checked only numerically (n = 0, one point); the derivation from eq. (geng) and the right-hand side of even3 are assumed from the paper; a docstring c-range mismatch at line 24 (doc only, fixed); python-flint unpinned (0.9.0 used).
- **Lean:** `lean/QuantumGravity/QuantumGravity/GCBCandidate.lean` proves the IR rows exactly in ℚ(√6); no `sorry`; axioms propext, Classical.choice, Quot.sound. The reduction from Γ/ψ form to rational rows is an assumed standard identity, stated in that file. Sanity check: the minimal L = 3 operator of [ASS] satisfies the same reduced rows.
- **Smearing invariance (research/14).** By the [ASS] appendix `dampFluct` (generalising Sorkin, gr-qc/0703099, eq. (7a)), smeared coefficients b̃ₙ = ε(1−ε)ⁿ Σ_{m≤L} C(n,m) bₘ (ε/(1−ε))ᵐ give sprinkling mean □_{ρ̃} with ρ → ερ and the same a, bₘ. This rescales Z by a positive factor, which maps ℂ∖(−∞,0] onto itself, so the candidate and the whole 64-point region are zero-free for every ε ∈ (0,1], including the scales used by Sorkin 2007 and [BBL]. Kernel identity checked numerically (`computations/causal-set-stability/smeared_check.py`, mpmath 50 digits; ε = 0.5, 0.1, 0.01; x ∈ {0.3, 2, 10, 50}; max relative error ≤ 3.1e-49, `smeared_check.log`). This is a direct consequence of the paper's appendix, not a new result.
- **Fluctuation proxy** (`computations/causal-set-stability/fluct.py`, `fluct.log`, 2026-12-06): bump field σ = 2, x at the diamond tip, 100 sprinklings, N = 500/1500/3000. The candidate's std is 3.4–4.0× the minimal operator's (≈ 205 vs ≈ 55, at ρ = 1); both are ≫ |mean|.

## 6. Limitations
- **Continuum average only.** Not stability of the discrete causal-set operator. Its fluctuations grow with |bₙ| (Sorkin), and coefficients of about 100 make that worse: the candidate is stable in the continuum average but noisier when discrete. Smearing is needed either way, as for the minimal operator. The fluctuation proxy is one point, one field.
- **Plane waves only.** No well-posedness beyond plane-wave modes; no interacting fields.
- **Fluctuations of the smeared candidate** B̃ as ρ → ∞ at fixed ρ̃ are not shown to be damped; [ASS] say so for non-minimal GCBs ("we have not proven here that the fluctuations ... are actually damped"; damping confirmed numerically only for the minimal 2D and 4D operators: Sorkin 2007, Benincasa–Dowker). A sprinkling MC is the next test.
- Nothing about full quantum-gravity dynamics (R1–R8). This removes one known obstacle to R3 within causal-set theory.

## 7. Reproducibility
- Certificate: `computations/kaggle/arb-certify/cert.py` (python-flint 0.9.0, prec 1024).
- Series derivation: `computations/causal-set-stability/gcb.py` (not machine-checked).
- Lean: `lean/QuantumGravity/QuantumGravity/GCBCandidate.lean` (`lake build`).
- Smearing check: `computations/causal-set-stability/smeared_check.py`, `smeared_check.log`.
- Fluctuation proxy: `computations/causal-set-stability/fluct.py`, `fluct.log`.
- Smeared analysis: `research/14-smeared-stability.md`.
- Source papers: `papers/2014-aslanbeigi-saravani-sorkin-generalized-dalembertians/`, `papers/2014-belenchia-benincasa-liberati-nonlocal-scalar-qft/`, `papers/2007-sorkin-locality-intermediate-length-scales/`, `papers/2010-benincasa-dowker-scalar-curvature-causal-set/`.
