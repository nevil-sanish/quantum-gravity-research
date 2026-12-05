"""Precompute the 4D basis functions B_n(Z) (n = 0..NMAX) on a fixed keyhole contour.

g~(Z) = a + sum_n b_n B_n(Z) is linear in (a, b), so with these values every parameter choice is a
cheap dot product. Output: contour.json (points in order, plus segment tags) with values as strings.
"""
import json
import sys
import time

import mpmath as mp

from gcb import basis_values4_series

NMAX = 6
R = mp.mpf(sys.argv[1]) if len(sys.argv) > 1 else mp.mpf(40)
EPS = mp.mpf("1e-3")
N_ARC, N_EDGE, N_SMALL = 900, 900, 120
TINY = mp.mpf("1e-30")


def contour():
    pts = []
    for i in range(N_ARC + 1):  # big circle CCW from just above -R... to just below
        th = -mp.pi + (2 * mp.pi) * (mp.mpf(i) / N_ARC)
        th = th * (1 - mp.mpf("1e-9"))
        pts.append(("arc", R * mp.expj(th)))
    # lower edge must come right after the arc end (angle ~ +pi means above the cut!)
    return pts


def edge(sign, outward):
    xs = [mp.exp(mp.log(EPS) + (mp.log(R) - mp.log(EPS)) * mp.mpf(i) / N_EDGE) for i in range(N_EDGE + 1)]
    if not outward:
        xs = xs[::-1]
    return [("upper" if sign > 0 else "lower", -x + sign * 1j * TINY) for x in xs]


def build():
    # CCW around the slit region: arc from angle -pi (below cut, at -R) to +pi (above cut, at -R),
    # then along the upper edge inward (-R -> -eps), small circle CW through Re>0, lower edge outward.
    pts = contour()
    pts += edge(+1, outward=False)
    pts += [("small", EPS * mp.expj(mp.pi * (1 - 2 * mp.mpf(i) / N_SMALL) * (1 - mp.mpf("1e-9"))))
            for i in range(N_SMALL + 1)]
    pts += edge(-1, outward=True)
    return pts


if __name__ == "__main__":
    pts = build()
    out = []
    t0 = time.time()
    for i, (tag, z) in enumerate(pts):
        vals = basis_values4_series(z, NMAX)
        out.append({"tag": tag, "z": [str(z.real), str(z.imag)],
                    "v": [[str(mp.re(v)), str(mp.im(v))] for v in vals]})
        if i % 200 == 0:
            print(f"{i}/{len(pts)} points, {time.time() - t0:.0f}s", flush=True)
    json.dump({"R": str(R), "eps": str(EPS), "nmax": NMAX, "points": out}, open(f"contour_R{int(R)}.json", "w"))
    print("done", len(pts), f"{time.time() - t0:.0f}s", flush=True)
