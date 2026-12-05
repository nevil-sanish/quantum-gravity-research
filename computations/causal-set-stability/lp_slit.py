"""Step 17 (research/15): slit-plane sufficient condition.
Lemma (slit): if on the upper cut edge g~(x+i0) never lies on the closed ray {r e^{i psi}: r >= 0}
for some psi in (-pi, 0) (resp. (0, pi)), a < 0 and g~/(-Z) -> 1 at 0-, then Theta is fixed = the
no-winding value, so N = 0. For psi = -pi/2: forbid {Re g = 0, Im g <= 0}; implied pointwise by
(Im g > 0) OR (Re g < 0). A per-point choice S_i in {IM, RE} makes it an LP (convex cell).
Iterate: choose S from the current point's curve, minimize max|b| inside the cell, re-choose."""
import json
import numpy as np, mpmath as mp
from scipy.optimize import linprog
from cut_count import load_basis, admissible_affine, theta_count, refine_count

xs, R = load_basis()

def check(L, b, af, m):
    a = float(af([mp.mpf(v) for v in b]))
    if a >= 0: return a, {"status": "a>=0"}
    c = theta_count(xs, xs + R[:, :m] @ b, a, b[0])
    if c.get("status") == "check": c = refine_count(xs, R, b, a)
    return a, c

def slit_ok(g, sgn):  # sgn=-1: forbid Re>=0 & Im<=0 band crossing ... pointwise test
    return bool(np.all((sgn * g.imag > 0) | (g.real < 0)))

out = []
for L, b_start in ((5, None), (6, None)):
    bs, null, af = admissible_affine(4, L)
    bs = np.array([float(v) for v in bs]); N0 = np.array([[float(v) for v in u] for u in null]); m = L + 1; k = len(N0)
    t0 = np.array([86.0 - bs[4], -30.0 - bs[5]][:k]) if L == 5 else np.zeros(k)
    if L == 6:  # start from the L=5 candidate embedded with b6 = 0
        b5 = np.r_[out[0]["start_b"], 0.0]
        t0 = np.linalg.lstsq(N0.T, b5 - bs, rcond=None)[0]
    for sgn in (-1,):
        if t0 is None:
            rec = dict(L=L, sgn=sgn, note="no start"); out.append(rec); print(json.dumps(rec)); continue
        t = t0.copy(); b = bs + t @ N0
        g = xs + R[:, :m] @ b
        rec = dict(L=L, sgn=sgn, start_b=b.tolist(), start_slit=slit_ok(g, sgn))
        for it in range(30):
            g = xs + R[:, :m] @ b
            useIm = sgn * g.imag > 0          # points satisfied via Im; others need Re < 0
            Ii, Rr = R[:, :m].imag, R[:, :m].real
            mar = 0.0 * xs
            A1 = -sgn * Ii[useIm] @ N0.T; c1 = sgn * Ii[useIm] @ bs - mar[useIm]
            A2 = Rr[~useIm] @ N0.T;       c2 = -xs[~useIm] - Rr[~useIm] @ bs - mar[~useIm]
            A = [np.hstack([A1, np.zeros((len(A1), 1))]), np.hstack([A2, np.zeros((len(A2), 1))])]; c = [c1, c2]
            for s in (1, -1):
                A.append(np.hstack([s * N0.T, -np.ones((m, 1))])); c.append(-s * bs)
            r = linprog(np.r_[np.zeros(k), 1.0], A_ub=np.vstack(A), b_ub=np.concatenate(c),
                        bounds=[(None, None)] * k + [(0, None)], method="highs")
            if not r.success: rec["lp"] = r.message[:60]; break
            tn = r.x[:k]
            if np.allclose(tn, t, atol=1e-9): break
            t = tn; b = bs + t @ N0
        g = xs + R[:, :m] @ b
        a, cc = check(L, b, af, m)
        rec.update(iters=it + 1, b=b.tolist(), maxabs_b=float(np.abs(b).max()), a=a, slit=slit_ok(g, sgn),
                   N=cc.get("N"), count_status=cc.get("status"), Theta_over_pi=cc.get("Theta_over_pi"))
        out.append(rec); print(json.dumps(rec), flush=True)
json.dump(out, open("lp_slit.json", "w"), indent=1)
