"""research/15 step 23: closed-form family = eps-smeared stable base, truncated at L, IR-repaired.
b~_n = eps(1-eps)^n sum_m C(n,m) b_m (eps/(1-eps))^m (1403.1622 App. dampFluct; mean spectrum = base
spectrum at Z/eps-rescaled, research/14). Truncate n <= L, then restore IR admissibility by projecting
onto the admissible affine space (min-norm change). Count zeros with cut_count."""
import sys, json, numpy as np, mpmath as mp
from math import comb
from cut_count import admissible_affine, theta_count, refine_count
d = np.load("cut_basis14.npz"); XS, RR = d["xs"], d["R"]
base = np.array(json.load(open("milp_L6_7_8.json"))[2]["b"])  # MILP8 (certified)
def smear(b, eps, L):
    r = eps / (1 - eps)
    return np.array([eps * (1 - eps) ** n * sum(b[m] * comb(n, m) * r ** m for m in range(len(b))) for n in range(L + 1)])
for L in (10, 12, 14):
    bs, null, af = admissible_affine(4, L); bs = np.array([float(v) for v in bs]); N0 = np.array([[float(v) for v in u] for u in null])
    for eps in (0.3, 0.5, 0.7):
        bt = smear(base, eps, L)
        t = np.linalg.lstsq(N0.T, bt - bs, rcond=None)[0]; b = bs + t @ N0   # nearest admissible
        a = float(af([mp.mpf(v) for v in b])); c = theta_count(XS, XS + RR[:, :L + 1] @ b, a, b[0])
        if c.get("status") == "check": c = refine_count(XS, RR, b, a)
        print(L, eps, "repair=%.2e" % np.abs(b - bt).max(), "max|b|=%.3f" % np.abs(b).max(), "a=%.3f" % a, "N=", c.get("N"), c.get("status"), flush=True)
