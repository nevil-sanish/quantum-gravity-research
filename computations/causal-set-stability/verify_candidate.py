"""Independent recount for one L, t point (no use of cut_basis.npz or the R-form):
 (1) cut count N = Theta/pi - 1 from g~ = gtilde4(x + i*tiny) (full series incl. pole/log terms),
     at raised precision (series_plan target=TARGET digits), fresh log grid, adaptive bisection;
 (2) direct-quadrature g~ (gcb.gtilde, Bessel K integrals) at sample cut points vs the series;
 (3) keyhole argument-principle winding (gcb.winding) with gtilde4 for radii RS.
Usage: python -u verify_candidate.py L t1 [t2 ...]
"""
import math
import sys
import time
from multiprocessing import Pool

import mpmath as mp
import numpy as np

import cut_count as cc
from gcb import gtilde, gtilde4, keyhole_contour, series_plan, winding

TARGET = 45
L = int(sys.argv[1])
T = [mp.mpf(v) for v in sys.argv[2:]]
A, B = cc.coeffs(L, T)


def g_cut(x):
    """g~(-x + i0) for x > 0 at raised precision, via the full series (independent of R-form)."""
    K, dps = series_plan(x, L, target=TARGET)
    with mp.workdps(dps):
        Z = mp.mpc(-x, mp.mpf(10) ** (-dps + 5))
        return complex(gtilde4(Z, A, B, K=K, dps=dps))


def main():
    t0 = time.time()
    print(f"L={L} t={[float(v) for v in T]} a={mp.nstr(A, 15)} b={[mp.nstr(v, 12) for v in B]}", flush=True)
    xs = list(np.geomspace(1e-5, 1500, 1500))
    with Pool(12) as pool:
        G = pool.map(g_cut, xs, chunksize=4)
        for it in range(12):
            ph = np.unwrap(np.angle(np.array(G)))
            bad = np.where(np.abs(np.diff(ph)) > 0.2)[0]
            if not len(bad):
                break
            new = [math.sqrt(xs[i] * xs[i + 1]) for i in bad]
            Gn = pool.map(g_cut, new, chunksize=1)
            o = np.argsort(xs + new)
            xs = list(np.array(xs + new)[o]); G = list(np.array(G + Gn)[o])
    r = cc.theta_count(np.array(xs), np.array(G), float(A), float(B[0]))
    print(f"(1) high-dps cut count (target {TARGET} digits, {len(xs)} pts): N={r.get('N')} status={r['status']} "
          f"Theta/pi={r.get('Theta_over_pi')} maxstep={r.get('maxstep'):.3g} minabs={r.get('minabs'):.4g} "
          f"Xreq={r.get('Xreq'):.4g} max Re at Im-zeros={r.get('max_re_at_imzero')}  [{time.time()-t0:.0f}s]", flush=True)
    sel = [(x, re) for x, re in zip(r["imzeros_x"], r["re_at_imzeros"]) if x > -200]
    print("    Im-zeros (x, Re g there) for |x|<200:", [(round(x, 3), round(v, 4)) for x, v in sel], flush=True)

    with mp.workdps(25):
        for x in (0.5, 3.0, 9.0, 20.0, 30.0, 60.0):
            gq = gtilde(mp.mpc(-x, mp.mpf(10) ** -30), A, B, 4)
            print(f"(2) x=-{x}: quad {mp.nstr(gq, 12)}  series {g_cut(x)}  |diff| {abs(complex(gq) - g_cut(x)):.2e}",
                  flush=True)

    for Rr in (60, 300):
        Kp, dp = series_plan(Rr, L, target=30)
        with mp.workdps(dp):
            w = winding(lambda z: gtilde4(z, A, B), keyhole_contour(mp.mpf(Rr), mp.mpf("1e-4")))
        print(f"(3) keyhole R={Rr}, eps=1e-4: winding = {mp.nstr(w, 8)} (zeros inside, excluding Z=0: "
              f"{mp.nstr(w, 8)} minus 1 for the simple zero at 0 if counted)  [{time.time()-t0:.0f}s]", flush=True)


if __name__ == "__main__":
    main()
