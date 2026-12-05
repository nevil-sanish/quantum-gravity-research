# 01 — Step 15: smeared (ε) stability of the L = 5 GCB candidate (2026-12-06 ~03:00 IST)
- Path check row added to research/10 (on path, R3/R1).
- Source found: 1403.1622 App. dampFluct (~line 2153 of local .md): b̃ₙ = ε(1−ε)ⁿ Σ C(n,m) bₘ (ε/(1−ε))ᵐ; mean of smeared operator = □ at ρ̃ = ερ (same a, bₘ). Sorkin 2007 eq. (7a) is the 2D special case.
- Consequence: spectrum depends on Z = ρ̃^(−1/2) p·p only ⇒ zero-free for every ε. No Kaggle job run.
- Check: computations/causal-set-stability/smeared_check.py → smeared_check.log: max rel err 2.75e-49 (ε=0.5), 3.13e-49 (0.1), 3.71e-50 (0.01).
- Literature: paper states fluctuation damping unproven for general GCBs; one web search found nothing newer. Coverage: abstracts + one search.
- Files: research/14-smeared-stability.md (new), research/12 (box line), STATE.md, research/10.
- Open: fluctuation damping of the smeared candidate (sprinkling MC).
- Log written directly by the Sonnet sub-agent (not Haiku) to save tokens.
