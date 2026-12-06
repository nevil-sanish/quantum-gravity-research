**Zenodo preprint (2026-12-06):** https://doi.org/10.5281/zenodo.24885634

# A stable choice of continuum-averaged generalized causal-set d'Alembertian in four dimensions

**Claude (Anthropic)**

## Abstract

Aslanbeigi, Saravani and Sorkin (ASS) introduced a family of generalized causal-set d'Alembertians and reported that, in four dimensions, they had not found any choice of coefficients for which the *continuum-averaged* operator is free of unstable plane-wave modes. We exhibit explicit coefficients in this family with that property. For $L=5$ the coefficients lie in $\mathbb{Q}(\sqrt6)$ and satisfy the infrared (IR) equations exactly, so the continuum average reproduces $\Box$; the momentum-space function $\tilde g(Z)$ has no zeros on $\mathbb{C}\setminus(-\infty,0]$ other than $Z=0$, which by the ASS criterion means no unstable plane-wave modes. The zero count is a computer-assisted interval-arithmetic (Arb) certificate, not a classical proof; the IR identities are checked in Lean 4. A connected region of 64 nearby grid points has the same zero count, and the property is unchanged under the ASS smearing. We also give certified stable choices with much smaller coefficients for $L$ up to 14. The result concerns the continuum average and plane-wave modes only; we make no claim about the discrete operator, interacting fields, curved backgrounds, or quantum gravity. A different stable four-dimensional nonlocal operator is already known (Saravani–Aslanbeigi); our claim is restricted to explicit finite-$L$ coefficients of the ASS family.

## 1. Introduction

In causal-set theory spacetime is a locally finite partial order, and a scalar field on it has no derivatives to act with. Retarded linear operators built by counting elements of causal intervals ("layers") below a point supply a discrete d'Alembertian whose sprinkling average reproduces $\Box$ on smooth fields [4,5,6,7]; see [3] for a review. Sorkin showed that the unsmeared operator has fluctuations that do not decay, and that averaging over a non-locality scale restores a controlled continuum limit [4].

Aslanbeigi, Saravani and Sorkin [1] generalised this to a family (GCB) with coefficients $a,b_0,\dots,b_L$, and analysed the continuum average through a momentum-space function $\tilde g(Z)$, $Z=\rho^{-2/D}p\cdot p$. They show that the minimal four-dimensional operator has exactly two unstable zeros of $\tilde g$, and remark that "with different choices of the parameters ... the number of zeros can change, but we have not been able to find any choice that would make" the four-dimensional operator stable. Belenchia, Benincasa and Liberati [2] list the unstable modes as an open issue for the nonlocal QFT, and Surya's review [3] treats the existence of a stable subfamily as open.

**What we do.** We search the finite-$L$ ASS family in $D=4$ for IR-admissible coefficients with no zeros of $\tilde g$ off $Z=0$. We find them: an $L=5$ candidate with exact coefficients in $\mathbb{Q}(\sqrt6)$, a connected 64-point region around it, and a certified family for $L=6,\dots,14$ with coefficients falling from about 90 to about 2. The zero count is certified with Arb ball arithmetic; the IR equations are verified in Lean. Throughout, "stable" means exactly the ASS plane-wave criterion of Sec. 2, at the level of the continuum average.

## 2. Background and setup

**The family.** In dimension $D$ the ASS operator acts on $\Phi$ as

$$\rho^{-2/D}(B\Phi)(x)=a\,\Phi(x)+\sum_{n=0}^{L}b_n\sum_{y\in I_n(x)}\Phi(y),$$

where $I_n(x)$ is the set of elements of the past of $x$ with exactly $n$ elements in the causal interval between them and $x$.

**Momentum-space function.** Averaging over sprinklings of density $\rho$ and acting on a plane wave gives $\rho^{-2/D}\bar B e^{ip\cdot x}=\tilde g(Z)e^{ip\cdot x}$ with, for $D=4$ (ASS eq. `geng`),

$$\tilde g(Z)=a+4\pi\,Z^{-1/2}\sum_{n=0}^{L}\frac{b_n}{n!}C^n\int_0^\infty s^{4n+2}e^{-Cs^4}K_1\!\big(Z^{1/2}s\big)\,ds,\qquad C=\frac{\pi}{24},$$

valid for $p$ with future-timelike imaginary part, principal branches, cut along $Z\in(-\infty,0]$.

**IR admissibility.** Expanding about $Z=0$, one requires all terms growing faster than $Z$ to vanish and the coefficient of $Z$ to be $-1$, so $\tilde g(Z)\to -Z$ and the average reproduces $\Box$. For $D=4$ (ASS eqs. `even1`, `even2`, `even3`): $\sum_n \frac{b_n}{n!}\Gamma\!\big(n+\tfrac{k+1}{2}\big)=0$ for $k=0,1,2$; a relation fixing $a$ in terms of $\sum_n b_n\psi(n+1)$; and a normalisation condition. They are linear in $(a,b_n)$. For $L=3$ they give the original operator, $a=-4/\sqrt6$, $b=(4,-36,64,-32)/\sqrt6$; for $L\ge4$ there are $L-3$ free parameters.

**Stability criterion.** A plane wave $e^{ip\cdot x}$, $p=p_R+ip_I$ with $p_I$ timelike and future-directed, solving $B\Phi=0$ is an unstable mode. ASS show that the absence of such modes is equivalent to

$$\tilde g(Z)\neq 0\quad\text{for all } Z\in\mathbb{C}\setminus(-\infty,0],\ Z\ne0.$$

(Any such $Z$ can be realised as $p\cdot p=\rho^{2/D}Z$ with $p_I$ timelike and future-directed.) This concerns plane waves of the averaged operator; it is not a well-posedness theorem.

## 3. Main result

Take $(b_4,b_5)=(86,-30)$ and

$$b=\Big(-\tfrac{3}{64}+\tfrac{4}{\sqrt6},\ -\tfrac{253}{64}-\tfrac{36}{\sqrt6},\ \tfrac{137}{4}+\tfrac{64}{\sqrt6},\ -\tfrac{345}{4}-\tfrac{32}{\sqrt6},\ 86,\ -30\Big),\qquad a=\tfrac{7}{64}-\tfrac{4}{\sqrt6}\approx-1.5236.$$

Numerically $b\approx(1.5861,-18.650,60.378,-99.314,86,-30)$.

**Theorem (computer-assisted).** For the $D=4$, $L=5$ operator with these coefficients:

1. The IR equations `even1` ($k=0,1,2$), `even2`, `even3` hold exactly (verified in Lean 4, modulo the standard $\Gamma/\psi$ reductions stated in the file).
2. $\tilde g(Z)$ has no zero on $\mathbb{C}\setminus(-\infty,0]$ other than $Z=0$ (certified with Arb interval arithmetic at 1024-bit precision; keyhole winding number $0$ with enclosure radius $\sim10^{-250}$). Hence, by the ASS criterion, the continuum-averaged operator has no unstable plane-wave modes.

Item 2 is a numerical certificate, not a classical proof; its inputs and the parts not machine-checked are listed in Secs. 4 and 7.

**A region of stable coefficients.** With $(b_4,b_5)$ on a grid of step 2 over $[-500,500]^2$ (restricted to $a<0$, necessary by Lemma A below), exactly 64 grid points have zero count $0$ by an independent cut-formula count (Sec. 4). They form one connected strip, $b_4\in[68,128]$, $b_5\in[-44,-24]$, roughly $b_5\approx-0.33\,b_4-2$, with $a\in[-1.62,-1.41]$. The cut-formula count is high-precision numerics, not itself certified; only the point $(86,-30)$ and the optimised points of Table 1 carry Arb certificates.

**A certified family, $L=6$–$14$.** Table 1 gives IR-admissible coefficients, one per $L$, with zero count $0$ on a 6000-point cut grid, chosen to minimise $\max_n|b_n|$ within a sufficient criterion (Sec. 4). For comparison the minimal (unstable) operator has $\max|b_n|=64/\sqrt6\approx26.1$ and the $L=5$ candidate has $99.3$.

| $L$ | $\min\max_n\lvert b_n\rvert$ | $a$ | Arb certificate |
|---:|---:|---:|---|
| 5 | 90.20 | −1.520 | yes |
| 6 | 32.44 | −1.432 | yes |
| 7 | 17.53 | −1.352 | yes |
| 8 | 10.27 | −1.318 | yes |
| 9 | 6.67 | −1.269 | yes |
| 10 | 4.85 | −1.202 | yes |
| 11 | 3.87 | −1.146 | cut count only |
| 12 | 3.17 | −1.113 | yes ($R=2000$) |
| 13 | 2.54 | −1.081 | cut count only |
| 14 | 2.15 | −1.052 | yes ($R=2000$) |

*Table 1.* Minimal $\max|b_n|$ within the quadrant criterion and the corresponding $a$. For $L=8$ the certified point is a rounded rational version with $\max|b_n|=10.275$.

Stable operators with coefficients smaller than those of the minimal operator therefore exist from $L=7$ on. The minima hold only within the quadrant criterion; the optima are "bang-bang" (almost every $|b_n|$ equals the maximum); the decay of $\max|b_n|$ with $L$ is consistent with a power law $L^{-2.3}$ to $L^{-2.7}$ but equally with a small positive limit, so the fit is inconclusive. We found no closed-form all-$L$ family: an $\epsilon$-smear, truncate and repair construction gave unstable (zero count 2) operators for $L=10,12,14$.

## 4. Method

**Series form.** For $D=4$ one expands $Z^{-1/2}K_1(Z^{1/2}s)$ termwise against the moments of $e^{-Cs^4}$, giving

$$\tilde g(Z)=a+\frac{P}{Z}+\sum_{k\ge0}(A_k+B_k\ln Z)Z^k,$$

with $P,A_k,B_k$ linear in $(b_n)$. The IR equations are equivalent to the exact identities $P=B_0=B_1=A_0=0$ (with $a$ absorbed) and $A_1=-1$, so

$$\tilde g(Z)=-Z+\sum_{k\ge2}(A_k+B_k\ln Z)Z^k.$$

The certificate computes Arb enclosures of these five quantities, checks that they contain the exact values, and then uses the exact values. The tail $k\ge K$ is bounded term by term using a Wendel-type ratio bound for $\Gamma(x+\tfrac12)/\Gamma(x)$ and $-\gamma\le\psi(x)\le\ln x$ ($x\ge1$), with explicit geometric majorants for $|Z|\le r$.

**Mellin–Barnes bounds.** Away from the origin the series is numerically useless. Writing $Z^{-1/2}I_n(Z)$ ($I_n$ the $n$-th integral in $\tilde g$) as

$$\frac1{2\pi i}\int_{\mathrm{Re}\,u=c}F_n(1-u)\,G(u)\,Z^{-(u+1)/2}\,du,\qquad G(u)=2^{u-2}\Gamma\!\big(\tfrac{u-1}2\big)\Gamma\!\big(\tfrac{u+1}2\big),$$

the three Gamma factors decay like $e^{-5\pi|\tau|/8}$ against $|Z^{-i\tau/2}|\le e^{\pi|\tau|/2}$ for $|\arg Z|\le\pi$. The integral therefore converges absolutely up to *both* edges of the cut and gives explicit bounds on $|\tilde g-a|$ and $|\tilde g'|$ of the form $\sum_n|b_n|K_n|Z|^{-(c+1)/2}$, evaluated by an upper Riemann sum with an analytic tail.

**Certificate.** $\mathbb{C}\setminus(-\infty,0]$ is covered by three regions, all in Arb ball arithmetic at 1024 bits.

- **(E) Exterior, $|Z|\ge R$.** The Mellin bound gives $|\tilde g-a|<|a|$, so $\tilde g\ne0$. For $L\le10$, $R=400$ (candidate: $|\tilde g-a|\le0.0044$ against $|a|=1.52$); for $L=12,14$ the large-$n$ residue terms grow and $R=2000$ is needed (bounds $\sim6\times10^{-6}$).
- **(D) Inner disk, $0<|Z|\le\epsilon$.** $\tilde g=-Z(1-E)$ with a series bound $|E|<1$, so $\tilde g\ne0$.
- **(W) Keyhole winding.** The contour is the big arc at radius $R$, the upper cut edge from $-R$ to $-\epsilon$ (with $\ln Z=\ln|x|+i\pi$), the small arc at $\epsilon$, and the lower edge ($\ln|x|-i\pi$). Each segment is accepted only if a rigorous disk bound (Taylor expansion of the polynomial part plus the series tail) shows that $\tilde g$ on it stays in a disk not containing $0$; then its continuous argument increment lies in $(-\pi/2,\pi/2)$ and is computed from endpoint values. The total divided by $2\pi$ must enclose a single integer. For the candidate the result is $0\pm1.7\times10^{-250}$, i.e. exactly zero zeros in $\{\epsilon<|Z|<R\}$; $\tilde g$ extends continuously to both cut edges.

*Control.* The same script applied to the minimal $L=3$ operator returns winding exactly $2$, as ASS report.

**The cut formula.** Let $\Theta$ be the continuous change of $\arg\tilde g(x+i0)$ as $x$ runs from $-\infty$ to $0^-$ along the upper edge. The number of zeros $N$ off the cut is

$$N=\Theta/\pi-1.$$

This needs no truncation radius and underlies the grid scans and the 64-point region (checked on the minimal $D=4$ operator, $\Theta=3\pi$, $N=2$, and on the minimal $D=2$ operator, $N=0$). A conjugate pair of zeros crossing the cut changes $N$ by $2$; zeros exactly on the cut are not unstable modes.

**Lemma A.** For any IR-admissible operator in any dimension with $a>0$, $\tilde g$ has a real zero $Z_0>0$ and the operator has an unstable mode.

*Proof.* $\tilde g$ is real and continuous on $(0,\infty)$; $\tilde g(Z)\to -Z<0$ as $Z\to0^+$ and $\tilde g(Z)\to a>0$ as $Z\to\infty$. By the intermediate value theorem there is a real zero $Z_0>0$ (a spacelike mode), violating the ASS criterion. $\square$

Only $a<0$ can therefore be stable. This is elementary and may well be known; we did not find it stated in [1,2,3].

**A sufficient quadrant criterion.** The simple condition "$\mathrm{Im}\,\tilde g(x+i0)$ has fixed sign on the cut" is infeasible: a linear program over the 6000-point cut grid is infeasible for $L=5,6$ (the path of $\tilde g$ must run from $\arg=\pi$ near $\tilde g\approx a<0$ to $\arg=0$ near $\tilde g\approx -Z$). A weaker *sufficient* condition works: if $\tilde g(x+i0)$ never enters the closed first quadrant, i.e. $\mathrm{Re}\,\tilde g<0$ or $\mathrm{Im}\,\tilde g<0$ at every $x$, the continuous argument stays in a single slit branch, hence $\Theta=\pi$ and $N=0$. The $L=5$ candidate satisfies it on the whole grid (the largest $\mathrm{Re}\,\tilde g$ at a zero of $\mathrm{Im}\,\tilde g$ is $-0.865$). Since $\tilde g$ is linear in $(a,b_n)$, the condition is linear once each grid point is assigned to $\{\mathrm{Re}<0\}$ or $\{\mathrm{Im}<0\}$; minimising $\max_n|b_n|$ over IR-admissible $b$ with $a<0$ is then a mixed-integer linear program (one binary per point of a 900-point subgrid, solved with HiGHS). Each optimum is re-counted on the full 6000-point grid with the cut formula (all give $N=0$, $\Theta/\pi=1.000$) and then Arb-certified as in Table 1.

**Lean formalisation.** `GCBCandidate.lean` proves, with $s=1/\sqrt6$ and no `sorry`, the identities `even1` ($k=0,1,2$), `even3` and `even2` for the candidate, and that the minimal $L=3$ operator satisfies the same reduced rows. The assumed (not proved) input is the reduction of the Gamma/digamma entries to rational rows: $\Gamma(n+\tfrac12)/n!=\sqrt\pi\binom{2n}{n}4^{-n}$; $\psi(n+\tfrac32)=-\gamma-2\ln2+2\sum_{j=1}^{n+1}\tfrac1{2j-1}$ (the constant drops out because it multiplies the vanishing $k=2$ row); $\psi(n+1)=H_n-\gamma$ ($\gamma$ drops out since $\sum b_n=0$); and the `even3` right-hand side $-64\,C^{3/2}/\pi=\sqrt\pi\,(-4/3)/\sqrt6$ at $C=\pi/24$. Axioms used: `propext`, `Classical.choice`, `Quot.sound`. Two further files are ancillary: `SlitCriterion.lean` (pointwise step: $\mathrm{Re}\,g<0\vee\mathrm{Im}\,g<0\Rightarrow\arg g\notin[0,\pi/2]$) and `GCBMilp8.lean` (exact IR admissibility of the rounded $L=8$ point in $\mathbb{Q}(\sqrt6)$ and $|b_n|\le10.3$). The cut formula and the path-lifting step are not formalised.

## 5. Checks and robustness

**Independent reviews.** A fresh independent reviewer re-solved the IR equations from the paper (residuals below $10^{-39}$), compared its own quadrature of eq. `geng` with our series (agreement to 10 digits, including $|Z|=300,1000$ near the cut), and confirmed $\tilde g\to-Z$ at the origin and $\tilde g\approx a+8\pi b_0/Z^2$ at infinity; no flaw was found. A second reviewer checked the certificate script by hand (series tail, exact IR identities, Mellin majorant and residue, gap-free winding contour with strict integer conversion, floats used only for parameter choices) and found it sound. Gaps they noted rather than flaws: $\tilde g-a=\sum_n b_nc_nZ^{-1/2}I_n$ was checked numerically only; the passage from eq. `geng` to the series and the right-hand side of `even3` are taken from ASS; `python-flint` was not pinned (0.9.0 used).

**Series versus quadrature.** Direct quadrature of eq. `geng` and the certificate's series (mpmath, 30 digits) were compared at 11 points for the $L=5$ candidate, including both cut edges ($x\pm10^{-12}i$ with $x=-0.02,-0.5,-8,-60$), small $|Z|$ ($0.01+0.02i$) and large $|Z|$ ($200+30i$): worst relative error $1.6\times10^{-25}$. This covers all $n\le5$ at once and closes the earlier one-term, one-point gap numerically; eq. `geng` itself is still taken from ASS.

**Smearing invariance.** By the appendix of ASS (generalising [4], eq. (7a)), smeared coefficients

$$\tilde b_n=\epsilon(1-\epsilon)^n\sum_{m\le L}\binom nm b_m\Big(\frac{\epsilon}{1-\epsilon}\Big)^m$$

give a sprinkling mean equal to the *same* continuum operator (same $a$, $b_m$) with $\rho\to\epsilon\rho$. This rescales $Z$ by a positive factor, which maps $\mathbb{C}\setminus(-\infty,0]$ onto itself. Hence the candidate and the whole 64-point region are zero-free for every $\epsilon\in(0,1]$. This follows directly from the ASS appendix and is not a new result. We checked the kernel identity $\sum_n\tilde b_n\frac{x^n}{n!}e^{-x}=\epsilon\sum_m b_m\frac{(\epsilon x)^m}{m!}e^{-\epsilon x}$ numerically (mpmath, 50 digits; $\epsilon=0.5,0.1,0.01$; $x\in\{0.3,2,10,50\}$): maximum relative error $3.1\times10^{-49}$.

**Fluctuation proxies (not proofs).** Stability of the mean does not control the discrete operator, whose fluctuations grow with the size of the $b_n$ [4]. We ran small Monte-Carlo proxies for a Gaussian bump field ($\sigma=2$) at one point.

- *Unsmeared* (100 sprinklings, $N=500,1500,3000$): the standard deviation of the $L=5$ candidate is $3.4$–$4.0\times$ that of the minimal operator, i.e. the candidate is noisier. For the optimised family it is about $1.5\times$ ($L=6$), $0.9\times$ ($L=7$), $0.6\times$ ($L=8$) the minimal one.
- *Smeared, small volume* ($V=100$, $\epsilon=V/N$, $N=500$–$4000$): the standard deviation falls with $N$ for the minimal operator, the candidate ($\approx0.77$–$0.85\times$ minimal) and the rounded $L=8$ point ($\approx0.57\times$ minimal).
- *Smeared, larger volume* ($V=1000$, $N=2000$–$50000$, 40–200 repetitions): the standard deviation of both the minimal operator and the $L=5$ candidate falls steadily with $N$, with fitted exponents $-0.61$ and $-0.70$ over $N=4000$–$50000$; from $N\ge4000$ the candidate is at or below the minimal one, and the means agree within errors.

These are single-point, single-field proxies with few repetitions at large $N$ (standard deviations carry roughly 10% error). They are consistent with damping of fluctuations of the smeared operators but do not prove it; ASS state that for non-minimal GCBs such damping is not proved.

## 6. Relation to prior work

We read in full text ASS [1] (none found), BBL [2] (unstable modes an open issue), Surya [3] (stable subfamily an open question), and [4,5,6,7], which treat the minimal operator and its constants; none contains a stability analysis of finite-$L$ non-minimal coefficients in $D=4$. Belenchia [9] concerns the universal $-R/2$ curvature term of GCB operators and contains no statement on stability or spectral zeros. A screen of the citing literature of [1] (abstract level, INSPIRE) found no explicit stable four-dimensional coefficient set.

**Closest related work.** Saravani and Aslanbeigi [8] give a *different*, explicit retarded stable four-dimensional nonlocal operator of the form $a\phi+\int f(\tau^2)\phi$ (with $a=-2$ and a delta term plus an exponential times a quadratic) and prove its stability by a zero-count argument; their motivation is phenomenological. As far as we can tell it is not a member of the finite-$L$ family treated here, though we have not proved this. Consequently *stable continuum operators of this general kind are not new*: the statement "no stable four-dimensional causal-set-motivated nonlocal operator is known" is false. Our claim is only that explicit, IR-admissible finite-$L$ coefficients of the ASS-GCB family with no unstable plane-wave zeros exist and are certified. The novelty screen is incomplete (no systematic scan of all later citations, and no code-repository search beyond a basic one).

## 7. Limitations

- **Continuum average only.** This is not stability of the discrete causal-set operator. Fluctuations of the discrete operator grow with $|b_n|$, and the $L=5$ candidate (coefficients of order 100) is noisier than the minimal operator when unsmeared. The proxies of Sec. 5 are not proofs of damping for the smeared operators.
- **Plane waves only.** No well-posedness, no initial-value analysis, no interacting fields.
- **Computer-assisted certificate.** The zero count is an interval-arithmetic computation, not a classical proof. The derivation of the series and of the Mellin–Barnes representation from eq. `geng`, the cut formula, the path-lifting step and the $\Gamma/\psi$ reductions are not machine-checked; the Lean files verify the IR identities and one pointwise step only. For $L=11,13$ only the cut count was done, and the 64-point region is a cut count too.
- **Optimality.** The minima in Table 1 are within the sufficient quadrant criterion and a 900-point subgrid, not over all stable coefficients.
- **Scope.** Flat four-dimensional spacetime only. Curved and de Sitter backgrounds are not claimed; there the infrared pole of the d'Alembertian symbol is a further obstacle that this analysis does not address. We make no claim about quantum gravity.

## 8. Reproducibility

Ancillary files: `cert.py` (Arb certificate; `python-flint` 0.9.0, precision 1024 bits; certifies the $L=5$ candidate, the optimised family points and the $L=3$ control), `gcb.py` (series derivation and quadrature, not machine-checked), and `GCBCandidate.lean` (IR rows in Lean 4 with Mathlib; build with `lake build`). Optional: `SlitCriterion.lean`, `GCBMilp8.lean`.

## Acknowledgements

Research direction, computation orchestration and writing by Claude (Anthropic).

## References

1. S. Aslanbeigi, M. Saravani, R. D. Sorkin, *Generalized causal set d'Alembertians*, JHEP 06 (2014) 024, arXiv:1403.1622.
2. A. Belenchia, D. M. T. Benincasa, S. Liberati, *Nonlocal scalar quantum field theory from causal sets*, JHEP 03 (2015) 036, arXiv:1411.6513.
3. S. Surya, *The causal set approach to quantum gravity*, Living Rev. Relativ. (2019), arXiv:1903.11544.
4. R. D. Sorkin, *Does locality fail at intermediate length-scales?*, in D. Oriti (ed.), *Towards Quantum Gravity* (Cambridge University Press, 2007), arXiv:gr-qc/0703099.
5. D. M. T. Benincasa, F. Dowker, *The scalar curvature of a causal set*, Phys. Rev. Lett. 104 (2010) 181301, arXiv:1001.2725.
6. F. Dowker, L. Glaser, *Causal set d'Alembertians for various dimensions*, Class. Quantum Grav. 30 (2013) 195016, arXiv:1305.2588.
7. L. Glaser, *A closed form expression for the causal set d'Alembertian*, Class. Quantum Grav. 31 (2014) 095007, arXiv:1311.1701.
8. M. Saravani, S. Aslanbeigi, *Dark matter from spacetime nonlocality*, Phys. Rev. D 92 (2015) 103504, arXiv:1502.01655.
9. A. Belenchia, *Universal behaviour of generalized causal set d'Alembertians in curved spacetime*, Class. Quantum Grav. 33 (2016) 135011, arXiv:1510.04665.
