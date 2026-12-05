"""Global min max|b| over IR-admissible 4D GCB with the quadrant criterion on a 900-pt cut grid:
for every x_i: Re g~ < 0 OR Im g~ < 0 (binary z_i), and a < 0. scipy.milp (HiGHS). Data embedded."""
import json, os, sys, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")) else open("/kaggle/input/data.json"))
xs = np.array(D["xs"]); Rre = np.array(D["Rre"]); Rim = np.array(D["Rim"])
BMAX = 300.0; out = []
for L in ("5", "6"):
    c = D["cases"][L]; bs = np.array(c["bs"]); N0 = np.array(c["null"]); k = len(N0); m = int(L) + 1; n = len(xs)
    # g = xs + R b, b = bs + N0^T t ;  Re_i = xs_i + Rre_i.bs + (Rre_i N0^T) t ; Im_i = Rim_i.bs + (Rim_i N0^T) t
    Are = Rre[:, :m] @ N0.T; cre = xs + Rre[:, :m] @ bs
    Aim = Rim[:, :m] @ N0.T; cim = Rim[:, :m] @ bs
    sr = np.abs(Are).sum(1) * BMAX + np.abs(cre) + 1e-12; si = np.abs(Aim).sum(1) * BMAX + np.abs(cim) + 1e-12
    dr = 1e-4 * np.abs(cre).clip(1e-8) ; di = 1e-4 * np.abs(cim).clip(1e-8)
    nv = k + 1 + n  # t, u, z
    rows, lo, hi = [], [], []
    for i in range(n):  # Re_i <= -dr + Mr z_i ; Im_i <= -di + Mi (1 - z_i)
        r = np.zeros(nv); r[:k] = Are[i]; r[k + 1 + i] = -2 * sr[i]; rows.append(r); lo.append(-np.inf); hi.append(-cre[i] - dr[i])
        r = np.zeros(nv); r[:k] = Aim[i]; r[k + 1 + i] = 2 * si[i]; rows.append(r); lo.append(-np.inf); hi.append(-cim[i] - di[i] + 2 * si[i])
    for j in range(m):  # |b_j| <= u
        for s in (1, -1):
            r = np.zeros(nv); r[:k] = s * N0[:, j]; r[k] = -1; rows.append(r); lo.append(-np.inf); hi.append(-s * bs[j])
    r = np.zeros(nv); r[:k] = c["ac"]; rows.append(r); lo.append(-np.inf); hi.append(-c["a0"] - 1e-3)  # a < 0
    cost = np.zeros(nv); cost[k] = 1
    integ = np.r_[np.zeros(k + 1), np.ones(n)]
    bnd = Bounds(np.r_[-BMAX * 10 * np.ones(k), 0, np.zeros(n)], np.r_[BMAX * 10 * np.ones(k), BMAX, np.ones(n)])
    res = milp(cost, constraints=LinearConstraint(np.array(rows), lo, hi), integrality=integ, bounds=bnd,
               options={"time_limit": float(os.environ.get("TL", "7200")), "disp": False, "mip_rel_gap": 1e-4})
    rec = {"L": int(L), "status": res.status, "msg": res.message}
    if res.x is not None:
        t = res.x[:k]; b = bs + t @ N0; rec.update(t=t.tolist(), b=b.tolist(), maxabs_b=float(np.abs(b).max()),
                                                   bound=getattr(res, "mip_dual_bound", None))
    print(json.dumps(rec), flush=True); out.append(rec)
json.dump(out, open("milp_result.json", "w"), indent=1)
