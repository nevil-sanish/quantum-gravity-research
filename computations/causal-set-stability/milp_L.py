"""Global min max|b| MILP (quadrant criterion on a subgrid, a < 0) for given L, using cut_basis8.npz,
then full-grid cut_count check. Usage: milp_L.py L [L ...]. research/15."""
import json, sys, os, numpy as np, mpmath as mp
from scipy.optimize import milp, LinearConstraint, Bounds
from cut_count import admissible_affine, theta_count, refine_count
d = np.load(os.environ.get("BASIS", "cut_basis8.npz")); XS, RR = d["xs"], d["R"]
idx = np.unique(np.linspace(0, len(XS) - 1, int(os.environ.get("NSUB", "900"))).astype(int))
BMAX = 300.0; res_all = []
for L in map(int, sys.argv[1:]):
    m = L + 1; bs, null, af = admissible_affine(4, L)
    bs = np.array([float(v) for v in bs]); N0 = np.array([[float(v) for v in u] for u in null]); k = len(N0)
    a0 = float(af([mp.mpf(v) for v in bs])); ac = [float(af([mp.mpf(x + y) for x, y in zip(bs, u)])) - a0 for u in N0]
    xs = XS[idx]; R = RR[idx, :m]; n = len(xs)
    Are = R.real @ N0.T; cre = xs + R.real @ bs; Aim = R.imag @ N0.T; cim = R.imag @ bs
    sr = np.abs(Are).sum(1) * BMAX * 10 + np.abs(cre) + 1e-12; si = np.abs(Aim).sum(1) * BMAX * 10 + np.abs(cim) + 1e-12
    dr = 1e-4 * np.abs(cre).clip(1e-8); di = 1e-4 * np.abs(cim).clip(1e-8)
    nv = k + 1 + n; rows, hi = [], []
    for i in range(n):
        r = np.zeros(nv); r[:k] = Are[i]; r[k + 1 + i] = -2 * sr[i]; rows.append(r); hi.append(-cre[i] - dr[i])
        r = np.zeros(nv); r[:k] = Aim[i]; r[k + 1 + i] = 2 * si[i]; rows.append(r); hi.append(-cim[i] - di[i] + 2 * si[i])
    for j in range(m):
        for s in (1, -1):
            r = np.zeros(nv); r[:k] = s * N0[:, j]; r[k] = -1; rows.append(r); hi.append(-s * bs[j])
    r = np.zeros(nv); r[:k] = ac; rows.append(r); hi.append(-a0 - 1e-3)
    cost = np.zeros(nv); cost[k] = 1
    sol = milp(cost, constraints=LinearConstraint(np.array(rows), -np.inf, hi), integrality=np.r_[np.zeros(k + 1), np.ones(n)],
               bounds=Bounds(np.r_[-BMAX * 10 * np.ones(k), 0, np.zeros(n)], np.r_[BMAX * 10 * np.ones(k), BMAX, np.ones(n)]),
               options={"time_limit": float(os.environ.get("TL", "900")), "mip_rel_gap": 1e-4})
    rec = {"L": L, "status": int(sol.status), "msg": sol.message[:80]}
    if sol.x is not None:
        b = bs + sol.x[:k] @ N0; a = float(af([mp.mpf(v) for v in b]))
        c = theta_count(XS, XS + RR[:, :m] @ b, a, b[0])
        if c.get("status") == "check": c = refine_count(XS, RR, b, a)
        rec.update(b=b.tolist(), maxabs_b=float(np.abs(b).max()), a=a, N=c.get("N"), count_status=c.get("status"),
                   Theta_over_pi=c.get("Theta_over_pi"))
    print(json.dumps(rec), flush=True); res_all.append(rec)
json.dump(res_all, open("milp_L%s.json" % "_".join(sys.argv[1:]), "w"), indent=1)
