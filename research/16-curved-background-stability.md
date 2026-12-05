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

## Step 27: proper de Sitter test (2026-12-06 ~07:20)
**Obstacle.** No dS kernel or spectrum for the (generalized) causal-set d'Alembertian was found. A web search (causal set d'Alembertian de Sitter spectrum) returns only flat-space operators, the Boguñá–Krioukov local operator, SJ-state work on dS sprinklings and reviews. The mean GCB on a dS sprinkling is dS-invariant, so it is some function F of the dS Casimir. Building F needs the exact dS causal-interval volumes inside the GCB kernel, a new derivation that was not attempted here. Open next step.

**Substitute used: a Rouché tolerance around the massive local model** (`curved_tolerance.py`, `curved_tolerance.log`). On the keyhole, any curvature correction δ(Z) with |δ| < |g̃ − r| cannot change the zero count of the r-shifted model from research/16. Result: for every operator, the minimum of |g̃ − r| on the cut sits at x ≈ −r, which is the physical massive mode (m² = R/2) lying next to the cut. The minimum is about r²: T/r ≈ 0.01–0.02 at r = 0.01 and 0.10–0.14 at r = 0.1. It grows slightly with L (MILP14 0.14 vs L5cand 0.11 vs minimal 0.10). **Verdict: inconclusive.** Curvature corrections at Z ~ r are themselves O(r²), the same order as the tolerance. A proof needs either the exact dS F, or a contour that avoids the near-cut physical mode (deform the keyhole around Z = −r). The certified operators are no worse than minimal here, and slightly better.

## The AdS shared zero: a continuum effect, not a GCB defect
The extra zero for r < 0 is the zero of the local limit −Z − r, at Z = |r| > 0. In continuum language, it is the field equation (□ − R/2)φ = 0, i.e. a non-minimal coupling ξ = 1/2 with effective m² = ξR.
- **AdS₄** (R = −12/L²): m² = −6/L². That is *below* the Breitenlohner–Freedman bound m² ≥ −9/(4L²), so the continuum operator □ − R/2 is itself unstable in AdS. Conformal coupling, ξ = 1/6, would give −2/L², which is allowed.
- **dS** (R = 12H²): m² = 6H² > 0, an ordinary massive field, so no instability.

Since −R/2 is universal for all GCBs (1403.1622 family, Belenchia 1510.04665), the AdS zero appears identically for the minimal operator and for every certified one. It is a property of the continuum limit's curvature coupling, not of our coefficient choice. (Standard BF bound; not re-derived here.)
