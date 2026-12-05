"""Arb-certified zero count for the 4D GCB spectrum g~(Z) (Aslanbeigi-Saravani-Sorkin, arXiv:1403.1622).

Target: L = 5, b4 = 86, b5 = -30 (b0..b3, a fixed by the IR equations even1-even3), and a negative
control: the minimal L = 3 operator, which must certify winding 2.

Proof structure (every inequality below is evaluated in Arb ball arithmetic):

(S) Series.  g(Z) = a + P/Z + sum_k (A_k + B_k ln Z) Z^k  (the series_coeffs4 form of gcb.py, summed
    over n with weights 4 pi C^n/n! b_n).  The IR equations give EXACT identities
      even1 k=0 -> P = 0,  even1 k=1 -> B_0 = 0,  even1 k=2 -> B_1 = 0,  even2 -> A_0 = 0 (a absorbed),
      even3 -> A_1 = -1,
    so g(Z) = -Z + sum_{k>=2} (A_k + B_k ln Z) Z^k.  The script checks that the Arb enclosures of these
    five quantities contain their exact values, then uses the exact values.
    Tail bound (k >= K), per n, with m = 4n+3+2k, x = (m+1)/4 = n+1+k/2, w_k = 4^-k/(k!(k+1)!),
    M(m) = Gamma(x)/(4 C^x):
      |alpha_nk|, |beta_nk| <= w_k M(m) lam_nk,  lam_nk = ln(n+k+2) + ln(k+2) + 1
      (from -gamma <= psi(x) <= ln x for x >= 1, -ln C = ln(24/pi) < 2.04, psi(k+1)+psi(k+2) >= -0.16).
      V_k = w_k M(m) lam_nk r^k has V_{k+1}/V_k <= q_k = 2 r sqrt(x)/(4 (k+1)(k+2) sqrt C)
      (Wendel: Gamma(x+1/2)/Gamma(x) <= sqrt x; lam ratio <= 2), q_k decreasing in k.
      If q_K <= 1/2:  sum_{k>=K} |(alpha+beta l) Z^k| <= 2 V_K (1+|l|),  |Z| <= r.
      Derivative: k-th term of g' is <= k w M lam (2+|l|) r^(k-1); ratio <= 2 q_k; need 2 q_K <= 1/2.

(M) Mellin-Barnes (no cancellation, valid for every Z with |arg Z| <= pi, i.e. including both cut edges):
      Z^(-1/2) I_n(Z) = (1/2 pi i) int_{Re u = c} F_n(1-u) G(u) Z^(-(u+1)/2) du,  1 < c < p+1, p = 4n+2
    (code: shifts to p+1 < c < p+5 and adds the residue at u = p+1),
      F_n(1-u) = Gamma((p+1-u)/4) / (4 C^((p+1-u)/4)),  G(u) = 2^(u-2) Gamma((u-1)/2) Gamma((u+1)/2)
    (Mellin-Parseval with int s^(u-1) K_1(s) ds = 2^(u-2) Gamma((u-1)/2) Gamma((u+1)/2)).  The three
    Gammas decay like e^(-5 pi |tau|/8), |Z^(-iτ/2)| <= e^(pi|tau|/2), so the integral converges
    absolutely uniformly up to the cut (boundary values by dominated convergence).  Hence
      |g - a|  <= sum_n |b_n| 4 pi C^n/n! K0_n(c) |Z|^(-(c+1)/2)
      |g'|     <= sum_n |b_n| 4 pi C^n/n! K1_n(c) |Z|^(-(c+3)/2)     (extra factor |u+1|/2)
    K0, K1 = (1/pi) int_0^inf |F||G| e^(pi tau/2) (...) dtau, bounded by an upper Riemann sum of the
    majorant |Gamma(x+iy)| <= prod_{j=1..m} |x-j+iy| * Gamma(x0) * sqrt(pi y / sinh(pi y))  (x0 = x-m in
    (0,1]; product formula: |Gamma(x+iy)/Gamma(x)| is increasing in x), with
    pi y/sinh(pi y) <= min(1, 4 pi y e^(-pi y)) for pi y >= 0.35, plus an explicit tail beyond T
    (Q(tau) e^(-pi tau/16) decreasing for tau >= 16 E/pi => tail <= (16/pi) Phi_maj(T)).
    The normalisation of (M) is checked numerically against the series (mpmath quad, not rigorous).

(E) Exterior |Z| >= R: |g - a| < |a|  =>  no zeros.
(D) Inner disk 0 < |Z| <= eps: g = -Z (1 - E), |E| <= sum_{k>=2} (|A_k|+|B_k|(|ln eps|+pi)) eps^(k-1)
    + tail/eps < 1 (each term increasing in r on (0,1)) => no zeros.
(W) Keyhole (big arc CCW at R, upper edge -R -> -eps with ln|x| + i pi, small arc CW at eps, lower edge
    -eps -> -R with ln|x| - i pi), parametrised by (r, theta) with ln Z = ln r + i theta exactly.
    Segment [z_i, z_{i+1}] (path half-length h, midpoint z_c, h <= |z_c|/2.5) is accepted if
    delta < |g_c| where delta bounds |g(z) - g_c| on |z - z_c| <= h (disk_check: exact Taylor coefficients
    of the polynomial part to order N, Cauchy remainder on radius 2h, plus the k >= K tail).  Then
    g(segment) lies in a disk missing 0 and the continuous arg increment is
    Arg(g(z_{i+1})/g_c) - Arg(g(z_i)/g_c), each term in (-pi/2, pi/2).  Sum / 2 pi must enclose one integer.
    Edges are limits of contours at +-i eta; g extends continuously to both edges, so the count is
    the number of zeros in {eps < |Z| < R} minus the cut.
Not machine-checked: the derivation of the series (gcb.py) and of (M) from eq. (geng).
"""
import json
import math
import os
import sys
import time

try:
    import flint  # noqa
except ImportError:  # Kaggle: install python-flint (internet enabled)
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "python-flint", "mpmath"])
from flint import acb, acb_poly, arb, arb_mat, ctx

PREC = int(os.environ.get("PREC", "1024"))
ctx.prec = PREC
PI = arb.pi()
C = PI / 24
LNC = C.log()
LN2 = arb(2).log()
SQRTC = C.sqrt()


def log(*a):
    print(*a, flush=True)


def fac(n):
    return arb(math.factorial(n))


def half(k2):  # k2/2 exactly
    return arb(k2) / 2


# ------------------------------------------------------------------ IR solution in Arb

def ir_solution(L, free):
    """b0..b3 from even1 (k=0,1,2) and even3, with b_n (n >= 4) = free[n] exact; a from even2."""
    cols = list(range(L + 1))
    rows = [[half(2 * n + k + 1).gamma() / fac(n) for n in cols] for k in range(3)]
    q = [half(2 * n + 3) for n in cols]
    rows.append([q[n].gamma() * q[n].digamma() / fac(n) for n in cols])
    rhs = [arb(0), arb(0), arb(0), -64 * C ** half(3) / PI]
    for n in range(4, L + 1):
        for i in range(4):
            rhs[i] -= rows[i][n] * arb(free[n])
    A = arb_mat([[rows[i][j] for j in range(4)] for i in range(4)])
    sol = A.solve(arb_mat([[r] for r in rhs]))
    b = [sol[i, 0] for i in range(4)] + [arb(free[n]) for n in range(4, L + 1)]
    a = -(PI / (8 * C)) * sum((b[n] * arb(n + 1).digamma() for n in cols), arb(0))
    return a, b


# ------------------------------------------------------------------ collapsed series

class GCB:
    def __init__(self, a, b, R):
        self.a, self.b, self.L = a, b, len(b) - 1
        self.cn = [4 * PI * C ** n / fac(n) for n in range(self.L + 1)]
        self.babs = [x.abs_upper() for x in b]
        self.R = R
        # K: smallest with derivative-tail ratio <= 1/2 at r = 2R and tail < 2^-(PREC/2)
        K = 8
        while True:
            try:
                t = self.tail(arb(2 * R), arb(2 * R).log() + PI + 1, K, deriv=True)
                if t < arb(2) ** (-(PREC // 2)):
                    break
            except ValueError:
                pass
            K += 8
        self.K = K
        self.coeffs(K)

    def tail(self, r, labs, K=None, deriv=False):
        K = K or self.K
        tot = arb(0)
        for n in range(self.L + 1):
            x = arb(n + 1) + half(K)
            q = 2 * r * x.sqrt() / (4 * (K + 1) * (K + 2) * SQRTC)
            if deriv:
                q = 2 * q
            if not (q <= arb(1) / 2):
                raise ValueError("tail ratio not <= 1/2")
            M = x.gamma() / (4 * (x * LNC).exp())
            w = arb(1) / (arb(4) ** K * fac(K) * fac(K + 1))
            lam = arb(n + K + 2).log() + arb(K + 2).log() + 1
            if deriv:
                V = K * w * M * lam * r ** (K - 1)
                tot += self.babs[n] * self.cn[n] * (2 + labs) * 2 * V
            else:
                V = w * M * lam * r ** K
                tot += self.babs[n] * self.cn[n] * (1 + labs) * 2 * V
        return tot.abs_upper()

    def coeffs(self, K):
        A = [arb(0)] * K
        B = [arb(0)] * K
        P = arb(0)
        for n in range(self.L + 1):
            wgt = self.b[n] * self.cn[n]
            xp = half(2 * n + 1)
            P += wgt * xp.gamma() / (4 * (xp * LNC).exp())
            for k in range(K):
                x = arb(n + 1) + half(k)
                M = x.gamma() / (4 * (x * LNC).exp())
                w = arb(1) / (arb(4) ** k * fac(k) * fac(k + 1))
                Lm = M * (x.digamma() - LNC) / 4
                beta = w * M / 4
                alpha = w * (Lm - LN2 * M) / 2 - w * (arb(k + 1).digamma() + arb(k + 2).digamma()) * M / 4
                A[k] += wgt * alpha
                B[k] += wgt * beta
        A[0] += self.a
        self.ident = {"P": P, "A0": A[0], "B0": B[0], "B1": B[1], "A1+1": A[1] + 1}
        self.ident_ok = all(v.contains(0) for v in self.ident.values())
        A[0], B[0], B[1], A[1] = arb(0), arb(0), arb(0), arb(-1)  # exact IR identities
        self.A, self.B = A, B
        self.pA = acb_poly([acb(0), acb(0)] + [acb(x) for x in A[2:]])
        self.pB = acb_poly([acb(0), acb(0)] + [acb(x) for x in B[2:]])
        self.absA = [x.abs_upper() for x in A]
        self.absB = [x.abs_upper() for x in B]

    def g(self, r, th):
        """g at Z = r e^{i th}, with ln Z = ln r + i th (th = +-pi gives the +-i0 edge values)."""
        z = acb(r * th.cos(), r * th.sin())
        ell = acb(r.log(), th)
        v = -z + self.pA(z) + ell * self.pB(z)
        t = self.tail(r, r.log().abs_upper() + PI)
        return v + acb(arb(0, t), arb(0, t))

    def dmaj_series(self, rmax, labs):
        """Upper bound for |g'| on |Z| <= rmax (any branch with |ln Z| <= labs)."""
        s = arb(1)
        rp = arb(1)
        for k in range(2, self.K):
            rp = rp * rmax
            s += (k * self.absA[k] + self.absB[k] * (k * labs + 1)) * rp
        return s + self.tail(rmax, labs, deriv=True)

    def inner_E(self, eps):
        labs = eps.log().abs_upper() + PI
        s = arb(0)
        rp = arb(1)
        for k in range(2, self.K):
            rp = rp * eps
            s += (self.absA[k] + self.absB[k] * labs) * rp
        return s + self.tail(eps, labs) / eps


# ------------------------------------------------------------------ Mellin-Barnes constants

def s_up(y0, y1, pure=False):
    """Upper bound of sqrt(pi y/sinh(pi y)) on [y0, y1]."""
    if pure:
        return (4 * PI * y1).sqrt() * (-PI * y0 / 2).exp()
    if PI * y0 < arb("0.35"):
        return arb(1)
    v = (4 * PI * y1).sqrt() * (-PI * y0 / 2).exp()
    return v if v < 1 else arb(1)


def gam_up(x, y0, y1, pure=False):
    """Upper bound of |Gamma(x+iy)| for y in [y0, y1], x real, x > -1, x != 0. Returns (bound, #poly)."""
    if x < 0:  # Gamma(x+iy) = Gamma(x+1+iy)/(x+iy); the extra factor decreases in y
        gb, m = gam_up(x + 1, y0, y1, pure)
        return gb / (x ** 2 + y0 ** 2).sqrt(), m
    m = 0
    while x - m > 1:
        m += 1
    x0 = x - m
    pr = arb(1)
    for j in range(1, m + 1):
        pr *= ((x - j) ** 2 + y1 ** 2).sqrt()
    return pr * x0.gamma() * s_up(y0, y1, pure), m


def mellin_K(n, c, h=None):
    """Rigorous upper bound of (1/pi) int_0^inf |F_n(1-u)||G(u)| e^(pi tau/2) dtau, u = c + i tau."""
    h = h or arb(os.environ.get("MELLIN_H", "0.05"))
    p = 4 * n + 2
    xs = [((arb(p + 1) - c) / 4, arb(1) / 4), ((c - 1) / 2, arb(1) / 2), ((c + 1) / 2, arb(1) / 2)]
    pref = arb(2) ** (c - 2) / (4 * (xs[0][0] * LNC).exp())

    def phi(t0, t1, pure=False):
        v = pref * (PI * t1 / 2).exp()
        E = arb(3) / 2
        for x, sc in xs:
            gb, m = gam_up(x, t0 * sc, t1 * sc, pure)
            v *= gb
            E += m
        return v, E

    _, E = phi(arb(1), arb(1))
    T = max(arb(16) * E / PI, arb(40)) + 200
    N = int(float((T / h).mid())) + 1
    tot = arb(0)
    for i in range(N):
        tot += phi(i * h, (i + 1) * h)[0] * h
    tail = arb(16) / PI * phi(N * h, N * h, pure=True)[0]
    return ((tot + tail) / PI).abs_upper()


class Exterior:
    """|g - a| <= sum_n |lead_n| |Z|^-(2n+2) + sum_n |b_n| c_n K0_n(c) |Z|^-(c+1)/2,  p+1 < c < p+5.
    lead_n = residue at u = p+1 (contour shifted right past the first pole of Gamma((p+1-u)/4)):
    Z^(-1/2) I_n = 2^(p-1) Gamma(p/2) Gamma(p/2+1) Z^-(2n+2) + (1/2 pi i) int_{Re u = c} ..."""
    def __init__(self, gcb, nc=int(os.environ.get("NC", "6"))):
        self.gcb = gcb
        self.lead = []
        self.tab = []
        for n in range(gcb.L + 1):
            p = 4 * n + 2
            self.lead.append(gcb.babs[n] * gcb.cn[n] * arb(2) ** (p - 1) * arb(2 * n + 1).gamma()
                             * arb(2 * n + 2).gamma())
            self.tab.append([(c, mellin_K(n, c)) for c in
                             (arb(p + 1) + arb(4) * j / (nc + 1) for j in range(1, nc + 1))])
            log(f"  mellin n={n} done")

    def bound(self, r):
        tot = arb(0)
        for n, row in enumerate(self.tab):
            tot += self.lead[n] * r ** (-(2 * n + 2))
            best = None
            for c, K0 in row:
                v = (K0 * r ** (-(c + 1) / 2)).abs_upper()
                best = v if best is None or v.mid() < best.mid() else best
            tot += self.gcb.babs[n] * self.gcb.cn[n] * best
        return tot.abs_upper()


# ------------------------------------------------------------------ contour certification

def disk_check(gcb, r, th, h):
    """Rigorous bound delta >= sup_{|t|<=h} |g(z_c+t) - g(z_c)| (continuous branch ln z_c + log(1+t/z_c)),
    z_c = r e^{i th}, h <= r/2.5.  Taylor coefficients G_j (j <= N) of the polynomial part are exact
    (polynomial composition + log series); j > N via Cauchy on |t| = rho = 2h with the crude majorant
    M_rho of the polynomial part; plus twice the k >= K series tail on |z| <= r + h."""
    zc = acb(r * th.cos(), r * th.sin())
    ellc = acb(r.log(), th)
    rho = 2 * h
    r1 = r + rho
    labs = max((r - rho).log().abs_upper(), r1.log().abs_upper()) + 2 * PI
    Mr = r1
    rp = arb(1)
    for k in range(gcb.K):
        if k >= 2:
            Mr += (gcb.absA[k] + gcb.absB[k] * labs) * rp
        rp = rp * r1
    lnM = float(Mr.log().mid()) / math.log(2)
    N = max(8, int(lnM) + 40)
    lin = acb_poly([zc, acb(1)])
    Ac = gcb.pA(lin)
    Bc = gcb.pB(lin)
    lg = [acb(0)] + [(-1) ** (j + 1) / (j * zc ** j) for j in range(1, N + 1)]
    G = (Ac + ellc * Bc + Bc * acb_poly(lg) - lin).coeffs()
    gc = G[0]
    s = arb(0)
    hp = arb(1)
    for j in range(1, N + 1):
        hp = hp * h
        if j < len(G):
            s += G[j].abs_upper() * hp
    s += Mr * (h / rho) ** (N + 1) / (1 - h / rho)
    s += 2 * gcb.tail(r1, labs)
    return s, gc


def certify(gcb, R, eps):
    Ra, ea = arb(R), arb(eps)
    pieces = [("arc", "th", -PI, PI, Ra), ("upper", "r", Ra, ea, PI),
              ("small", "th", PI, -PI, ea), ("lower", "r", ea, Ra, -PI)]
    stats, total, nev, ndisk, minabs = {}, arb(0), 0, 0, None
    for name, kind, s0, s1, fixed in pieces:
        ev = (lambda s: gcb.g(fixed, s)) if kind == "th" else (lambda s: gcb.g(s, fixed))
        n0 = 64
        if kind == "th":
            ss = [s0 + (s1 - s0) * j / n0 for j in range(n0 + 1)]
        else:
            q = (s1 / s0).log()
            ss = [s0] + [s0 * (q * j / n0).exp() for j in range(1, n0)] + [s1]
        vals = [ev(x) for x in ss]
        nev += len(ss)
        stack = [(ss[j], ss[j + 1], vals[j], vals[j + 1], 0) for j in range(n0)]
        ptot, nseg = arb(0), 0
        while stack:
            sa, sb, ga, gb, d = stack.pop()
            sm = (sa + sb) / 2
            if kind == "th":
                rc, thc, h = fixed, sm, ((sb - sa) * fixed / 2).abs_upper()
            else:
                rc, thc, h = sm, fixed, ((sb - sa) / 2).abs_upper()
            ok = False
            if h * arb("2.5") <= rc:
                delta, gc = disk_check(gcb, rc, thc, h)
                ndisk += 1
                ok = bool(delta < gc.abs_lower())
            if ok:
                ptot += (gb / gc).arg() - (ga / gc).arg()
                nseg += 1
                ma = gc.abs_lower() - delta
                minabs = ma if minabs is None or ma < minabs else minabs
            else:
                if d > 50:
                    raise RuntimeError(f"no convergence on {name} near {sa}")
                gm = ev(sm)
                nev += 1
                stack.append((sa, sm, ga, gm, d + 1))
                stack.append((sm, sb, gm, gb, d + 1))
        stats[name] = {"segments": nseg, "darg_over_2pi": (ptot / (2 * PI)).str(12, radius=True)}
        log(f"  {name}: {nseg} segments, darg/2pi = {(ptot / (2 * PI)).str(10, radius=True)}")
        total += ptot
    return total / (2 * PI), stats, nev, ndisk, minabs


def run_case(label, L, free, R, eps, expect):
    t0 = time.time()
    log(f"=== {label}: L={L} free={free} R={R} eps={eps} prec={PREC}")
    a, b = ir_solution(L, free)
    log("  a =", a.str(20), " b =", [x.str(15) for x in b])
    gcb = GCB(a, b, R)
    log(f"  K = {gcb.K}; IR identities contain exact values: {gcb.ident_ok}",
        {k: v.str(3, radius=True) for k, v in gcb.ident.items()})
    out = {"label": label, "L": L, "free": free, "R": R, "eps": eps, "prec": PREC, "K": gcb.K,
           "a": a.str(25), "b": [x.str(25) for x in b], "ident_ok": gcb.ident_ok}
    # self-checks against quadrature values (verify_L5_86_m30.log; upper edge x+i0)
    if label.startswith("L5"):
        ref = {"-0.5": (0.5768698252034241, -0.2875432528932009),
               "-3": (-0.2988388256345733, -3.8711866769424623),
               "-9": (-5.9391477595525695, 0.3019672841585698)}
        chk = {}
        for xs, (re, im) in ref.items():
            v = gcb.g(arb(xs).abs_upper(), PI)
            chk[xs] = abs(complex(float(v.real.mid()), float(v.imag.mid())) - complex(re, im))
        out["quad_check_absdiff"] = chk
        log("  quad check |diff|:", chk)
    # Mellin normalisation check (numerical, mpmath): J_0(Z) at Z = 2 from (M) vs series
    try:
        import mpmath as mp
        mp.mp.dps = 30
        Cm = mp.pi / 24
        Zm = mp.mpf(2)
        def integrand(tau):
            u = mp.mpf(1.6) + 1j * tau
            F = mp.gamma((3 - u) / 4) / (4 * Cm ** ((3 - u) / 4))
            G = 2 ** (u - 2) * mp.gamma((u - 1) / 2) * mp.gamma((u + 1) / 2)
            return F * G * Zm ** (-(u + 1) / 2)
        mel = mp.quad(integrand, [-80, -20, 0, 20, 80]) / (2 * mp.pi)
        s = mp.quad(lambda s: s ** 2 * mp.exp(-Cm * s ** 4) * mp.besselk(1, mp.sqrt(Zm) * s),
                    [0, 1, 2, 4, mp.inf]) / mp.sqrt(Zm)
        out["mellin_norm_check"] = {"mellin": str(mel), "direct": str(s)}
        log("  Mellin normalisation check: mellin", mp.nstr(mel, 15), "direct", mp.nstr(s, 15))
    except Exception as e:  # noqa
        log("  Mellin check skipped:", e)
    mb = Exterior(gcb)
    ext = mb.bound(arb(R))
    ext_ok = bool(ext < a.abs_lower())
    out["exterior_bound_|g-a|"] = ext.str(5)
    out["exterior_ok"] = ext_ok
    log(f"  exterior |Z|>={R}: |g-a| <= {ext.str(5)} vs |a| = {a.str(8)}: {ext_ok}")
    E = gcb.inner_E(arb(eps))
    out["inner_E_bound"] = E.str(5)
    out["inner_ok"] = bool(E < 1)
    log(f"  inner disk |Z|<={eps}: |E| <= {E.str(5)}: {E < 1}")
    W, stats, nev, ndisk, minabs = certify(gcb, R, eps)
    out["disk_checks"] = ndisk
    Wi = round(float(W.mid()))
    w_ok = bool(W > Wi - arb(1) / 2) and bool(W < Wi + arb(1) / 2)
    out.update({"winding": W.str(15, radius=True), "winding_int": Wi, "winding_certified": w_ok,
                "pieces": stats, "evaluations": nev, "min|g|_lower_on_contour": minabs.str(5)})
    total_ok = gcb.ident_ok and ext_ok and out["inner_ok"] and w_ok
    out["zero_count_certified"] = Wi if total_ok else None
    out["expected"] = expect
    out["PASS"] = bool(total_ok and Wi == expect)
    out["seconds"] = round(time.time() - t0, 1)
    log(f"  winding = {W.str(10, radius=True)} -> {Wi} (certified {w_ok}); expected {expect}; "
        f"PASS={out['PASS']}; {nev} evals; {out['seconds']} s")
    return out


if __name__ == "__main__":
    R = float(os.environ.get("RBIG", "2000"))
    eps = float(os.environ.get("EPS", "0.05"))
    res = [run_case("MILP12", 12, {4: "0.6783266488504089", 5: "-3.165978933135544", 6: "-3.165978933135544", 7: "-0.5333118919507246", 8: "3.165978933135544", 9: "3.165978933135544", 10: "3.165978933135544", 11: "-2.1078066397473862", 12: "-3.165978933135544"}, R, eps, 0),
           run_case("MILP14", 14, {4: "2.1483179560631425", 5: "-1.2358511296825374", 6: "-2.1483179560631425", 7: "-2.1483179560631425", 8: "-0.457183939723309", 9: "2.1483179560631425", 10: "2.1483179560631425", 11: "2.1483179560631425", 12: "1.3415702916415952", 13: "-2.1483179560631425", 14: "-2.1483179560631425"}, R, eps, 0)]
    outdir = os.environ.get("OUTDIR", ".")
    with open(os.path.join(outdir, "cert_result.json"), "w") as f:
        json.dump(res, f, indent=1)
    log("ALL_PASS" if all(r["PASS"] for r in res) else "NOT_ALL_PASS")
