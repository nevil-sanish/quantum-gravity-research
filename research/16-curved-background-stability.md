# 16 — Does GCB stability survive curvature? (started 2026-12-06)

Status: **first crude test only. UNVERIFIED; nothing proved.**

## Question
Our certified stable 4D GCBs (research/13 §8, research/15) are flat-space statements. Toward R3/R1: do curvature corrections create unstable modes, e.g. in de Sitter?

## Input: Belenchia, arXiv:1510.04665
The mean of every GCB in curved space tends, in the local limit, to □φ − (R/2)φ. The −R/2 term is universal: it is the same for every admissible (a, b_n), minimal or not. It acts like a non-minimal coupling ξ = 1/2.

## Crude model (`computations/causal-set-stability/curved_shift.py`, `curved_shift.log`)
Leading-order model: g̃_R(Z) = g̃(Z) − r, with r = Rℓ²/2 (ℓ = non-locality scale), i.e. the curvature term taken as a constant shift. Since flat massive KG gives −Z − m²ℓ², we have r > 0 ↔ an effective m² = R/2 > 0 (de Sitter, R > 0), and r < 0 ↔ anti-de Sitter.

Zero count in ℂ∖(−∞, 0]: on the keyhole, the big circle (g̃ − r → a − r) and the small circle (g̃ − r → −r) contribute 0. Conjugate symmetry then gives N = (Δ arg along the upper edge)/π. Check at r = 0: stable operators give 1 and minimal gives 3, matching the flat N = Θ/π − 1 = 0 and 2.

| operator | r = 0 (flat) | r = 0.01, 0.1 (dS-like) | r = −0.01 (AdS-like) |
|---|---|---|---|
| minimal L = 3 | N = 2 | 2 | 3 |
| L5 candidate, MILP6 … MILP14 | 0 | **0** | 1 |

(At r = 10⁻³ the grid phase step exceeds 0.6, i.e. it is under-resolved, so that column is omitted.)

**Reading:**
- In this model, de Sitter-sign curvature adds **no** unstable zeros to any certified operator; the minimal operator keeps its 2.
- The single extra zero for r < 0 sits near Z = |r| > 0. That is the local-limit mode with m² = −|R|/2, which every GCB shares; in AdS it is a curvature-scale mode (stability there is a Breitenlohner–Freedman question, not new).

## Caveats (why this is not a result)
- Curved space has no global momentum-space spectrum. The constant shift keeps only the leading local term, and it drops the curvature dependence of the non-local kernel (Belenchia's higher-order terms, the regions W₂,₃).
- de Sitter has a known Laplacian spectrum. The proper test is to build the dS-invariant mean GCB operator as a function of the dS Casimir, and count its unstable modes. That is the next, heavier step (Kaggle if needed).
