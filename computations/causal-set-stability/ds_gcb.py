"""Step 28 (research/16): de Sitter-invariant mean GCB spectrum.
dS4, Hubble H, non-locality scale l, h = H l; all lengths in units of l (rho~ = 1).
(1) Exact causal-interval volume. Conformally flat chart ds^2 = (d eta^2 ... )/(H eta)^2; put both points on
    r = 0 at eta1 = -e^u, eta2 = -1 (u = H tau, tau = proper time). The diamond is the flat one,
    |r| < min(eta - eta1, eta2 - eta), so V_H(u) = (4pi/3) int r^3 / eta^4 d eta (closed form below),
    V(tau) = V_H(h tau) / h^4  ->  pi tau^4 / 24 as h -> 0.
(2) By dS invariance the mean GCB maps a Casimir eigenfunction to a multiple of itself. Its eigenvalue is
    g_dS(Z) = a + sum_n b_n B_n(Z),  B_n = int_0^inf dt [sinh^3(h t)/h^3] V^n/n! e^{-V} f(t),
    where f is the decaying solution of the hyperboloid radial equation f'' + 3 h coth(h t) f' = Z f,
    f = N sinh(u)^-1 Q^1_{nu-1/2}(cosh u), nu = sqrt(9/4 + Z/h^2), normalized so f ~ 4 pi/(Z t^2), t -> 0.
    Flat limit: f -> 4 pi K1(sqrt Z t)/(sqrt Z t), B_n -> the 1403.1622 basis (gcb.basis_values, D = 4).
    Z = k^2 l^2 with dS Casimir eigenvalue -Box = -k^2 ... i.e. m^2 = -k^2 for the mode; the branch point
    moves from Z = 0 to Z = -9h^2/4 (principal series edge)."""
import mpmath as mp
mp.mp.dps = 40
PI = mp.pi

def VH(u):
    e1, e2 = -mp.e ** u, mp.mpf(-1); em = (e1 + e2) / 2
    F = lambda x, c: mp.log(-x) + 3 * c / x - 3 * c ** 2 / (2 * x ** 2) + c ** 3 / (3 * x ** 3)
    return 4 * PI / 3 * ((F(em, e1) - F(e1, e1)) - (F(e2, e2) - F(em, e2)))

def V(t, h):
    if h == 0: return PI * t ** 4 / 24
    u = h * t
    if u < mp.mpf("1e-3"):  # series to avoid cancellation: pi t^4/24 (1 + c2 u^2 ...), fitted below
        return PI * t ** 4 / 24 * (1 + _c2 * u ** 2 + _c4 * u ** 4)
    return VH(u) / h ** 4

def _fit():
    us = [mp.mpf("0.05"), mp.mpf("0.1")]
    r = [(VH(u) / (PI * u ** 4 / 24) - 1) for u in us]
    c4 = (r[1] / us[1] ** 2 - r[0] / us[0] ** 2) / (us[1] ** 2 - us[0] ** 2); c2 = r[0] / us[0] ** 2 - c4 * us[0] ** 2
    return c2, c4
_c2, _c4 = _fit()

def fker(t, Z, h):
    if h == 0 or h * t < mp.mpf("1e-6"):  # flat form: relative error O(u^2) there
        w = mp.sqrt(Z); return 4 * PI * mp.besselk(1, w * t) / (w * t)
    u = h * t; nu = mp.sqrt(mp.mpf(9) / 4 + Z / h ** 2)
    return (-4 * PI * h ** 2 / Z) * mp.legenq(nu - mp.mpf(1) / 2, 1, mp.cosh(u), type=3) / mp.sinh(u)

_NC = {}
def _norm(Z, h):
    key = (complex(Z), float(h))
    if key not in _NC:
        u = mp.mpf("1e-12"); t = u / h; nu = mp.sqrt(mp.mpf(9) / 4 + Z / h ** 2)
        raw = mp.legenq(nu - mp.mpf(1) / 2, 1, mp.cosh(u), type=3) / mp.sinh(u)
        _NC[key] = (4 * PI / (Z * t ** 2)) / raw
    return _NC[key]

NODES = None
def basis(Z, h, L, tmax=6):
    """[B_0..B_L](Z) by tanh-sinh on [0, tmax] (e^{-V} kills the rest), one f evaluation per node."""
    Z = mp.mpc(Z)
    def integrand_vec(t):
        if t == 0: return [mp.mpf(0)] * (L + 1)
        w = (mp.sinh(h * t) / h) ** 3 if h and h * t > mp.mpf('1e-6') else t ** 3
        v = V(t, h); f = fker(t, Z, h); e = mp.exp(-v) * w * f
        out, p = [], mp.mpf(1)
        for n in range(L + 1):
            out.append(e * p); p = p * v / (n + 1)
        return out
    res = [mp.mpf(0)] * (L + 1)
    for n in range(L + 1):
        pass
    # vector quadrature: reuse nodes via mp.quad on each component with a cache
    cache = {}
    def comp(n):
        def g(t):
            k = mp.nstr(t, 30)
            if k not in cache: cache[k] = integrand_vec(t)
            return cache[k][n]
        return mp.quad(g, [0, 1, 2, 3, tmax])
    return [comp(n) for n in range(L + 1)]

def gds(Z, h, a, b):
    B = basis(Z, h, len(b) - 1)
    return a + mp.fsum(bn * Bn for bn, Bn in zip(b, B))
