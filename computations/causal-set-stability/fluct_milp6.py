"""fluct.py proxy with the MILP6 point (research/15) added."""
import json, sys, numpy as np, mpmath as mp
import fluct
from cut_count import admissible_affine
b = json.load(open("milp_result.json"))[1]["b"]
a = float(admissible_affine(4, 6)[2]([mp.mpf(v) for v in b]))
fluct.OPS["MILP6"] = (a, np.array(b))
for N in map(int, sys.argv[1:]):
    r = fluct.run(N, 100, 2.0)
    print(N, {k: (round(m, 3), round(s, 3)) for k, (m, s) in r.items()},
          "std/min: L5cand", round(r["L5cand"][1] / r["minimal"][1], 2), "MILP6", round(r["MILP6"][1] / r["minimal"][1], 2), flush=True)
