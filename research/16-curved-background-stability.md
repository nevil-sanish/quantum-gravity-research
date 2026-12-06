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

## Step 28: the de Sitter-invariant mean GCB (2026-12-06 ~08:00) — derivation done, count running
Code: `computations/causal-set-stability/ds_gcb.py`, check `ds_check.py`.
1. **Exact dS₄ causal-interval volume.** In the conformally flat chart, put both points on r = 0 at η₁ = −e^u, η₂ = −1 (u = Hτ). The diamond is the flat one, so V_H(u) = (4π/3)∫ r(η)³ η⁻⁴ dη with r = min(η − η₁, η₂ − η). This is elementary in closed form (log plus rational terms), and V(τ) = V_H(hτ)/h⁴ with h = Hℓ. Check: V/(πτ⁴/24) = 1 − u²/6 + O(u⁴) (numerically 0.99998333 at u = 0.01).
2. **Kernel.** By dS invariance the mean GCB maps a Casimir eigenmode to a multiple of itself, with eigenvalue g_dS(Z) = a + Σ b_n B_n. Here B_n = ∫dt (sinh(ht)/h)³ Vⁿ/n! e^(−V) f(t), and f solves the H⁴-type radial equation f'' + 3h coth(ht) f' = Z f. Its decaying solution is f = (−4πh²/Z) Q¹_{ν−1/2}(cosh ht)/sinh(ht), with ν = √(9/4 + Z/h²). The normalization matches the flat 4πK₁(√Z t)/(√Z t) as t → 0. The branch point moves from Z = 0 to Z = −9h²/4, the edge of the principal series.
3. **Flat limit verified.** B_n^dS/B_n^flat at Z = 0.5 and Z = −2 + i is 1 − O(10⁻⁶) at h = 10⁻³ and 1 ± O(10⁻³) at h = 0.05. That is an O(h²) correction, as expected.
4. **New observation (UNVERIFIED): an IR pole at Z = 0.** In flat space the 1/Z pole of each B_n cancels in g̃ through the IR condition even1 (k = 0). In dS the 1/Z part of f is (−4πh²/Z) Q¹₁/sinh rather than 4π/(Zt²), so the same b_n leave a residue ∝ h². Numerically, MILP8 gives g_dS(10⁻⁴) = 65 at h = 0.05 and 918 at h = 0.2, so the residue is ≈ 2.6h². Physically: on the full dS past cone (infinite hyperboloids) the mean GCB acting on the massless (constant) mode diverges unless an h-dependent IR condition holds. This matches Belenchia's restriction to a finite neighbourhood (1510.04665, region W₁, "could be relaxed by including regions W₂,₃"). The pole is not an instability; the zero count below corrects for it (zeros = winding + 1).
5. **Zero count in ℂ∖(−∞, −9h²/4]** for minimal, L5cand and MILP6–14 at h = 0.1 and 0.3: argument principle on a keyhole (|Z| ≤ 60, 390 points, non-rigorous). Kaggle `gcb-ds-count`, running.

## Step 28 RESULT: dS zero count (Kaggle gcb-ds-count COMPLETE, 2026-12-06 09:11; `computations/kaggle/ds-gcb-count/out/ds_count.json`)
Zeros in ℂ∖(−∞,−9h²/4] = keyhole winding + 1 (pole correction). NON-RIGOROUS (390 pts, |Z|≤60; maxstep ≈1.1–1.3 at h=0.1, up to 2.9 for L11–14 at h=0.3 = under-resolved).
| operator | flat | h=0.1 | h=0.3 |
|---|---|---|---|
| minimal | 2 | 3 | 5 |
| L5cand, MILP6–10 | 0 | 1 | 3 |
| MILP11–14 | 0 | 1 | 5 (under-resolved) |
**Reading (UNVERIFIED):** dS does NOT give a clean "stable" count: every operator, minimal included, gains zeros. Certified operators have 2 fewer than minimal at both h (L5–10), the same offset as flat. The extra zero(s) plausibly come from the unresolved IR pole (residue ≈ 2.6h² at Z=0): g ≈ c/Z − Z has a zero near Z = ±√c ≈ 1.6h, i.e. a real positive-Z zero, an artifact of the infinite-past-cone mean GCB failing the IR condition, not (yet) a physical dS instability. NOT shown: that these zeros are physical; that the pole correction (+1) is right. Next (on-path, light): impose an h-dependent IR condition (cancel the h² residue by adjusting b) or restrict to a finite region (Belenchia W₁), recount with finer grid; locate the zero(s) to see if real positive. Claim to avoid: "stable in de Sitter".

## Step 29: pole-cancelled dS count (2026-12-06 09:25 local, `ds_fixcount.py`, `ds_fixcount_h01.json`) UNVERIFIED, non-rigorous
Confirmed first (`ds_real.py`): for minimal and L5cand at h=0.1 g_dS has a real POSITIVE zero near Z≈0.15, from the IR pole g≈c/Z, c = 2.94h² (Z·g=0.0294 at Z=1e-4). So the extra zero in Step 28 is the pole artifact.
Fix: min-norm shift δb (|δb|≲1.4e-3, O(h²)) so that Σ b_n R_n(h)=0 (R_n = lim Z·B_n), and a reset so g(0) = −Rℓ²/2 = −6h² (the −R/2 curvature coupling). Keyhole winding (no pole now, zeros = winding), h=0.1, 120 edge pts, maxstep ≤1.2:
minimal: **2**; L5cand, MILP6–14: **0**. Same as flat. Running h=0.05, 0.2, 0.3 (ds_fixcount_b.log).
Caveats: the O(h²) shift of b breaks the flat IR equations at O(h²) (allowed as curvature order, not derived); g(0)=−6h² is the assumed local limit, not derived from the kernel; grid non-rigorous; dS only, full past cone.

### Review of Step 28/29 (Sonnet, independent, read-only, 2026-12-06 ~09:40)
Kernel/eigenfunction, branch point −9h²/4, winding orientation and the +1 / +0 pole bookkeeping: CORRECT. IR pole: GENUINE (residue per B_n ≈15.24 at h=0.05, 14.95 at h=0.1 vs 15.39 flat), not a Q-vs-P artifact. Weak points: g(0)=−6h² is the Benincasa–Dowker local limit (□−R/2) but ASSUMED, not derived from the kernel; min-norm δb is non-unique and perturbs the O(h²) moment conditions (slope, −R/2 coefficient), resetting a hides this; zeros inside the excluded disc (radius 9h²/16) and |Z|>60 not covered; |Z|~60 near-cut quadrature under-resolved (maxstep up to 1.2). Response: Kaggle `gcb-ds-fixrobust` (δb variants: min-norm, top-coefficient only, b0 only, and no a-reset) at h=0.1,0.2. TODO: derive O(h²) moment conditions.

### Step 30: O(h²) derivation (Sonnet agent, paper-only, 2026-12-06 ~09:45) — UNVERIFIED, one number conflicts
Notation κ=√(24/π), flat-admissible b: Σb_nΓ_n^{(1/2)}=Σb_n=Σb_nΓ_n^{(3/2)}=0, S≡Σb_nΓ_n^{(3/2)}ψ(n+3/2)=−1, a=−3Σb_nψ(n+1).
- 1/Z residue (flat-admissible b) = **−2a h²** (L5cand a=−1.524 → 0.0305 vs numeric 0.0294; per-B_n residues 15.39 flat, 15.24 at h=0.05 match the log). So the real positive zero seen in Step 28 has c = −2a h² > 0 for a<0.
- **g(0) = −8h², not the assumed −6h²** (slope −1 verified numerically). Unexplained 2h² gap to −R/2: either the derivation or the assumption g(0)=−6h² is wrong. CHECK FIRST (Step 29 used −6h²; the zero counts there may depend on it).
- Conditions at O(h²): (P) Σb¹_nΓ_n^{(1/2)}=κa⁰/12; (Σ) Σb¹_n=0 (else h² ln h, h² ln Z terms); (G) a¹+3Σb¹_nψ(n+1)=+2.
- **With h-independent (a,b) the pole cannot be cancelled** unless a⁰=0; a line in (b4,b5): a = −1.6330 − 0.015625 b4 − 0.0484375 b5 → a=0 ⇔ b4 = −104.5 − 3.1 b5. The candidate (86,−30) is NOT on it; the known zero-free strip (b4∈[68,128], b5∈[−44,−24]) does not meet it either (needs b5≈−56…−75 for b4 in 68…128). Step 29's cancellation therefore required h-dependent b (|b¹|~0.1), i.e. an unphysical h-dependent operator: Step 29's "0 zeros" is NOT a statement about a fixed operator.
- Revised reading: for a FIXED operator with a<0 on the full dS past cone, the unmodified mean GCB has a real positive zero ~√(−2a)h (from the uncancelled IR pole) — shared by minimal; a physical fix is a finite-region/IR cutoff (Belenchia W₁) or a=0.
- **Next (Kaggle):** (i) find certified zero-free flat points with a=0 (L=5 line b4=−104.5−3.1b5, and higher L with a=0 as an extra constraint) — then the pole vanishes at O(h²) with constant coefficients; (ii) fix the −6h² vs −8h² gap by an independent numeric g(0) at small h for a flat-admissible b (done in a Kaggle job: compute g_dS(Z small)−pole for L5cand at h=0.05,0.1).
Note (Step 30): the real positive zero solves c/Z − Z − r = 0 → Z² + rZ − c = 0 with c = −2a h²: for ANY a<0 there is a positive root, so making |a| small only moves it toward 0, it cannot remove it. Only a = 0 exactly (c=0) removes it; a>0 flips c<0 but Lemma A makes a>0 flat-unstable. So the zero-free flat strip must be searched at a=0 exactly (boundary case: g(−∞)→0, the cut-count assumption arg g(−∞)=arg a fails; needs its own asymptotic analysis). Kaggle job to be written once fixcount/fixrobust return.

### Step 30 numeric result (Kaggle gcb-ds-g0check COMPLETE, 2026-12-06): derivation CONFIRMED, my −6h² assumption WRONG
Residue ≈ −2a h² (L5cand: 0.002733 vs pred 0.002743 at h=0.03; 0.02941 vs 0.03047 at h=0.1; minimal and MILP8 likewise). g(Z)−pole at small Z ≈ −8h² (h=0.03: −0.00715 vs −8h²=−0.0072; h=0.05: −0.0191 vs −0.0200; h=0.1: −0.0695 vs −0.080, O(h⁴) drift), same for minimal. So g(0)=−8h², NOT −6h²=−R l²/2; the 2h² excess is not yet understood. Step 29 / gcb-ds-fixrobust used −6h² (a-reset), so their counts assume a slightly wrong g(0). a0-scan job had the same mpc→float bug; fixed and relaunched (v2).

### Step 31: a=0 scan (Kaggle gcb-a0-scan COMPLETE, 2026-12-06 10:30; `computations/kaggle/gcb-a0-scan/out/scan_a0.json`) NEGATIVE
Controls OK (minimal L=3: 2 zeros; L5 (86,−30): 0). a=0 exactly, zeros inside R=400/1500/6000 (stable across R; arc winding matches the Sonnet-derived asymptotic g̃~8πb₀/Z², unverified): L=5 line b5∈[−90,−45] (40 pts): all 8 zeros; L=6 (40 random pts, |b|≤120): 8 or 10 zeros; L=7 (40): 6, 8 or 10 zeros. **No zero-free point with a=0 found** (sampled, not exhaustive; |b|≤120).
Consequence: within the sampled region the dS IR pole zero cannot be removed with constant coefficients by taking a=0; the full-past-cone mean GCB keeps a positive real zero (c=−2a h²>0) unless the kernel is cut off in the IR (finite region, Belenchia W₁) or b depends on h. So **de Sitter stability is NOT established for any fixed operator**; keep it out of claims. The flat 4D result is unaffected.

### Step 29b: robustness (Kaggle gcb-ds-fixrobust COMPLETE; `computations/kaggle/ds-fixrobust/out/ds_fixrobust.json`) UNVERIFIED, non-rigorous
Pole cancelled by four δb choices (min-norm; top coefficient only; b0 only; min-norm WITHOUT resetting a), h=0.1 and 0.2, ~240-edge contour. Zeros (winding): minimal = **2** in the three a-reset variants (3 without a-reset at both h); L5cand and MILP6–14 = **0** in the three a-reset variants at both h. Without a-reset: 1 zero for all certified at h=0.1 (MILP6–14 at h=0.2: 0 for L≥7, 1 for L5/MILP6). Result is independent of which coefficient absorbs the pole shift (|δb| 1e-3…4e-2), but depends on g(0) when a is not reset (g(0)=−6h² assumed; derivation/numerics say −8h², Step 30). Still: with the pole removed and g(0)=O(h²) negative, certified operators stay zero-free, minimal keeps 2 — the same as flat. This is a statement about an h-DEPENDENT (pole-cancelled) operator, not a fixed one (Step 30/31). Not claimed anywhere.
