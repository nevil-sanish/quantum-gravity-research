"""Generalized Causet Box (GCB) operators: spectrum g~(Z) and zero counting.

All formulas follow Aslanbeigi, Saravani & Sorkin, "Generalized Causal Set d'Alembertians",
arXiv:1403.1622 (local copy: papers/2014-aslanbeigi-saravani-sorkin-generalized-dalembertians/).

  g~(Z) = a + 2 (2pi)^(D/2-1) Z^((2-D)/4) sum_n b_n/n! C_D^n I_n(Z)            eq. (geng)
  I_n(Z) = int_0^inf s^(D(n+1/2)) exp(-C_D s^D) K_(D/2-1)(sqrt(Z) s) ds
  C_D    = (pi/4)^((D-1)/2) / (D Gamma((D+1)/2))

Stability criterion (their Sec. "Stability"): no zeros of g~ for Z != 0 in C minus (-inf, 0].
Values on the cut are boundary values from above/below (Z = x +/- i0, x < 0).
"""
from functools import lru_cache

import mpmath as mp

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


def basis_values4_series(Z, L, K=None, dps=None):
    """Same output as basis_values(Z, 4, L) but via the exact series. Z = x +/- i0 on the cut is
    handled by passing a tiny imaginary part (only its sign matters for ln Z).
    Default K, dps come from series_plan (dps grows like |Z|^(2/3), the series cancellation)."""
    Z = mp.mpc(Z)
    Kp, dp = series_plan(float(abs(Z)), L)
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
