"""Step 26 (research/16): crude curvature test. Belenchia (1510.04665): mean GCB in curved space ->
Box - R/2 in the local limit, the same for every GCB. Leading model: g~_R(Z) = g~(Z) - r, r = R l^2/2 (h(Z) = 1).
Zeros of g~ - r in C minus the cut: keyhole with conjugate symmetry; big circle (g -> a) and small circle
(g -> -r, constant) contribute 0, so N = -(Delta arg along the upper edge from x = -inf to 0-)/pi * (-1)...
calibrated by r -> 0 against the flat count. Prints the raw upper-edge phase change / pi."""
import json, numpy as np, mpmath as mp
from cut_count import admissible_affine
d = np.load("cut_basis14.npz"); XS, RR = d["xs"], d["R"]
ops = {"minimal": [4/np.sqrt(6) * v for v in (1, -9, 16, -8)]}
ops["L5cand"] = [1.586118161855452, -18.65006345669907, 60.37789058968723, -99.31394529484362, 86.0, -30.0]
for f in ("milp_L6_7_8.json", "milp_L9_10.json", "milp_L11_12_13_14.json"):
    for r in json.load(open(f)): ops["MILP%d" % r["L"]] = r["b"]
order = np.argsort(-XS)
for name, b in ops.items():
    b = np.array(b); m = len(b); g = (XS + RR[:, :m] @ b)[order]
    row = []
    for r in (0.0, 1e-3, 1e-2, 1e-1, -1e-2):
        ph = np.unwrap(np.angle(g - r)); maxstep = np.abs(np.diff(ph)).max()
        row.append("r=%g:%+.3f%s" % (r, (ph[-1] - ph[0]) / np.pi, "" if maxstep < 0.6 else "(!)"))
    print(name, " ".join(row), flush=True)
