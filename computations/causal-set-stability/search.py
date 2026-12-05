"""Zero counts of g~ for IR-admissible GCB coefficients in 4D, using the precomputed contour.

Usage: python search.py contour_R40.json L  [grid half-width T] [steps]
For L = 4 (1 free parameter t) scans t in [-T, T]; for L = 5 a 2D grid; L = 6 a 3D grid (coarse).
Each parameter point: winding number of g~ around the keyhole = number of zeros off Z = 0.
A point is flagged UNRELIABLE if any phase step along the fixed contour exceeds 1 rad
(contour too coarse there) or |g~| gets tiny on the contour (zero on/near the cut or near 0).
"""
import itertools
import json
import sys

import numpy as np
import mpmath as mp

from gcb import admissible_affine

mp.mp.dps = 30
data = json.load(open(sys.argv[1]))
L = int(sys.argv[2])
T = float(sys.argv[3]) if len(sys.argv) > 3 else 100.0
steps = int(sys.argv[4]) if len(sys.argv) > 4 else 201

P = data["points"]
V = np.array([[complex(float(v[0]), float(v[1])) for v in p["v"]] for p in P])  # (npts, 1 + nmax+1)
assert L <= data["nmax"]

bstar, null, a_of_b = admissible_affine(4, L)
bstar = [float(x) for x in bstar]
null = [[float(x) for x in v] for v in null]


def coeffs(t):
    b = np.array(bstar) + sum(ti * np.array(v) for ti, v in zip(t, null))
    a = float(a_of_b([mp.mpf(x) for x in b]))
    return a, b


def count(t):
    a, b = coeffs(t)
    g = a * V[:, 0] + V[:, 1:L + 2] @ b
    dph = np.angle(g[1:] / g[:-1])
    w = dph.sum() / (2 * np.pi)
    arc = np.array([p["tag"] == "arc" for p in P])
    Rr = float(data["R"])
    far_ok = abs(8 * np.pi * b[0]) / Rr ** 2 < 0.25 * abs(a) and np.max(np.abs(g[arc] - a)) < 0.5 * abs(a)
    reliable = np.max(np.abs(dph)) < 1.0 and np.min(np.abs(g)) > 1e-8 and abs(a) > 1e-3 and far_ok
    return w, reliable, a, b


if __name__ == "__main__":
    k = len(null)
    print(f"L={L}: {k} free parameter(s); b* = {np.round(bstar, 4).tolist()}")
    grid = np.linspace(-T, T, steps)
    results = {}
    for t in itertools.product(grid, repeat=k):
        w, rel, a, b = count(t)
        n = int(round(w))
        results.setdefault((n, rel), []).append(t)
        if rel and n == 0:
            print("STABLE-CANDIDATE", "t=", [round(x, 4) for x in t], "a=", round(a, 6), "b=", np.round(b, 6).tolist(),
                  "winding=", round(w, 4), flush=True)
    for (n, rel), ts in sorted(results.items()):
        print(f"zeros={n:3d} reliable={rel}: {len(ts)} grid points, e.g. t={np.round(ts[len(ts) // 2], 3).tolist()}")
