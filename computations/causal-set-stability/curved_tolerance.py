"""Step 27 (research/16): Rouche tolerance. On the keyhole contour (upper/lower cut edges, small circle,
big circle) any correction delta(Z) with |delta| < |g~(Z) - r| everywhere cannot change the zero count
of g~ - r. Report T(r) = min over contour of |g~ - r| (cut from the 6000-pt grid; small circle ~ r; big
circle >= |a - r| - tail) and T relative to r (curvature corrections are O(r) or smaller)."""
import json, numpy as np
d = np.load("cut_basis14.npz"); XS, RR = d["xs"], d["R"]
ops = {"minimal": [4/np.sqrt(6) * v for v in (1, -9, 16, -8)],
       "L5cand": [1.586118161855452, -18.65006345669907, 60.37789058968723, -99.31394529484362, 86.0, -30.0]}
for f in ("milp_L6_7_8.json", "milp_L9_10.json", "milp_L11_12_13_14.json"):
    for r in json.load(open(f)): ops["MILP%d" % r["L"]] = r["b"]
for name, b in ops.items():
    b = np.array(b); g = XS + RR[:, :len(b)] @ b
    out = []
    for r in (0.01, 0.1):
        m = np.abs(g - r); i = m.argmin()
        out.append("r=%g: min|g-r|=%.4f at x=-%.3g (T/r=%.2f)" % (r, m.min(), XS[i], m.min() / r))
    print(name, " | ".join(out), flush=True)
