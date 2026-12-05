"""fluct.py proxy: minimal, L5 candidate, MILP L=6,7,8 optima (research/15)."""
import json, sys, numpy as np, mpmath as mp
import fluct
from cut_count import admissible_affine
for r in json.load(open("milp_L6_7_8.json")):
    a = float(admissible_affine(4, r["L"])[2]([mp.mpf(v) for v in r["b"]]))
    fluct.OPS["MILP%d" % r["L"]] = (a, np.array(r["b"]))
for N in map(int, sys.argv[1:]):
    r = fluct.run(N, 100, 2.0); s0 = r["minimal"][1]
    print(N, {k: (round(m, 2), round(s, 2), round(s / s0, 2)) for k, (m, s) in r.items()}, flush=True)
