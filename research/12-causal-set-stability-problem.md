# 12 — Attack B: a stable 4D causal-set d'Alembertian

> ## ⚠️ UNVERIFIED CANDIDATE OBSERVATION (2026-12-05 ~23:40 IST): a stable 4D GCB operator at L = 5
> Point: **L = 5, b₄ = 86, b₅ = −30**, which gives a = −1.52361816185545 and
> b = (1.58611816186, −18.6500634567, 60.3778905897, −99.3139452948, 86, −30).
> This satisfies the IR equations by construction (`admissible_affine(4,5)`).
> - **Cut-method count** (`cut_count.py`, high precision, 45 digits, 1500 points): **N = 0**, Θ/π = 0.99999999999999.
>   Re g̃ at every zero of Im g̃ on the cut is ≤ −0.865 < 0, and ρ < 0 near 0⁺. So the reviewer's sufficient condition holds.
> - **Independent 2D keyhole winding** (`contour_R40.json`, `contour_R400.json`): **0 zeros** at both R = 40 and R = 400. The far zone is safe (|g̃ − a| ≤ 0.0002 against |a| = 1.52 at R = 400).
> - **Series against quadrature** on the cut at x = −0.5, −3, −9: they agree to all digits shown.
> - **Region:** the L = 5 grid (step 2, ±500, a < 0 only; `scan_L5_T500_s2.json`) has **64 N = 0 points in one connected region**, b₄ ∈ [68, 128] and b₅ ∈ [−44, −24]. All have ρ < 0 near 0⁺, and the largest Re g̃ at an Im-zero is between −0.86 and −0.005.
> - **Novelty check (Haiku, 23:39), done:** no paper found with a stable 4D GCB, or stating that one exists. Screened: all 54 citers of 1403.1622, all 46 citers of 1411.6513, the first 100 citers of 1903.11544, and web searches. INSPIRE queries failed. arXiv:2604.17272 checked by hand: unrelated (relative locality). A Physics StackExchange question (877816) treats the existence of a stable 4D operator as open. Coverage is abstracts only, not full texts.
> - **Independent hostile Opus review (23:50), done. Verdict: no flaw found.**
>   - It independently re-solved even1–even3 from the paper: the coefficients match, with residuals below 1e-39.
>   - Its quadrature of eq. `geng` matches our series to 10 digits, including points near the cut at |Z| = 300 and 1000.
>   - It confirmed g̃ → −Z near 0 and g̃ ≈ a + 8πb₀/Z² far away. No zeros come from infinity, from near the cut, or from near 0.
>   - The criterion carries over to any finite L.
>   - Caveats: this concerns the **continuum-averaged operator only**, and only plane-wave stability. Coefficients up to about 100 worsen Sorkin's fluctuation problem for the discrete operator; quantify this. Quadrature at |Z| = 5000 and 10⁴ timed out.
>   - **Correct framing:** "a stable continuum-averaged 4D GCB operator at L = 5, answering the remark at ~line 1618 of 1403.1622". It is not stability of causal-set dynamics.
> - **CERTIFIED (Kaggle, 2026-12-06):** `computations/kaggle/arb-certify/cert.py` (python-flint / Arb interval arithmetic, prec 1024; log in `out/gcb-arb-certify.log`). Result: **ALL_PASS**.
>   - L = 5 candidate: keyhole winding = [± 1.67e-250], so **exactly 0 zeros (certified)**.
>   - Exterior |Z| ≥ 400 certified zero-free (|g̃ − a| ≤ 0.00442 < |a| = 1.5236, via a Mellin bound).
>   - Inner disk |Z| ≤ 0.05 certified zero-free (apart from Z = 0).
>   - IR identities hold exactly.
>   - Control: the minimal 4D operator is certified to have exactly 2 zeros, matching the paper.
>   - **Certificate bounds reviewed (Sonnet, 2026-12-06): SOUND**; write-up in `research/13`.
  - **Remaining caveats:** the result concerns the continuum-averaged operator, plane-wave stability only; the discrete-operator fluctuation question is open.
> - **Still to do before any claim:** direct root-finding (`roots_L5_86_m30.log`); an independent Opus review; a novelty check (papers citing 1403.1622); an Arb-certified zero-free proof; and the caveat that a stable *continuum average* does not by itself make the *discrete* causal-set operator stable.
> - **Smeared operators (2026-12-06, research/14):** by 1403.1622 App. dampFluct the ε-smeared operator's mean is the same GCB at ρ → ερ, so the candidate is zero-free for every ε (rescaling of Z). Fluctuation damping of the smeared candidate: OPEN.
> - The original authors (1403.1622, ~line 1618) wrote that they could not find any stable 4D choice. If this survives review, it answers their question **at the level of the continuum-averaged operator**.

## Why this matters for the unified equation

In causal set theory, spacetime is a discrete set of events. To get ordinary quantum field theory back (requirement **R3**), a scalar field needs a discrete wave operator whose average gives the ordinary d'Alembertian □ = ∂²ₜ − ∇². Its evolution must also be **stable**, meaning no exponentially growing modes, as part of **R1**. In 4D, the operator everyone uses is unstable. If there is no stable choice, causal-set QFT in 4D has a serious problem. If there is one, that removes a known obstacle.

## The precise problem

**Source:** Aslanbeigi, Saravani & Sorkin, *Generalized Causal Set d'Alembertians*, arXiv:1403.1622 (local copy `papers/2014-aslanbeigi-saravani-sorkin-generalized-dalembertians/`). Line numbers refer to its `.md`.

- **Operators (GCB family)** (line ~952): ρ^(−2/D) (B Φ)(x) = a Φ(x) + Σ_{n=0}^{L} bₙ Σ_{y∈Iₙ(x)} Φ(y). Here Iₙ(x) is the set of n-th past neighbours of x.
- **Spectrum** (eq. `geng`, line ~1047), with Z = ρ^(−2/D) p·p:
  g̃(Z) = a + 2(2π)^{D/2−1} Z^{(2−D)/4} Σₙ (bₙ/n!) C_Dⁿ ∫₀^∞ s^{D(n+½)} e^{−C_D s^D} K_{D/2−1}(√Z s) ds, with C₄ = π/24.
- **Recovering □** (IR equations even1–even3, lines ~1131–1145): linear equations in (a, bₙ). In 4D they need L ≥ 3. L = 3 gives the original operator a = −4/√6, b = (4, −36, 64, −32)/√6.
- **Stability criterion** (Sec. "Stability", lines ~1477–1525): the evolution has no unstable plane-wave modes **iff g̃(Z) ≠ 0 for all complex Z ≠ 0** off the branch cut (−∞, 0]. This is the authors' own criterion: unstable means a plane wave whose imaginary momentum is future-timelike. It is not a full well-posedness theorem.
- **Open statement** (lines ~1618–1623): for the minimal 4D operator there are exactly 2 unstable zeros. *"With different choices of the parameters {a, bₙ}, the number of zeros can change, but we have not been able to find any choice that would make □ρ⁽⁴⁾ stable. It would be interesting to find an analytical method to check for stability."*

**Problem.** In D = 4, find a finite L and coefficients (a ≠ 0, b₀…b_L) that satisfy the IR equations and make g̃ zero-free on ℂ∖(−∞,0] apart from Z = 0. Or prove that no such choice exists, at least within an explicit family.

## Status check (gate 1)

- No 2020–2026 paper resolving it was found.
- None of the 54 papers citing 1403.1622 (Semantic Scholar, titles and abstracts only) reports a stable 4D choice. This is not proof of absence: the INSPIRE query failed.
- Boguñá–Krioukov 2025 (arXiv:2506.18745) proposes a *local* d'Alembertian. They note that non-local ones converge only on local fields. They do not address stability, and they do not make the GCB question moot.

## Method (designed by Opus, implemented by Sonnet)

Code is in `computations/causal-set-stability/`, using a local venv with mpmath 1.4.1 and python-flint 0.9.0.

1. **Linearity.** The admissible coefficients form an affine space b = b* + Σ tᵢvᵢ with L − 3 free parameters, and g̃ is linear in (a, b). So the basis functions are computed once and every parameter point is cheap.
2. **Counting zeros.** The argument principle on a keyhole contour (a large circle, both edges of the cut, and a small circle around 0) gives the number of zeros. An independent root-finder checks it.
3. **Reproduction gate (must pass first).**
   - C₄ = π/24.
   - The minimal 2D and 4D coefficients.
   - The 2D quadrature against the closed form −Z e^{Z/2} E₂(Z/2).
   - The IR and UV asymptotics.
   - Minimal 2D has 0 zeros; minimal 4D has 2 zeros.
4. **Search.** L = 4, 5, 6. The zero count can change only where a zero crosses the cut, passes through 0, or comes in from infinity (when a → 0). Map those boundaries.

## Outcomes and how they would be reported

- **A stable choice found** would be an "**unverified candidate observation**", reported to the user immediately. It would then need: agreement between the two methods; a certified zero-free check with Arb interval arithmetic; a full novelty check; and the caveat that a stable continuum average does not prove the discrete operator is stable.
- **None found up to L = 6** is evidence consistent with ASS, not a proof. The phase-diagram boundaries might suggest a no-go argument.

## Progress log (2026-12-05, night)

- **Reproduction gate PASSED (14/14)** (`computations/causal-set-stability/gate.log`).
  - Checked: C₄ = π/24; minimal 2D and 4D coefficients; 2D quadrature against the closed form E₂ (|diff| < 1e-29); IR and UV asymptotics.
  - **Zero counts: minimal 2D gives 0, minimal 4D gives 2**, matching ASS.
- **Fast exact series** for g̃ in 4D, built by expanding K₁ termwise against moments of e^{−Cs⁴}. It matches quadrature to 1e-15 and is about 500× faster. At |Z| = 400 it is stable to 1e-35.
- **L = 4 scan** (t = b₄ ∈ [−200, 200]): reliable zero counts run from 2 to 9; **no stable point**.
  - The apparent "0 zeros" points near a(t) → 0 were artifacts: zeros escaping beyond the contour radius. Root-finding confirmed this: t = −107 has a zero at Z ≈ 42.3, and t = −102 has zeros at Z ≈ −2.32 ± 51.2i.
- **Independent Opus review** (fresh agent, second-opinion rule). It found the method sound, and added:
  1. **Exact count from the cut alone:** N = Θ/π − 1, where Θ is the continuous change in arg g̃(x+i0) as x goes from −∞ to 0⁻. No truncation radius is needed. It checked this on minimal 4D: Θ = 3π, so N = 2.
  2. **Parity:** a > 0 gives odd N, a < 0 gives even N.
  3. **Elementary result: a > 0 ⇒ unstable in every D.** g̃ is real on (0, ∞), ≈ −Z near 0 and → a > 0 at ∞, so it has a real spacelike zero. I checked this myself. *It may already be known; a literature check is needed before calling it new.* **Only a < 0 can be stable, and stability means Θ = π exactly.**
  4. **Zeros exactly on the cut are not unstable modes.** A conjugate pair passes through the cut there, so N jumps by 2.
  5. **Stieltjes form:** g̃(Z) = a − ∫₀^∞ ρ(u)/(u+Z) du with ρ(u) = G(−u). ρ must change sign. This gives a sufficient condition for stability: a < 0, ρ < 0 near 0⁺, and Re g̃ < 0 at every zero of ρ.
  6. **Precision warning:** the series loses about (0.69|Z|)^{2/3}·0.65 decimal digits. The dps rule must scale like |Z|^{2/3}, and the cut needs checking at the largest |x| used.
- **Status: nothing solved.** No stable 4D GCB has been found. The a > 0 lemma is a small theoretical observation whose novelty is unchecked.

### Small theoretical observation (Lemma A): status after literature check

**Lemma A.** For any IR-admissible GCB operator in any dimension D with a > 0, the continuum operator has an unstable mode, namely a real spacelike zero of g̃.

**Proof.** Each step uses a fact stated in arXiv:1403.1622:
1. g̃ is real for spacelike Z > 0 (stated after eq. `cmplxConj`).
2. g̃(Z) → −Z as Z → 0⁺ (eq. `IR_2`), so g̃ < 0 for small Z > 0.
3. g̃(Z) → a as Z → ∞ (UV limit; the inverse g̃⁻¹ tends to 1/a).
4. g̃ is continuous on (0, ∞).

If a > 0, the intermediate value theorem gives a zero Z₀ > 0. By the paper's own criterion (Sec. "Stability"), any zero Z ≠ 0 gives an unstable mode. ∎

**Consequence.** Only a < 0 can be stable. With the reviewer's cut formula N = Θ/π − 1, stability is equivalent to Θ = π exactly.

**Literature status (Haiku check, 2026-12-05).** Not found in arXiv:1403.1622 (which assumes a ≠ 0 and never mentions the sign of a), in Belenchia–Benincasa–Liberati arXiv:1411.6513, in the review arXiv:1903.11544, in a web search, or in the abstracts of the 54 Semantic Scholar citers. **It may still be folklore or buried in a paper we did not read.**

**Assessment.** This is an elementary observation that halves the search space. It is **not** a solution to the open problem. Label: *theoretical, elementary, novelty unconfirmed*.

### Cut-method rescan, L = 4 (sub-agent, finished ~23:28 before the session restart)
- `computations/causal-set-stability/cut_count.py` implements N = Θ/π − 1 along the cut. The precomputed basis `cut_basis.npz` has 6000 points with |x| up to ~600 and ≥ 49.9 spare digits; the dps rule scales like |Z|^{2/3}.
- **L = 4, t = b₄ ∈ [−500, 500] (step 0.25), a < 0 only: 2419 points. N = 2 (1202), 4 (1106), 6 (101), 8 (9), 10 (1). Minimum N = 2. No stable point.** Results are in `scan_L4_T500_s0.25.json`.
- Not yet re-confirmed in this session: the cut_count gate log (whether minimal 4D gives N = 2 and 2D gives 0). Rerun it before L = 5 and 6.

### Cut-method gate re-run, L = 5 scan, targeted search (sub-agent, 2026-12-05 ~23:30–23:50)
- **Gate** (`computations/causal-set-stability/cut_gate.log`):
  - GATE-identity PASSED (11/11): the R-form low-order identities hold for b* and for all three L = 6 null vectors, and the R-form matches gtilde4 at x = −0.3, −7 and −60.
  - GATE-counts PASSED: minimal 4D gives N = 2 (Θ/π = 3.000); minimal 2D (exact E₂ form) gives N = 0 (Θ/π = 1.000); L = 4 at t = 79 gives N = 2 and at t = −51 gives N = 4.
  - **Not finished:** the series-against-quadrature check at the largest |x| (≈ 3000). The direct quadrature was too slow and the process was later stopped. The series and quadrature do agree to all printed digits at x = −0.5, −3 and −9 for the L = 5 candidate (`verify_L5_86_m30.log`).
  - Note: the cut basis goes up to |x| ≈ 3000, not 600. At large |x|, Im g̃ shows roundoff sign flips; there Re g̃ ≈ a < 0, so they do not affect N or the sufficient condition.
- **L = 5 grid** (`scan56.py grid 5 500 2`; `scan_L5_T500_s2.json`). t = (b₄, b₅) ∈ [−500, 500]², step 2, giving 251,001 points; 133,945 have a < 0, and all 133,945 had status ok.
  - **N histogram: 0: 64, 2: 12,758, 4: 116,970, 6: 3,679, 8: 448, 10: 26. Minimum N = 0.**
  - The 64 N = 0 points form one narrow connected strip: b₄ ∈ [68, 128], b₅ ∈ [−44, −24], roughly b₅ ≈ −0.33 b₄ − 2, with a between −1.41 and −1.62. All have ρ < 0 near 0⁺. The largest Re g̃ at an Im-zero lies between −0.865 and −0.005.
  - The best grid point is (86, −30).
- **High-dps independent recount at (86, −30)** (`verify_candidate.py`; `verify_L5_86_m30.log`). This uses gtilde4 with the full series, a 45-digit target, a fresh grid of 1500 points plus adaptive refinement, and no use of cut_basis.npz or the R-form.
  - Result: **N = 0**, Θ/π = 0.99999999999999, maxstep 0.11, min |g̃|/min(|x|, 1) = 0.51, max Re at Im-zeros = −0.865.
  - The keyhole winding stage was stopped before it finished, as was roots.py. The parent is redoing these.
- **Targeted search** (`optimize56.py`). It minimises f = max Re g̃ over the zeros of Im g̃ on the cut, using Nelder–Mead. Only a 4-restart test was run (`opt_L5_n4_s1000.json`); the user asked for no heavy local CPU.
  - **Best: f = −0.95575 at t = (86.2669, −30.1999), a = −1.5181, N = 0.** All 4 restarts converged to this optimum.
  - Not run: L = 6.
- **L = 6:** the coarse grid (step 10 on ±500, 1.03M points) was stopped at about 93%, and no results were saved. If it is still needed, run it as a Kaggle job: `scan56.py grid 6 500 10` (about 80 s on 12 cores with OMP/BLAS threads set to 1), then refine around N = 0 or the lowest-N region with `scan56.py grid 6 T step c1 c2 c3`. The L = 5 strip embeds in L = 6 at b₆ = 0, so L = 6 has N = 0 points too.
- **Status:** an **unverified candidate observation** (see the box at the top). It is not a claim. It still needs roots.py, a keyhole check, an independent review, a novelty check and an Arb certificate.
