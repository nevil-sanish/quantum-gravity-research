"""Step 17 (research/15): LP search for IR-admissible 4D GCB b with Im g~(x+i0) of one sign on the cut.
Half-plane lemma: Im g~ >= 0 (or <= 0) on the whole upper cut edge, g~ != 0 there, a < 0
=> Theta = pi => N = 0. Im g~ = b . Im R(x) is linear in b = b* + t.null, so feasibility is an LP.
We minimize max|b_n| (and L1) subject to s * Im g~(x_i) >= margin * w_i on the basis grid.
Every LP optimum is re-counted with cut_count.theta_count/refine_count."""
import json, sys
import numpy as np, mpmath as mp
from scipy.optimize import linprog
from cut_count import load_basis, admissible_affine, theta_count, refine_count

xs, R = load_basis()
out = []
for L in (5, 6):
    bs, null, af = admissible_affine(4, L)
    bs = np.array([float(v) for v in bs]); N0 = np.array([[float(v) for v in u] for u in null])
    k = len(N0); m = L + 1
    I = R[:, :m].imag                                    # (npts, m)
    w = np.minimum(xs, 1.0) ** 2 * np.minimum(1.0, 1.0 / xs)  # scale-aware margin weight
    for s in (+1, -1):
        for margin in (0.0, 1e-3):
            # vars: t (k), u (1) = max|b|; minimize u
            A, bb = [], []
            # s*(I @ (bs + t N0)) >= margin*w  ->  -s*(I N0^T) t <= s*I bs - margin w
            A.append(np.hstack([-s * I @ N0.T, np.zeros((len(xs), 1))])); bb.append(s * I @ bs - margin * w)
            # |b_n| <= u
            for sg in (1, -1):
                A.append(np.hstack([sg * N0.T, -np.ones((m, 1))])); bb.append(-sg * bs)
            r = linprog(np.r_[np.zeros(k), 1.0], A_ub=np.vstack(A), b_ub=np.concatenate(bb),
                        bounds=[(None, None)] * k + [(0, None)], method="highs")
            rec = dict(L=L, sign=s, margin=margin, status=r.message)
            if r.success:
                t = r.x[:k]; b = bs + t @ N0
                a = float(af([mp.mpf(v) for v in b]))
                c = theta_count(xs, xs + R[:, :m] @ b, a, b[0]) if a < 0 else {"status": "a>=0"}
                if c.get("status") == "check": c = refine_count(xs, R, b, a)
                rec.update(t=t.tolist(), b=b.tolist(), maxabs_b=float(np.abs(b).max()), a=a,
                           minImg=float(s * (I @ b).min()), N=c.get("N"), count_status=c.get("status"),
                           Theta_over_pi=c.get("Theta_over_pi"))
            print(json.dumps(rec), flush=True); out.append(rec)
json.dump(out, open("lp_halfplane.json", "w"), indent=1)
