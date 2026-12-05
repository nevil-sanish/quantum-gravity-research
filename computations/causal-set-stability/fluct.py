"""Proxy for the discrete-operator fluctuation caveat (research/13).
Poisson-sprinkle a 4D causal diamond (rho = 1), with x at the top tip. Apply B (GCB) to a smooth bump
field Phi centred in the past of x, and compare mean and std over sprinklings: minimal L=3 versus the L=5 candidate.
A proxy only: one point x, one field, no smearing."""
import numpy as np, sys
s6 = 1/np.sqrt(6)
OPS = {"minimal": (-4*s6, np.array([4, -36, 64, -32])*s6),
       "L5cand": (7/64-4*s6, np.array([-3/64+4*s6, -253/64-36*s6, 137/4+64*s6, -345/4-32*s6, 86, -30]))}
def sprinkle(N, T, rng):
    n = rng.poisson(N); pts = []
    while sum(len(p) for p in pts) < n:
        t = rng.uniform(-T/2, T/2, 4*n); x = rng.uniform(-T/2, T/2, (4*n, 3))
        ok = np.abs(t) + np.linalg.norm(x, axis=1) < T/2
        pts.append(np.c_[t[ok], x[ok]])
    return np.vstack(pts)[:n]
def run(N, reps, sigma, seed=0):
    rng = np.random.default_rng(seed); T = (24*N/np.pi)**0.25; tip = np.array([T/2, 0, 0, 0])
    c = tip - np.array([sigma*1.5, 0, 0, 0])  # bump centre, inside past of x
    out = {k: [] for k in OPS}
    for _ in range(reps):
        P = sprinkle(N, T, rng)
        dt = P[None, :, 0] - P[:, None, 0]; dr = np.linalg.norm(P[None, :, 1:] - P[:, None, 1:], axis=2)
        C = (dt > dr)  # C[y,z]: y precedes z
        k = C.sum(1)   # elements strictly between y and the tip (all points are in the past of the tip)
        phi = np.exp(-(((P - c)**2).sum(1))/sigma**2); phix = np.exp(-((tip - c)**2).sum()/sigma**2)
        for name, (a, b) in OPS.items():
            out[name].append(a*phix + sum(b[n]*phi[k == n].sum() for n in range(len(b))))
    return {k: (np.mean(v), np.std(v)) for k, v in out.items()}
if __name__ == "__main__":
    for N in map(int, sys.argv[1:]):
        r = run(N, 100, 2.0)
        print(N, {k: (round(m, 3), round(s, 3)) for k, (m, s) in r.items()},
              "std ratio cand/min =", round(r["L5cand"][1]/r["minimal"][1], 2), flush=True)
