"""Exact zero count of the 4D GCB spectrum from the upper edge of the cut alone.

Count (independent-review result, research/12): for IR-admissible (a, b),
    N = Theta/pi - 1,   Theta = continuous change of arg g~(x + i0) as x runs from -inf to 0-,
with arg g~(-inf) = arg a and arg g~(0-) = 0 (g~ ~ -Z). a < 0 => Theta an odd multiple of pi.

R-form. With J_n(Z) = P_n/Z + sum_k Z^k (alpha_nk + beta_nk ln Z) (gcb.series_coeffs4) and
pref_n = 4 pi C^n / n!, the IR equations kill the pole, the Z^0 ln Z and Z ln Z terms, fix the Z
coefficient to -1 and give a = -sum b_n pref_n alpha_n0. Hence, for admissible b exactly,
    g~(Z) = -Z + sum_n b_n R_n(Z),   R_n = pref_n sum_{k>=2} Z^k (alpha_nk + beta_nk ln Z),
which has no small-Z cancellation (this is what justifies the eps end: g~/(-Z) -> 1).
On the upper cut edge Z = x < 0 is real and ln Z = ln|x| + i pi exactly (no tiny imaginary part).

Usage:
  python -u cut_count.py gate                 # identity checks, 2D/4D gates, large-|x| checks
  python -u cut_count.py precompute XMAX NPTS # basis R_n(x+i0), n <= NMAX, on a log grid -> cut_basis.npz
  python -u cut_count.py scan L ...           # see scan_* below
"""
import json
import math
import sys
import time
from multiprocessing import Pool

import mpmath as mp
import numpy as np

from gcb import C_D, _bucket, admissible_affine, gtilde4, series_coeffs4, series_plan

NMAX = 6
HERE = __file__.rsplit("/", 1)[0]


def pref(n):
    return 4 * mp.pi * C_D(4) ** n / mp.factorial(n)


# ---------------------------------------------------------------- basis on the upper cut edge

def cut_R(x, nmax=NMAX):
    """R_n(x + i0) for x < 0, n = 0..nmax, as complex mp numbers; also the worst a-posteriori
    cancellation loss (log10 max term / |result|) and the working dps."""
    x = mp.mpf(x)
    K, dps = series_plan(float(abs(x)), nmax)
    Kb, db = _bucket(K, dps)
    out, worst = [], 0.0
    with mp.workdps(dps):
        lnz = mp.log(-x) + 1j * mp.pi
        for n in range(nmax + 1):
            _, al, be = series_coeffs4(n, Kb, db)
            al, be = al[2:K], be[2:K]
            F = mp.polyval(al[::-1], x) * x * x
            G = mp.polyval(be[::-1], x) * x * x
            r = pref(n) * (F + lnz * G)
            # largest single term, for the loss estimate
            xa = abs(x)
            big = max(max(abs(al[i]), abs(be[i]) * abs(lnz)) * xa ** (i + 2) for i in range(0, len(al), max(1, len(al) // 200)))
            loss = float(mp.log10(pref(n) * big / max(abs(r), mp.mpf(10) ** (-dps))))
            worst = max(worst, loss)
            out.append(r)
    return out, worst, dps


def low_coeffs(n):
    """pref_n * (P_n, alpha_n0, beta_n0, alpha_n1, beta_n1, beta_n2)."""
    p, al, be = series_coeffs4(n, 64, 64)
    c = pref(n)
    return [c * p, c * al[0], c * be[0], c * al[1], c * be[1], c * be[2]]


def coeffs(L, t):
    bs, null, af = admissible_affine(4, L)
    b = [x + sum(mp.mpf(ti) * v[i] for ti, v in zip(t, null)) for i, x in enumerate(bs)]
    return af(b), b


# ---------------------------------------------------------------- counting from sampled values

def theta_count(xs, g, a, b0):
    """xs: increasing |x| grid (x = -xs), g: g~(x+i0) samples. Returns dict with N or a reason."""
    g = np.asarray(g)
    order = np.argsort(-xs)               # traverse from x = -XMAX up to x = -xmin
    xs, g = xs[order], g[order]
    a = float(a)
    res = {"a": a}
    far = np.abs(g - a) >= abs(a) / 2     # g[0] is at x = -XMAX
    Xreq = float(xs[np.where(far)[0][0]]) if far.any() else 0.0
    res["Xreq"] = Xreq
    tail = 8 * math.pi * abs(float(b0)) / xs[0] ** 2
    if far[0] or tail > abs(a) / 4:
        res["status"] = "unresolved(X)"
        return res
    near = np.abs(g / xs - 1)             # g~ / (-Z) with -Z = xs on the cut
    if near[-1] > 0.5:
        res["status"] = "unresolved(eps)"
        return res
    ph = np.unwrap(np.angle(g))
    steps = np.abs(np.diff(ph))
    res["maxstep"] = float(steps.max())
    res["minabs"] = float(np.min(np.abs(g) / np.maximum(np.minimum(xs, 1.0), 1e-300)))
    start = math.pi + math.atan2(g[0].imag * np.sign(a), g[0].real * np.sign(a))  # arg g ~ arg a = pi
    phi_end = start + (ph[-1] - ph[0])
    Theta = phi_end - float(np.angle(g[-1] / xs[-1])) - math.pi
    k = round((Theta / math.pi - 1) / 2)
    res["Theta_over_pi"] = Theta / math.pi
    res["resid"] = abs(Theta / math.pi - (2 * k + 1))
    res["N"] = 2 * k if a < 0 else None
    # zeros of Im g~ (= zeros of rho on the cut), excluding the endpoint 0-
    im = g.imag
    sc = np.where(np.sign(im[:-1]) * np.sign(im[1:]) < 0)[0]
    re_at = []
    for i in sc:
        w = im[i] / (im[i] - im[i + 1])
        re_at.append(float(g[i].real + w * (g[i + 1].real - g[i].real)))
    res["imzeros_x"] = [float(-xs[i]) for i in sc]
    res["re_at_imzeros"] = re_at
    res["max_re_at_imzero"] = max(re_at) if re_at else None
    res["status"] = "ok" if res["maxstep"] < 0.6 and res["resid"] < 0.05 else "check"
    return res


# ---------------------------------------------------------------- precompute

def _job(x):
    r, loss, dps = cut_R(-x)
    return [complex(v) for v in r], loss, dps


def precompute(XMAX, NPTS, xmin=1e-5, fname="cut_basis.npz"):
    xs = np.geomspace(xmin, XMAX, NPTS)
    t0 = time.time()
    with Pool(15) as pool:
        out = []
        for i, o in enumerate(pool.imap(_job, list(xs), chunksize=8)):
            out.append(o)
            if i % 500 == 0:
                print(f"  {i}/{NPTS} x={xs[i]:.4g} loss={o[1]:.1f} dps={o[2]} t={time.time()-t0:.0f}s", flush=True)
    R = np.array([o[0] for o in out])
    loss = np.array([o[1] for o in out])
    dps = np.array([o[2] for o in out])
    margin = dps - loss
    print(f"precompute done: {NPTS} pts, min(dps - loss) = {margin.min():.1f} digits, t={time.time()-t0:.0f}s")
    np.savez(f"{HERE}/{fname}", xs=xs, R=R, loss=loss, dps=dps)


def load_basis(fname="cut_basis.npz"):
    d = np.load(f"{HERE}/{fname}")
    return d["xs"], d["R"]


def g_on_grid(xs, R, b):
    bb = np.array([float(v) for v in b])
    return xs + R[:, :len(bb)] @ bb      # -Z = -x = xs


# ---------------------------------------------------------------- gate

def quad_basis_cut(x, n, dps=25):
    """B_n(x+i0) by direct quadrature, dense breakpoints (K_1 oscillates on the cut)."""
    with mp.workdps(dps):
        Z = mp.mpc(x, mp.mpf(10) ** (-dps - 10))
        w = mp.sqrt(Z)
        C = C_D(4)
        f = lambda s: s ** (4 * n + 2) * mp.exp(-C * s ** 4) * mp.besselk(1, w * s)
        pts = [mp.mpf(i) / 20 for i in range(0, 141)] + [mp.inf]
        I = mp.quad(f, pts)
        return 4 * mp.pi * C ** n / mp.factorial(n) * I / w


def series_B_cut(x, n):
    """Full B_n(x+i0) = pref (P/Z + alpha0 + beta0 lnZ + alpha1 Z + beta1 Z lnZ) + R_n, exact ln."""
    r, _, dps = cut_R(x, n)
    with mp.workdps(dps):
        P, a0, b0, a1, b1, _ = low_coeffs(n)
        lnz = mp.log(-mp.mpf(x)) + 1j * mp.pi
        x = mp.mpf(x)
        return P / x + a0 + b0 * lnz + a1 * x + b1 * x * lnz + r[n]


def gate():
    ok = True

    def check(name, cond, info=""):
        nonlocal ok
        ok &= bool(cond)
        print(f"[{'PASS' if cond else 'FAIL'}] {name} {info}", flush=True)

    mp.mp.dps = 40
    # 1. R-form identity: low-order sums for b* and every null vector, L = 6
    bs, null, af = admissible_affine(4, NMAX)
    lc = [low_coeffs(n) for n in range(NMAX + 1)]
    S = lambda b, j: mp.fsum(b[n] * lc[n][j] for n in range(len(b)))
    check("b*: pole sum = 0", abs(S(bs, 0)) < 1e-30, mp.nstr(S(bs, 0), 3))
    check("b*: Z^0 lnZ sum = 0", abs(S(bs, 2)) < 1e-30, mp.nstr(S(bs, 2), 3))
    check("b*: Z lnZ sum = 0", abs(S(bs, 4)) < 1e-30, mp.nstr(S(bs, 4), 3))
    check("b*: Z sum = -1", abs(S(bs, 3) + 1) < 1e-30, mp.nstr(S(bs, 3), 12))
    check("b*: a = -sum b alpha0", abs(af(bs) + S(bs, 1)) < 1e-30, f"{mp.nstr(af(bs), 12)} vs {mp.nstr(-S(bs, 1), 12)}")
    for i, v in enumerate(null):
        m = max(abs(S(v, j)) for j in (0, 2, 3, 4))
        check(f"null v{i}: low sums = 0 and a(v) = -sum v alpha0", m < 1e-28 and abs(af(v) + S(v, 1)) < 1e-28,
              mp.nstr(m, 3))
    # 2. R-form vs gtilde4 (independent ln via tiny imag part) off and on the cut
    a3, b3 = coeffs(3, [])
    for x in (-0.3, -7.0, -60.0):
        r, _, dps = cut_R(x, 3)
        with mp.workdps(dps):
            gR = -mp.mpf(x) + mp.fsum(bn * rn for bn, rn in zip(b3, r))
            gd = gtilde4(mp.mpc(x, mp.mpf(10) ** (-dps + 5)), a3, b3)
        check(f"R-form vs gtilde4 at x={x}", abs(gR - gd) < 1e-20 * max(1, abs(gd)), mp.nstr(abs(gR - gd), 3))
    print("GATE-identity", "PASSED" if ok else "FAILED", flush=True)
    return ok


def gate_counts(xs, R):
    ok = True
    # 4D minimal: expect Theta = 3 pi, N = 2
    a3, b3 = coeffs(3, [])
    r = theta_count(xs, g_on_grid(xs, R, b3), a3, b3[0])
    print("4D minimal:", {k: r[k] for k in ("status", "Theta_over_pi", "N", "maxstep", "Xreq")},
          "Im-zeros at x =", [round(v, 3) for v in r["imzeros_x"]], "Re there:", [round(v, 3) for v in r["re_at_imzeros"]])
    ok &= r.get("N") == 2 and r["status"] == "ok"
    # 2D minimal exact: -Z e^{Z/2} E_2(Z/2) on x + i0, a = -2 -> expect N = 0
    with mp.workdps(30):
        g2 = [complex(-mp.mpc(-x, 1e-40) * mp.exp(mp.mpc(-x, 1e-40) / 2) * mp.expint(2, mp.mpc(-x, 1e-40) / 2))
              for x in xs]
    r2 = theta_count(xs, g2, -2.0, 0.0)
    print("2D minimal:", {k: r2[k] for k in ("status", "Theta_over_pi", "N", "maxstep")})
    ok &= r2.get("N") == 0
    for t, exp in ((79, 2), (-51, 4)):
        a, b = coeffs(4, [t])
        r = theta_count(xs, g_on_grid(xs, R, b), a, b[0])
        print(f"L=4 t={t}: N={r.get('N')} expected {exp} status={r['status']} Theta/pi={r.get('Theta_over_pi')}")
        ok &= r.get("N") == exp
    print("GATE-counts", "PASSED" if ok else "FAILED", flush=True)
    return ok


def gate_large_x(xs, R):
    """Series vs quadrature for each B_n, and R-form vs direct gtilde4, at the largest |x| used."""
    X = float(xs[-1])
    for xq in (-X / 30, -X):
        for n in (0, 3, 6):
            s = series_B_cut(xq, n)
            q = quad_basis_cut(xq, n)
            print(f"  B_{n}(x={xq:.4g}+i0): series {mp.nstr(s, 12)}  quad {mp.nstr(q, 12)}  |diff| {mp.nstr(abs(s-q), 3)}",
                  flush=True)
    a3, b3 = coeffs(3, [])
    g = g_on_grid(xs, R, b3)[-1]
    with mp.workdps(series_plan(X, 3)[1]):
        gd = gtilde4(mp.mpc(-X, mp.mpf(10) ** (-mp.mp.dps + 5)), a3, b3)
    print(f"  minimal 4D at x=-{X:.4g}: grid R-form {g}, direct {mp.nstr(gd, 15)}, a = {float(a3)}", flush=True)



# ---------------------------------------------------------------- adaptive refinement (shared cache)

_RCACHE = {}


def R_at(x):
    if x not in _RCACHE:
        _RCACHE[x] = np.array([complex(v) for v in cut_R(-x)[0]])
    return _RCACHE[x]


def refine_count(xs, R, b, a, max_iter=40, tol=0.3):
    """Insert geometric midpoints wherever the phase step exceeds tol; basis values cached."""
    b = np.asarray(b, dtype=float)
    X = list(xs)
    G = list(xs + R[:, :len(b)] @ b)
    for it in range(max_iter):
        ph = np.unwrap(np.angle(np.array(G)))
        bad = np.where(np.abs(np.diff(ph)) > tol)[0]
        if len(bad) == 0:
            break
        newX, newG = [], []
        for i in bad:
            if X[i + 1] / X[i] - 1 < 1e-13:
                continue
            xm = math.sqrt(X[i] * X[i + 1])
            newX.append(xm)
            newG.append(xm + R_at(xm)[:len(b)] @ b)
        if not newX:
            break
        X = X + newX
        G = G + newG
        o = np.argsort(X)
        X = list(np.array(X)[o]); G = list(np.array(G)[o])
    r = theta_count(np.array(X), np.array(G), a, b[0])
    r["refined_pts"] = len(X) - len(xs)
    r["status"] = "ok" if r.get("maxstep", 9) < 0.6 and r.get("resid", 9) < 0.05 else r["status"]
    return r

# ---------------------------------------------------------------- scans

def scan_points(L, pts, xs, R, tag):
    bs, null, af = admissible_affine(4, L)
    bs = np.array([float(v) for v in bs])
    null = np.array([[float(v) for v in u] for u in null]).reshape(len(null), L + 1)
    lc = [low_coeffs(n) for n in range(L + 1)]
    beta2 = np.array([float(c[5]) for c in lc])
    out = []
    for t in pts:
        b = bs + np.asarray(t) @ null if len(null) else bs
        a = float(af([mp.mpf(v) for v in b]))
        if a >= 0:
            continue
        r = theta_count(xs, xs + R[:, :L + 1] @ b, a, b[0])
        if r["status"] == "check":
            r = refine_count(xs, R, b, a)
        r.update(t=[float(v) for v in t], b0=float(b[0]), rho_near0_sign=int(np.sign(b @ beta2)))
        r.pop("imzeros_x", None)
        out.append(r)
    json.dump(out, open(f"{HERE}/scan_{tag}.json", "w"))
    return out


def summarize(out, label):
    ok = [r for r in out if r["status"] == "ok"]
    other = {}
    for r in out:
        if r["status"] != "ok":
            other[r["status"]] = other.get(r["status"], 0) + 1
    Ns = [r["N"] for r in ok]
    print(f"{label}: {len(out)} a<0 points, ok={len(ok)}, other={other}")
    if Ns:
        print(f"   N range {min(Ns)}..{max(Ns)}; histogram", {n: Ns.count(n) for n in sorted(set(Ns))})
        best = min(ok, key=lambda r: (r["N"], r["max_re_at_imzero"] if r["max_re_at_imzero"] is not None else -1e9))
        print("   best:", {k: best[k] for k in ("t", "a", "b0", "N", "Theta_over_pi", "max_re_at_imzero", "rho_near0_sign")})
    return ok


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "gate":
        gate()
        xs, R = load_basis()
        gate_counts(xs, R)
        gate_large_x(xs, R)
    elif cmd == "precompute":
        precompute(float(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "scan":
        # scan L T step : grid t_i in [-T, T] with given step, every free parameter
        import itertools
        L, T, step = int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
        xs, R = load_basis()
        axis = np.arange(-T, T + step / 2, step)
        pts = list(itertools.product(axis, repeat=L - 3))
        t0 = time.time()
        out = scan_points(L, pts, xs, R, f"L{L}_T{int(T)}_s{step:g}")
        print(f"scan L={L} T={T} step={step}: {len(pts)} points, {time.time()-t0:.0f}s")
        summarize(out, f"L={L}")
