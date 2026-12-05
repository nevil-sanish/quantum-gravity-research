# 13 — Result: a stable continuum-averaged 4D GCB d'Alembertian (L = 5)

Status (2026-12-06): **certified numerical result, independently reviewed (Opus 12-05, Sonnet 12-06: sound).** The IR admissibility is checked in Lean.

## Statement
In the operator family of Aslanbeigi–Saravani–Sorkin (arXiv:1403.1622) with D = 4 and L = 5, take

- b = (−3/64 + 4/√6, −253/64 − 36/√6, 137/4 + 64/√6, −345/4 − 32/√6, 86, −30)
- a = 7/64 − 4/√6 ≈ −1.5236

Then:
1. The IR equations even1 (k = 0, 1, 2), even2 and even3 hold exactly, so the continuum average of B gives □ in the IR. Checked in Lean: `lean/QuantumGravity/QuantumGravity/GCBCandidate.lean`, no `sorry`, axioms propext, Classical.choice and Quot.sound. The reduction from Γ/ψ form to rational rows is an assumed standard identity, stated in that file. As a sanity check, the paper's minimal L = 3 operator satisfies the same reduced rows.
2. g̃(Z) has **no zeros on ℂ∖(−∞, 0] other than Z = 0**. By the paper's criterion (Sec. "Stability"), this means there are no unstable plane-wave modes. Certified with Arb interval arithmetic: `computations/kaggle/arb-certify/cert.py`, prec 1024, ALL_PASS. The keyhole winding is [± 1.7e-250], so the count is exactly 0. The exterior |Z| ≥ 400 is handled by a Mellin–Barnes bound and the inner disk by a series bound. The control case, the minimal operator, certifies to exactly 2 zeros, as the paper reports.
3. Robustness: a whole connected region of 64 grid points, b₄ ∈ [68, 128] and b₅ ∈ [−44, −24], gives N = 0 by an independent cut-formula count.

## Which question this answers
1403.1622 (~line 1618) says: "we have not been able to find any choice that would make □ρ⁽⁴⁾ stable". This is an explicit answer **at the level of the continuum-averaged operator**. Novelty screen: none of the 54 papers citing 1403.1622, the 46 citing 1411.6513, or the first 100 citing 1903.11544 reports such a choice, based on abstracts only. A Physics StackExchange question (877816) treats the question as open.

## What it does NOT show
- Stability of the **discrete** causal-set operator. Its fluctuations grow with |bₙ| (Sorkin), and coefficients of about 100 make that worse. **Proxy MC (`computations/causal-set-stability/fluct.py`, `fluct.log`, 2026-12-06):** bump field σ = 2, x at the diamond tip, 100 sprinklings, N = 500/1500/3000. The candidate's std is **3.4–4.0×** the minimal operator's (≈ 205 vs ≈ 55, at ρ = 1), and both are ≫ |mean|. So the candidate is stable in the continuum average but noisier when discrete. Smearing (non-locality scale ε) is needed either way, as for the minimal operator. This is a proxy only (one point, one field).
- Well-posedness beyond plane-wave modes, or interacting fields.
- Anything about the full quantum-gravity dynamics (R1–R8). It removes one known obstacle to R3 within causal-set theory.

## Review
- Independent Opus review (2026-12-05): no flaw found.
- **Independent Sonnet review of cert.py (2026-12-06 02:22): SOUND.** It checked by hand: the series tail (w·M·λ bound, Wendel ratio), the exact IR identities P = B0 = B1 = A0 = 0 and A1 = −1, the Mellin–Barnes majorant, the tail, and the residue at u = p+1; the winding contour has no gaps and its integer conversion is strict; floats are used only for parameter choices. Gaps, not flaws: g − a = Σ bₙ cₙ Z^(−1/2) Iₙ is checked only numerically (n = 0, one point); the derivation from eq. (geng) and the right-hand side of even3 are assumed from the paper; the docstring at line 24 has a c-range mismatch (doc only, now fixed); python-flint is unpinned (0.9.0 was used).
