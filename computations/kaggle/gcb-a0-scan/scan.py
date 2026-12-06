"""Scan of 4D GCB (arXiv:1403.1622) for IR-admissible b with a = 0 EXACTLY and no zeros of g~ on C\\(-inf,0] (Z=0 excluded).

ASYMPTOTICS for a = 0 (derived here).  g~(Z) = a + 4 pi Z^(-1/2) sum_n b_n C^n/n! I_n(Z),
I_n = int_0^inf s^(4n+2) e^(-C s^4) K_1(sqrt(Z) s) ds.  For |Z| -> infinity in |arg Z|<pi, K_1(ws) confines
s ~ 1/sqrt(Z) (Watson's lemma): expand e^(-C s^4) = sum_j (-C)^j s^(4j)/j!, use
  int_0^inf s^m K_1(w s) ds = 2^(m-1) w^(-m-1) Gamma(m/2+1) Gamma(m/2),   m = 4(n+j)+2, w = sqrt(Z).
Every term with n+j=N has the same m, so (no logs, no odd powers)
  g~(Z) ~ a + sum_N c_N Z^(-2-2N),
  c_N = 4 pi 2^(4N+1) (2N+1)! (2N)! C^N/N! * sum_{n<=N} binom(N,n) (-1)^(N-n) b_n   (N-th finite difference of b).
So for a != 0, g~ -> a (arg g(-inf) = arg a, cut-count valid).  For a = 0, with N0 the first N with c_N != 0
(generically N0 = 0, c_0 = 8 pi b_0, i.e. g~ ~ 8 pi b_0 / Z^2) g~ ~ c_N0 Z^(-p), p = 2+2*N0.
On the big arc theta: -pi -> pi, arg g changes by -2 pi p, i.e. arc winding = -p; the real cut edges
(approached from above/below) carry the compensating phase.  Zeros inside radius R = total winding of the
keyhole (arc + upper edge + small circle + lower edge), no assumption on arg g(-inf).  Beyond R no zeros
iff g~ ~ c Z^(-p) (checked: ratio g/(c Z^-p) -> 1 at the three radii) with c != 0.

Contour is assembled from pieces (arc at each R; log-spaced edge pieces eps..400..1500..6000; small circle) so the edge
phase is shared between radii.  Control: L=3 minimal (expect 2 zeros), L=5 (b4,b5)=(86,-30) (expect 0).
Functions copied verbatim from computations/causal-set-stability/gcb.py (series basis_values4_series with extra
`target` precision arg so |g| ~ R^-p tiny values keep digits).
"""
from functools import lru_cache

import mpmath as mp
F = lambda x: float(mp.re(x))

mp.mp.dps = 30


def C_D(D):
    return (mp.pi / 4) ** (mp.mpf(D - 1) / 2) / (D * mp.gamma(mp.mpf(D + 1) / 2))


def basis_integral(n, Z, D):
    """I_n(Z) for complex Z off the cut (principal branch)."""
    C = C_D(D)
    nu = mp.mpf(D) / 2 - 1
    w = mp.sqrt(Z)
    p = mp.mpf(D) * (n + mp.mpf(1) / 2)
    f = lambda s: s ** p * mp.exp(-C * s ** D) * mp.besselk(nu, w * s)
    # the Gaussian-like factor exp(-C s^D) kills the integrand by s ~ 4
    return mp.quad(f, [0, 0.5, 1, 1.5, 2, 3, 5, mp.inf])


def basis_values(Z, D, L):
    """[a-coefficient, b_0..b_L coefficients] so that g~(Z) = a*1 + sum b_n * B_n(Z)."""
    C = C_D(D)
    pref = 2 * (2 * mp.pi) ** (mp.mpf(D) / 2 - 1) * Z ** (mp.mpf(2 - D) / 4)
    return [mp.mpf(1)] + [pref * C ** n / mp.factorial(n) * basis_integral(n, Z, D) for n in range(L + 1)]


def gtilde(Z, a, b, D):
    vals = basis_values(mp.mpc(Z), D, len(b) - 1)
    return a * vals[0] + mp.fsum(bn * v for bn, v in zip(b, vals[1:]))


# ---------------------------------------------------------------- IR conditions (even D)

def ir_system_even(D, L):
    """Linear equations M b = r (even1, even3) for D = 2N+2, and the even2 map b -> a."""
    N = (D - 2) // 2
    C = C_D(D)
    rows, rhs = [], []
    for k in range(N + 2):  # even1, k = 0..N+1
        rows.append([mp.gamma(n + mp.mpf(k + 1) / (N + 1)) / mp.factorial(n) for n in range(L + 1)])
        rhs.append(mp.mpf(0))
    q = mp.mpf(N + 2) / (N + 1)  # even3
    rows.append([mp.gamma(n + q) * mp.digamma(n + q) / mp.factorial(n) for n in range(L + 1)])
    rhs.append(2 * (-1) ** N * mp.factorial(N + 1) / mp.pi ** N * D ** 2 * C ** q)
    a_of_b = lambda b: -(2 * (-1) ** (N + 1) * mp.pi ** N / (mp.factorial(N) * D ** 2 * C)) * mp.fsum(
        bn * mp.digamma(n + 1) for n, bn in enumerate(b))
    return mp.matrix(rows), mp.matrix(rhs), a_of_b


def ir_system_odd(D, L):
    N = (D - 1) // 2
    C = C_D(D)
    rows, rhs = [], []
    for k in range(N + 1):  # odd1
        rows.append([mp.gamma(n + mp.mpf(2 * k + 2) / (2 * N + 1)) / mp.factorial(n) for n in range(L + 1)])
        rhs.append(mp.mpf(0))
    q = mp.mpf(2 * N + 3) / (2 * N + 1)  # odd3
    rows.append([mp.gamma(n + q) / mp.factorial(n) for n in range(L + 1)])
    rhs.append(4 * (-1) ** (N - 1) * mp.gamma(N + mp.mpf(3) / 2) / mp.pi ** (N + mp.mpf(1) / 2) * D * C ** q)
    a_of_b = lambda b: -((-1) ** N * mp.pi ** (N + mp.mpf(1) / 2) / (D * C * mp.gamma(N + mp.mpf(1) / 2))) * mp.fsum(b)
    return mp.matrix(rows), mp.matrix(rhs), a_of_b


def ir_system(D, L):
    return ir_system_even(D, L) if D % 2 == 0 else ir_system_odd(D, L)


def admissible_affine(D, L):
    """Particular solution b* and a null-space basis {v_i}: every IR-admissible b = b* + sum t_i v_i."""
    M, r, a_of_b = ir_system(D, L)
    m, k = M.rows, M.cols
    if k == m:
        return [mp.lu_solve(M, r)[i] for i in range(k)], [], a_of_b
    # free parameters t_i = b_{m+i} (the extra layers); solve the first m coefficients exactly
    M0 = mp.matrix([[M[i, j] for j in range(m)] for i in range(m)])
    bstar = mp.lu_solve(M0, r)
    bstar = [bstar[i] for i in range(m)] + [mp.mpf(0)] * (k - m)
    null = []
    for j in range(m, k):
        col = mp.lu_solve(M0, mp.matrix([M[i, j] for i in range(m)]))
        null.append([-col[i] for i in range(m)] + [mp.mpf(1) if jj == j else mp.mpf(0) for jj in range(m, k)])
    return bstar, null, a_of_b


# ---------------------------------------------------------------- zero counting (argument principle)

def keyhole_contour(R, eps):
    """Points along: big circle (angle -pi..pi, CCW), upper cut edge -R -> -eps,
    small circle around 0 (CW, through the right half), lower cut edge -eps -> -R.
    Cut-edge points carry a sign of +/- i0 via a tiny imaginary part."""
    tiny = mp.mpf(10) ** (-(mp.mp.dps - 8))
    segs = []
    segs.append(("arc", lambda t: R * mp.expj(mp.pi * (2 * t - 1) * (1 - 1e-12))))       # -pi -> pi
    segs.append(("upper", lambda t: -R + (R - eps) * t + 1j * tiny))                      # -R -> -eps (above)
    segs.append(("small", lambda t: eps * mp.expj(mp.pi * (1 - 2 * t) * (1 - 1e-12))))  # pi -> -pi (CW)
    segs.append(("lower", lambda t: -eps - (R - eps) * t - 1j * tiny))                    # -eps -> -R (below)
    return segs


def winding(fun, segs, max_dphase=0.3, n0=64, max_depth=14):
    """Total change of arg(fun) along the contour / 2pi, with adaptive refinement."""
    total = mp.mpf(0)
    for _, z_of_t in segs:
        ts = [mp.mpf(i) / n0 for i in range(n0 + 1)]
        vals = [fun(z_of_t(t)) for t in ts]
        stack = list(zip(ts[:-1], ts[1:], vals[:-1], vals[1:], [0] * n0))
        while stack:
            t0, t1, f0, f1, d = stack.pop()
            dph = mp.arg(f1 / f0)
            if abs(dph) > max_dphase and d < max_depth:
                tm = (t0 + t1) / 2
                fm = fun(z_of_t(tm))
                stack.append((tm, t1, fm, f1, d + 1))
                stack.append((t0, tm, f0, fm, d + 1))
            else:
                total += dph
    return total / (2 * mp.pi)


# ---------------------------------------------------------------- fast exact series (D = 4)
# K_1(x) = 1/x + I_1(x) ln(x/2) - (x/4) sum_k [psi(k+1)+psi(k+2)] (x^2/4)^k / (k!(k+1)!)
# with x = sqrt(Z) s, multiplied by Z^(-1/2) s^(4n+2) e^(-C s^4) and integrated term by term using
#   M(m) = int s^m e^(-C s^4) ds = Gamma((m+1)/4) / (4 C^((m+1)/4))
#   L(m) = int s^m ln(s) e^(-C s^4) ds = M(m) (psi((m+1)/4) - ln C) / 4
# gives J_n(Z) = Z^(-1/2) I_n(Z) = M(4n+1)/Z + sum_k Z^k (alpha_nk + beta_nk ln Z), entire in Z apart
# from the 1/Z pole (cancelled by the IR conditions) and ln Z (principal branch = the cut).

def _M(m, C):
    m = mp.mpf(m)
    return mp.gamma((m + 1) / 4) / (4 * C ** ((m + 1) / 4))


def _L(m, C):
    m = mp.mpf(m)
    return _M(m, C) * (mp.digamma((m + 1) / 4) - mp.log(C)) / 4


@lru_cache(maxsize=None)
def series_coeffs4(n, K, dps):
    with mp.workdps(dps):
        C = C_D(4)
        pole = _M(4 * n + 1, C)
        alpha, beta = [], []
        for k in range(K):
            w = (mp.mpf(1) / 4) ** k / (mp.factorial(k) * mp.factorial(k + 1))
            m = 4 * n + 3 + 2 * k
            beta.append(w * _M(m, C) / 4)
            alpha.append(w * (_L(m, C) - mp.log(2) * _M(m, C)) / 2
                         - w * (mp.digamma(k + 1) + mp.digamma(k + 2)) * _M(m, C) / 4)
        return pole, alpha, beta


def series_plan(absZ, nmax, target=25):
    """(K, dps) for the 4D series at |Z| = absZ, n <= nmax. The terms w_k M(4n+3+2k) |Z|^k peak at
    k* ~ (c|Z|)^(2/3) with size 10^lost while the sum is O(1): dps = target + lost + margin, and K is
    where terms have fallen 10^(dps+5) below the peak (computed from log-gamma, not a guess)."""
    import math
    C = math.pi / 24
    lz = math.log(max(absZ, 1e-300))
    def lt(k):  # log10 of term k for n = nmax (largest moments)
        m = 4 * nmax + 3 + 2 * k
        return (k * (lz - math.log(4)) - math.lgamma(k + 1) - math.lgamma(k + 2)
                + math.lgamma((m + 1) / 4) - (m + 1) / 4 * math.log(C)) / math.log(10)
    k, peak = 0, lt(0)
    while True:
        k += 1
        v = lt(k)
        peak = max(peak, v)
        if k > 10 and v < lt(k - 1) and v < peak - (target + max(0.0, peak) + 15):
            break
    lost = max(0.0, peak)
    dps = int(target + 1.2 * lost + 15)
    return k + 10, dps


def _bucket(K, dps):
    return 64 * (-(-K // 64)), 32 * (-(-dps // 32))


def basis_values4_series(Z, L, K=None, dps=None, target=25):
    """Same output as basis_values(Z, 4, L) but via the exact series. Z = x +/- i0 on the cut is
    handled by passing a tiny imaginary part (only its sign matters for ln Z).
    Default K, dps come from series_plan (dps grows like |Z|^(2/3), the series cancellation)."""
    Z = mp.mpc(Z)
    Kp, dp = series_plan(float(abs(Z)), L, target)
    K = K or Kp
    dps = dps or dp
    Kb, db = _bucket(K, dps)
    with mp.workdps(dps):
        C = C_D(4)
        lnZ = mp.log(Z)
        out = [mp.mpf(1)]
        for n in range(L + 1):
            pole, alpha, beta = series_coeffs4(n, Kb, db)
            alpha, beta = alpha[:K], beta[:K]
            s = pole / Z + mp.polyval(alpha[::-1], Z) + lnZ * mp.polyval(beta[::-1], Z)
            out.append(4 * mp.pi * C ** n / mp.factorial(n) * s)
        return out


def gtilde4(Z, a, b, **kw):
    vals = basis_values4_series(Z, len(b) - 1, **kw)
    return a * vals[0] + mp.fsum(bn * v for bn, v in zip(b, vals[1:]))


# ================================================================ scan driver
import json, math, os, random, sys, time
from multiprocessing import Pool

RADII = [400, 1500, 6000]
EPS = 0.01
DPS_B = 100
mp.mp.dps = DPS_B
TINY = mp.mpf(10) ** (-22)


def affine_data(L):
    bstar, null, a_of_b = admissible_affine(4, L)
    a0 = a_of_b(bstar)
    alpha = [a_of_b([bs + v for bs, v in zip(bstar, nv)]) - a0 for nv in null]
    return bstar, null, a0, alpha


def make_b(bstar, null, t):
    b = list(bstar)
    for ti, nv in zip(t, null):
        b = [x + mp.mpf(ti) * v for x, v in zip(b, nv)]
    return b


def solve_a0(data, t_rest):
    """free params t = (t0, *t_rest); choose t0 so that a = 0 exactly."""
    bstar, null, a0, alpha = data
    t0 = -(a0 + mp.fsum(al * mp.mpf(x) for al, x in zip(alpha[1:], t_rest))) / alpha[0]
    return [t0] + [mp.mpf(x) for x in t_rest]


def leading_N(b):
    """first N with N-th finite difference of b nonzero (relative to b scale)."""
    scale = max(abs(x) for x in b)
    for N in range(len(b)):
        d = mp.fsum(mp.binomial(N, n) * (-1) ** (N - n) * b[n] for n in range(N + 1))
        if abs(d) > mp.mpf(10) ** (-25) * scale:
            return N, d
    return None, mp.mpf(0)


def run_point(args):
    tag, b_str, p_exp = args
    t0 = time.time()
    mp.mp.dps = 30
    b = [mp.mpf(s) for s in b_str]
    with mp.workdps(DPS_B):
        N0, d = leading_N(b)
    Cc = C_D(4)
    if N0 is None:
        cN = mp.mpf(0); p = 2
    else:
        cN = 4 * mp.pi * 2 ** (4 * N0 + 1) * mp.factorial(2 * N0 + 1) * mp.factorial(2 * N0) * Cc ** N0 / mp.factorial(N0) * d
        p = 2 + 2 * N0
    a_val = mp.mpf(0) if p_exp is None else mp.mpf(p_exp)  # a passed in (string) via p_exp
    nz = [a_val == 0][0]

    def gfun(z):
        z = mp.mpc(z)
        tgt = 25 + int((p if nz else 0) * math.log10(max(float(abs(z)), 1.0))) + 5
        return gtilde4(z, a_val, b, target=tgt)

    def wind(f):
        return winding(gfun, [("p", f)], max_dphase=0.3, n0=64, max_depth=14)

    lnE = [mp.log(mp.mpf(x)) for x in [EPS] + RADII]
    small = wind(lambda t: EPS * mp.expj(mp.pi * (1 - 2 * t) * (1 - 1e-12)))
    up, lo = [], []
    for i in range(len(RADII)):
        l0, l1 = lnE[i], lnE[i + 1]
        up.append(wind(lambda t, l0=l0, l1=l1: mp.mpc(-mp.exp(l1 + t * (l0 - l1)), TINY)))   # -E[i+1] -> -E[i]
        lo.append(wind(lambda t, l0=l0, l1=l1: mp.mpc(-mp.exp(l0 + t * (l1 - l0)), -TINY)))  # -E[i] -> -E[i+1]
    res = {"tag": tag, "b": b_str, "a": F(a_val), "N0": N0, "p": p, "c_N0": F(cN), "radii": {}}
    for k, R in enumerate(RADII):
        arc = wind(lambda t, R=R: R * mp.expj(mp.pi * (2 * t - 1) * (1 - 1e-12)))
        total = arc + mp.fsum(up[:k + 1]) + small + mp.fsum(lo[:k + 1])
        ph = []
        for th in (0.5, 0.9):
            z = R * mp.expj(mp.pi * th)
            g = gfun(z)
            ph.append({"theta_over_pi": th, "arg_g": float(mp.arg(g)), "abs_g": float(abs(g)),
                       "ratio_to_asym": (float(mp.re(g / (cN * z ** (-p)))) if (nz and cN != 0) else None)})
        res["radii"][str(R)] = {"zeros_inside": F(total), "arc_winding": F(arc), "expected_arc": (-p if nz else 0),
                                "big_arc_samples": ph}
    res["small_circle"] = F(small)
    tot = [res["radii"][str(R)]["zeros_inside"] for R in RADII]
    near_int = all(abs(x - round(x)) < 0.1 for x in tot)
    arc_ok = all(abs(res["radii"][str(R)]["arc_winding"] - res["radii"][str(R)]["expected_arc"]) < 0.1 for R in RADII)
    ratio_ok = (not nz) or all(abs(s["ratio_to_asym"] - 1) < 0.05 for R in RADII
                               for s in res["radii"][str(R)]["big_arc_samples"] if s["ratio_to_asym"] is not None)
    res["zeros_by_R"] = [round(x) for x in tot]
    res["status"] = ("STABLE(no zeros)" if near_int and arc_ok and ratio_ok and all(round(x) == 0 for x in tot)
                     else ("ZEROS" if near_int and arc_ok and ratio_ok else "CHECK(non-integer/asymptotic mismatch)"))
    res["seconds"] = time.time() - t0
    return res


def tostr(b):
    return [mp.nstr(x, 60) for x in b]


def build_jobs():
    jobs = []
    # controls
    d3 = affine_data(3)
    jobs.append(("control_L3_minimal_expect2", tostr(make_b(d3[0], d3[1], [])), str(d3[2])))
    d5 = affine_data(5)
    jobs.append(("control_L5_b4=86_b5=-30_expect0", tostr(make_b(d5[0], d5[1], [86, -30])),
                 str(d5[2] + d5[3][0] * 86 + d5[3][1] * (-30))))
    print("L=5 a0, alpha:", mp.nstr(d5[2], 12), [mp.nstr(x, 12) for x in d5[3]], flush=True)
    # L=5 line a=0: b4 solved exactly; compare with b4 = -104.5 - 3.1 b5
    for i in range(40):
        b5 = -90 + 45 * i / 39
        t = solve_a0(d5, [b5])
        b = make_b(d5[0], d5[1], t)
        print("L5 b5=%.4f b4=%s (formula %.6f)" % (b5, mp.nstr(t[0], 12), -104.5 - 3.1 * b5), flush=True)
        jobs.append(("L5_b5=%.4f" % b5, tostr(b), "0"))
    # L=6,7: random points of the a=0 hyperplane with |b|<=120
    for L in (6, 7):
        d = affine_data(L)
        rng = random.Random(1000 + L)
        got, tries = 0, 0
        while got < 40 and tries < 200000:
            tries += 1
            rest = [rng.uniform(-60, 60) for _ in d[1][1:]]
            t = solve_a0(d, rest)
            b = make_b(d[0], d[1], t)
            if max(abs(x) for x in b) <= 120:
                jobs.append(("L%d_%d" % (L, got), tostr(b), "0"))
                got += 1
        print("L=%d: %d points after %d tries" % (L, got, tries), flush=True)
    return jobs


if __name__ == "__main__":
    out = []
    jobs = build_jobs()
    print("jobs:", len(jobs), flush=True)
    with Pool(4) as pool:
        for r in pool.imap_unordered(run_point, jobs):
            out.append(r)
            print(r["tag"], "a=%g" % r["a"], "zeros_by_R", r["zeros_by_R"], r["status"], "p=%s" % r["p"],
                  "%.0fs" % r["seconds"], flush=True)
            with open("scan_a0.json", "w") as f:
                json.dump(out, f, indent=1)
    print("DONE", flush=True)
