# 14 — Smeared (non-locality scale ε) spectrum of the L = 5 GCB candidate

Date: 2026-12-06. Status: **analytic reduction (from the source paper) + numeric identity check. The continuum-level answer is settled; the discrete fluctuation question stays open.**

## Formula (source)
1403.1622, Appendix `dampFluct` (local `.md` ~line 2153), generalising Sorkin 2007 eq. (7a) (`papers/2007-sorkin-locality-intermediate-length-scales`) to every GCB operator:
- smeared coefficients b̃ₙ = ε(1−ε)ⁿ Σ_{m≤L} C(n,m) bₘ (ε/(1−ε))ᵐ, n = 0…∞, with ε = ρ̃/ρ (ρ = sprinkling density, ρ̃ = non-locality scale);
- the paper proves: sprinkling mean of B̃_{ρ,ε} = □_{ρ̃}, the **same** continuum GCB operator with ρ → ερ (same a, bₘ).

## Consequence for stability
g̃ depends on momentum only through Z = ρ̃^(−2/D) p·p. Replacing ρ by ερ rescales Z by a positive factor, which maps ℂ∖(−∞,0] onto itself. So the smeared mean spectrum has exactly the zeros of g̃, rescaled: **the L = 5 candidate (86, −30), and the whole 64-point N = 0 region, are zero-free for every ε ∈ (0,1]**, including the values used in the literature (Sorkin 2007; Belenchia–Benincasa–Liberati 1411.6513, whose l_k is the same scale). This inherits the Arb certificate of research/13 directly; no ε-scan is needed (so no Kaggle job was run: the cut count would be identical up to the rescaling).

## Check
`computations/causal-set-stability/smeared_check.py` (mpmath, 50 digits): kernel identity Σₙ b̃ₙ xⁿ/n! e^(−x) = ε Σₘ bₘ (εx)ᵐ/m! e^(−εx) for the candidate at ε = 0.5, 0.1, 0.01, x ∈ {0.3, 2, 10, 50}: max relative error ≤ 3.1e-49 (`smeared_check.log`).

## Literature (smeared 4D GCB stability)
- 1403.1622 itself: "we have not proven here that the fluctuations ... are actually damped"; damping confirmed numerically only for the minimal 2D and 4D operators (Sorkin 2007; Benincasa–Dowker). It calls the general-GCB case "interesting to confirm".
- Spectral stability of smeared operators is not treated as a separate question anywhere we found, because it reduces to the unsmeared one (above). Screens: research/12 citer screen (abstracts only) plus one web search (2026-12-06): nothing on smeared 4D GCB stability or on fluctuations of non-minimal smeared GCBs.

## What stays open
1. **Fluctuations of the smeared candidate** B̃ (coefficients b̃ₙ) as ρ → ∞ at fixed ρ̃: not shown to be damped for non-minimal GCBs (paper says so). This is the real remaining question; a sprinkling MC (Kaggle-sized) is the next test.
2. Everything listed under "What it does NOT show" in research/13.

No new open problem is solved here: the reduction is a direct consequence of the paper's appendix.

## Step 16 result: fluctuation damping (sprinkling MC, Kaggle T4, 2026-12-06)
Script `computations/kaggle/smeared-fluct/fluct_smeared.py`, output `out/results.json`. Fixed 4D diamond V = 1000 (units ρ̃ = 1), x = top tip, Gaussian bump Φ (σ = 2, centre 3 below x), ε = V/N, smeared coefficients b̃ₙ as above.

| N | ε | reps | minimal mean ± std | L5 cand mean ± std |
|---|---|---|---|---|
| 2000 | 0.5 | 200 | 0.97 ± 8.83 | 0.23 ± 12.45 |
| 4000 | 0.25 | 200 | −0.16 ± 3.79 | −0.21 ± 3.67 |
| 8000 | 0.125 | 150 | −0.58 ± 2.41 | −0.56 ± 2.03 |
| 16000 | 0.0625 | 100 | −0.04 ± 1.56 | −0.11 ± 1.30 |
| 32000 | 0.031 | 60 | −0.30 ± 1.02 | −0.27 ± 0.80 |
| 50000 | 0.02 | 40 | −0.32 ± 0.81 | −0.25 ± 0.63 |

**Finding (numerical, one point/field):** at fixed ρ̃ the std falls steadily with N for both operators, std ∝ N^(−0.61) (minimal) and N^(−0.70) (candidate), fitted over N = 4000–50000. From N ≥ 4000 on, the candidate's std is **at or below** the minimal one's. The means agree within errors. So the smeared L = 5 candidate shows the same damping as the minimal operator here. Caveats: a proxy only (one x, one Φ, one ρ̃, no fit to the continuum □Φ value, and few reps at large N, so the std itself carries roughly 10% error). It is not a proof.
