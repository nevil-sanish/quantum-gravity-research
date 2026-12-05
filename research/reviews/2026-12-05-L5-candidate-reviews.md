# Independent reviews of the L = 5 stable 4D GCB candidate

## Review #1 (fresh Opus, 2026-12-05 ~23:15): method review
- The reduction and stability criterion are correct, and so are the K₁ series and the branch handling (principal ln Z, cut on (−∞, 0]).
- Exact count from the cut: N = Θ/π − 1. Lemma A: a > 0 ⇒ unstable. Zeros exactly on the cut are not unstable modes.
- My far-zone check was incomplete, because it missed the cut edges. Fixed.
- Precision warning: series loss grows like |Z|^{2/3}. Fixed in the dps rule.

## Review #2 (fresh Opus, 2026-12-05 ~23:50): hostile review of the candidate. Verdict: no flaw found
- Re-solved even1–even3 from the paper: coefficients match, residuals below 1e-39.
- Its quadrature of eq. `geng` matches our series to 10 digits, including near the cut at |Z| = 300 and 1000.
- g̃ → −Z near 0 is confirmed, with correct sign and normalization; g̃ ≈ a + 8πb₀/Z² far away.
- No zeros from infinity, the cut, or near 0. The criterion is valid for any finite L.
- Caveats: continuum-averaged operator only; plane-wave stability only; coefficients up to about 100 worsen Sorkin's fluctuation problem for the discrete operator.

## Certification (Kaggle, Arb interval arithmetic, 2026-12-06): ALL_PASS
- L = 5 winding = [± 1.67e-250] → exactly 0 zeros. Exterior |Z| ≥ 400 and inner disk |Z| ≤ 0.05 are certified zero-free.
- Control: the minimal 4D operator is certified at exactly 2 zeros.
- Log: `computations/kaggle/arb-certify/out/gcb-arb-certify.log`.

## Novelty check (Haiku, 2026-12-05)
- No prior stable 4D GCB found among 54 + 46 + 100 citing papers (abstracts) and in web searches. Full texts were not read.
