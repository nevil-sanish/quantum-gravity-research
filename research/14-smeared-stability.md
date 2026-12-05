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
